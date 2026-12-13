# Декодирование и чтение

Декодирование и чтение — библиотеки cute_png, gifdec, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, NanoJPEG, QOI, SDL 3, stb и TJpgDec.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L76410) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2282) | Работа с PNG и распаковка DEFLATE. |
| gifdec | [Справка](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2553) | Декодирование кадров GIF и композиция RGB-изображений с использованием действующего декодера и его текущей палитры. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67077) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L71151) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L72503) | Декодирование baseline JPEG в буферы библиотеки. |
| QOI | [Справка](../../docs/core_catalog/bindings/graphics_qoi.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_qoi.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73146) | Кодирование и декодирование Quite OK Image. |
| TJpgDec | [Справка](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_tjpgdec.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L82525) | Декодирование baseline JPEG через синхронный обработчик потока и рабочий пул памяти вызывающего. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L68125) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L66589) | Анализ BMP и ICO, выбор ближайшего размера значка и декодирование через предоставленные приложением обработчики растровых изображений. |
| LibNSGIF | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L66769) | Сканирование и декодирование анимированного GIF с различением общей палитры и палитр отдельных кадров. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L74238) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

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

- [`image\WebPAnimDecoderDelete`](../../docs/core_catalog/bindings/image.lm2#L70466)

  Удаляет object WebPAnimDecoder. parameter: dec - instance декодера (вход/выход), который необходимо удалить.

  **Форма вызова [`WebPAnimDecoderDelete`](../../docs/core_catalog/bindings/image.lm2#L70466):**

  ```lm2
  image\libwebp\WebPAnimDecoderDelete(input_dec)
  ```

  **Реализация C:** [anim_decode.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-473)

  Источник: [demux.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-360) · [Адаптер LMX: image.lm2:70461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70461) · [demux.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-363) · [Адаптер LMX: image.lm2:70461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70461)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_66075bf45dd6b172).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderGetInfo`](../../docs/core_catalog/bindings/image.lm2#L69861)

  Получите глобальную информацию об анимации. parameter: dec - instance декодера (in), из которого нужно получить информацию. info — глобальная информация (out), полученная из анимации.

  **Результат:** Правда об успехе.

  **Форма вызова [`WebPAnimDecoderGetInfo`](../../docs/core_catalog/bindings/image.lm2#L69861):**

  ```lm2
  image\libwebp\WebPAnimDecoderGetInfo(input_dec input_info)
  ```

  <a id="worked-capi_02dde58c9e069586"></a>
  **Пример на LMX · `WebPAnimDecoderGetInfo`**

  Соберём входные данные для `WebPAnimDecoderGetInfo` в одном описании метода.

  ```lm2
  ReadWebPAnimDecoderGetInfo:
      const: @image\libwebp\WebPAnimDecoder: dec
      @image\libwebp\WebPAnimInfo: info
      return: image\libwebp\WEBP_NODISCARD_int
      run:
          return: image\libwebp\WebPAnimDecoderGetInfo(dec info)
  ```

  При вызове `run` получим значение типа `WEBP_NODISCARD_int`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [anim_decode.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-153)

  Источник: [demux.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-307) · [Адаптер LMX: image.lm2:69851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69851) · [demux.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-313) · [Адаптер LMX: image.lm2:69851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69851)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_02dde58c9e069586).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderNew`](../../docs/core_catalog/bindings/image.lm2#L69995)

  Создает и инициализирует object WebPAnimDecoder. parameter: битовый поток webp_data - (in) WebP. Это должно оставаться неизменным в течение всего срока существования выходного object WebPAnimDecoder. dec_options - (in) parameter декодирования. Можно передать NULL, чтобы выбрать разумные значения по умолчанию (в частности, будет выбран цветовой режим MODE_RGBA).

  **Результат:** pointer на вновь созданный object WebPAnimDecoder или NULL в случае ошибки синтаксического анализа, недопустимой опции или ошибки memory.

  **Форма вызова [`WebPAnimDecoderNew`](../../docs/core_catalog/bindings/image.lm2#L69995):**

  ```lm2
  image\libwebp\WebPAnimDecoderNew(input_webp_data input_dec_options)
  ```

  **Реализация в заголовке:** [demux.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-291) · [Адаптер LMX: image.lm2:69981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69981)

  Источник: [demux.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-281) · [Адаптер LMX: image.lm2:69981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69981) · [demux.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-291) · [Адаптер LMX: image.lm2:69981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69981)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_95db820e57ddacec).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L70011)

  Внутренняя точка входа с проверкой версии.

  **Форма вызова [`WebPAnimDecoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L70011):**

  ```lm2
  image\libwebp\WebPAnimDecoderNewInternal(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [anim_decode.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-99)

  Источник: [demux.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-277) · [Адаптер LMX: image.lm2:70000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70000) · [demux.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-278) · [Адаптер LMX: image.lm2:70000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70000)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_e22a86c2433a1f0e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderReset`](../../docs/core_catalog/bindings/image.lm2#L70474)

  Сбрасывает object WebPAnimDecoder, чтобы следующий вызов WebPAnimDecoderGetNext() перезапустил декодирование с 1-го frame. Это будет полезно, когда все frame необходимо декодировать несколько раз (например, info.loop_count раз) без разрушения и воссоздания object 'dec'. parameter: dec - instance декодера (вход/выход), который необходимо сбросить.

  **Форма вызова [`WebPAnimDecoderReset`](../../docs/core_catalog/bindings/image.lm2#L70474):**

  ```lm2
  image\libwebp\WebPAnimDecoderReset(input_dec)
  ```

  **Реализация C:** [anim_decode.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-458)

  Источник: [demux.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-341) · [Адаптер LMX: image.lm2:70461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70461) · [demux.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-347) · [Адаптер LMX: image.lm2:70461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70461)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_98afffb434fd0f73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L68838)

  Извлеките function из битового потока. structure *features заполняется информацией, полученной из битового потока.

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

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L68838):**

  ```lm2
  image\libwebp\WebPGetFeatures(input_data input_data_size input_features)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Извлеките function из битового потока. structure *features заполняется информацией, полученной из битового потока. Возвращает VP8_STATUS_OK при успешном извлечении объектов. Возвращает VP8_STATUS_NOT_ENOUGH_DATA, когда для извлечения объектов из заголовков требуется больше данных. В остальных случаях возвращает ошибку. Примечание. Следующие последовательности фрагментов (до необработанных данных VP8/VP8L ) считаются допустимыми для этой function: RIFF + VP8(L) RIFF + VP8X + (необязательные фрагменты) + VP8(L) ALPH + VP8 <-- Недопустимый format WebP: разрешен только для внутренних целей. VP8(L) <-- Недопустимый format WebP: разрешен только для внутренних целей.

  </details>

  **Реализация в заголовке:** [decode.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:68824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68824)

  Источник: [decode.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-429) · [Адаптер LMX: image.lm2:68824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68824) · [decode.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:68824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68824)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c741ecf142d92c30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetFeaturesInternal`](../../docs/core_catalog/bindings/image.lm2#L68856)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPGetFeaturesInternal`](../../docs/core_catalog/bindings/image.lm2#L68856):**

  ```lm2
  image\libwebp\WebPGetFeaturesInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [webp_dec.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-810)

  Источник: [decode.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-425) · [Адаптер LMX: image.lm2:68843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68843) · [decode.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-426) · [Адаптер LMX: image.lm2:68843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68843)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_16104e47d61a86fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetInfo`](../../docs/core_catalog/bindings/image.lm2#L68926)

  Получите основную информацию заголовка: ширину, высоту.

  **Форма вызова [`WebPGetInfo`](../../docs/core_catalog/bindings/image.lm2#L68926):**

  ```lm2
  image\libwebp\WebPGetInfo(input_data input_data_size input_width input_height)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Получите основную информацию заголовка: ширину, высоту. Эта function также проверяет заголовок, возвращая true в случае успеха и false в противном случае. '*width' и '*height' действительны только при успешном возврате. pointer 'width' и 'height' могут передаваться NULL, если они считаются нерелевантными. Примечание. Следующие последовательности фрагментов (до необработанных данных VP8/VP8L ) считаются допустимыми для этой function: RIFF + VP8(L) RIFF + VP8X + (необязательные фрагменты) + VP8(L) ALPH + VP8 <-- Недопустимый format WebP: разрешен только для внутренних целей. VP8(L) <- Недопустимый format WebP: разрешен только для внутренних целей.

  ------------------------------------------------------------------------------ WebPGetInfo()

  </details>

  **Реализация C:** [webp_dec.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-718)

  Источник: [webp_dec.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-715) · [decode.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-43) · [Адаптер LMX: image.lm2:68911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68911)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7c1bbc2db18b2bae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDecGetRGB`](../../docs/core_catalog/bindings/image.lm2#L70088)

  Возвращает декодированное на данный момент изображение RGB/A. Возвращает NULL, если выходные параметры еще не инициализированы. type вывода RGB/A соответствует цветовому пространству, указанному во время вызова WebPINewDecoder() или WebPINewRGB(). *last_y — index последней декодированной строки в порядке растрового сканирования. Некоторые pointer (*last_y, *width и т. д.) могут иметь вид NULL, если соответствующая информация не требуется. Значения в этих pointer действительны только при успешном возврате (не NULL).

  **Форма вызова [`WebPIDecGetRGB`](../../docs/core_catalog/bindings/image.lm2#L70088):**

  ```lm2
  image\libwebp\WebPIDecGetRGB(input_idec input_last_y input_width input_height input_stride)
  ```

  **Реализация C:** [idec_dec.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-877)

  Источник: [decode.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-344) · [Адаптер LMX: image.lm2:70071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70071) · [decode.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-351) · [Адаптер LMX: image.lm2:70071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c2c085d0415ee669).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDecGetYUV`](../../docs/core_catalog/bindings/image.lm2#L70165)

  Устаревшая версия WebPIDecGetYUVA() без альфа-версии: она будет игнорировать информацию об альфа-версии (если она присутствует). Сохранено для обратной совместимости.

  **Форма вызова [`WebPIDecGetYUV`](../../docs/core_catalog/bindings/image.lm2#L70165):**

  ```lm2
  image\libwebp\WebPIDecGetYUV(input_idec input_last_y input_u input_v input_width input_height input_stride input_uv_stride)
  ```

  **Реализация в заголовке:** [decode.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-365) · [Адаптер LMX: image.lm2:70144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70144)

  Источник: [decode.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-363) · [Адаптер LMX: image.lm2:70144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70144) · [decode.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-365) · [Адаптер LMX: image.lm2:70144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70144)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b2d698f8b40eca13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDecGetYUVA`](../../docs/core_catalog/bindings/image.lm2#L70139)

  То же, что и выше, для получения изображения YUVA. Возвращает pointer на плоскость яркости или NULL в случае ошибки. Если информация об альфе отсутствует, будет возвращен pointer альфа «*a» NULL.

  **Форма вызова [`WebPIDecGetYUVA`](../../docs/core_catalog/bindings/image.lm2#L70139):**

  ```lm2
  image\libwebp\WebPIDecGetYUVA(input_idec input_last_y input_u input_v input_a input_width input_height input_stride input_uv_stride input_a_stride)
  ```

  **Реализация C:** [idec_dec.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-893)

  Источник: [decode.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-355) · [Адаптер LMX: image.lm2:70114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70114) · [decode.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-358) · [Адаптер LMX: image.lm2:70114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70114)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_40d124326ab6c82f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/bindings/image.lm2#L76934)

  **Форма вызова [`stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/bindings/image.lm2#L76934):**

  ```lm2
  image\stb\stbi_zlib_decode_malloc_guesssize_headerflag(input_buffer input_len input_initial_size input_outlen input_parse_header)
  ```

  **Реализация в заголовке:** [stb_image.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-4621) · [Адаптер LMX: image.lm2:76921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76921)

  Источник: [stb_image.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:76921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76921) · [stb_image.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:76921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76921)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c66a0c5218e9642b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:594 (stb: stbi_zlib_decode_malloc_guesssize_headerflag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:76921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76921)

- [`image\stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/bindings/image.lm2#L77586)

  **Форма вызова [`stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/bindings/image.lm2#L77586):**

  ```lm2
  image\stb\stbi_zlib_decode_noheader_buffer(input_obuffer input_olen input_ibuffer input_ilen)
  ```

  **Реализация в заголовке:** [stb_image.h:4664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-4664) · [Адаптер LMX: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77567)

  Источник: [stb_image.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77567) · [stb_image.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77567)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8762bef6a229dccd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:599 (stb: stbi_zlib_decode_noheader_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77567)

- [`image\stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/bindings/image.lm2#L76955)

  **Форма вызова [`stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/bindings/image.lm2#L76955):**

  ```lm2
  image\stb\stbi_zlib_decode_noheader_malloc(input_buffer input_len input_outlen)
  ```

  Источник: [stb_image.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76939) · [stb_image.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76939)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c9689ef6f7256d9e).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:598 (stb: stbi_zlib_decode_noheader_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76939)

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

- [`image\WebPAnimDecoderGetNext`](../../docs/core_catalog/bindings/image.lm2#L69274)

  Получите следующий frame из 'dec' на основе parameter, предоставленных WebPAnimDecoderNew(). Это будет полностью реконструированный холст размера canvas_width * 4 * canvas_height, а не только подпрямоугольник frame. Возвращенный buffer 'buf' действителен только до следующего вызова WebPAnimDecoderGetNext(), WebPAnimDecoderReset() или WebPAnimDecoderDelete(). parameter: dec - instance декодера (вход/выход), из которого должен быть получен следующий frame. buf — декодированный frame (out). timestamp — (out) timestamp frame в миллисекундах.

  **Результат:** Ложь, если какой-либо из argument равен NULL, или если произошла ошибка синтаксического анализа или декодирования, или если frame больше нет. В противном случае возвращает true.

  **Форма вызова [`WebPAnimDecoderGetNext`](../../docs/core_catalog/bindings/image.lm2#L69274):**

  ```lm2
  image\libwebp\WebPAnimDecoderGetNext(input_dec input_buf input_timestamp)
  ```

  **Реализация C:** [anim_decode.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-331)

  Источник: [demux.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-316) · [Адаптер LMX: image.lm2:69259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69259) · [demux.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-328) · [Адаптер LMX: image.lm2:69259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69259)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_13a135dceeaaa027).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/bindings/image.lm2#L70781)

  Проверьте, осталось ли еще frame для декодирования. parameter: dec - instance декодера (in), который необходимо проверить.

  **Результат:** Верно, если 'dec' не является NULL и некоторые frame еще не декодированы.
  В противном случае возвращает ложь.

  **Форма вызова [`WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/bindings/image.lm2#L70781):**

  ```lm2
  image\libwebp\WebPAnimDecoderHasMoreFrames(input_dec)
  ```

  <a id="worked-capi_dfcac8f66bb386c1"></a>
  **Пример на LMX · `WebPAnimDecoderHasMoreFrames`**

  Соберём входные данные для `WebPAnimDecoderHasMoreFrames` в одном описании метода.

  ```lm2
  ReadWebPAnimDecoderHasMoreFrames:
      const: @image\libwebp\WebPAnimDecoder: dec
      return: image\libwebp\WEBP_NODISCARD_int
      run:
          return: image\libwebp\WebPAnimDecoderHasMoreFrames(dec)
  ```

  При вызове `run` получим значение типа `WEBP_NODISCARD_int`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [anim_decode.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-453)

  Источник: [demux.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-332) · [Адаптер LMX: image.lm2:70774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70774) · [demux.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-338) · [Адаптер LMX: image.lm2:70774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70774)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_dfcac8f66bb386c1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIAppend`](../../docs/core_catalog/bindings/image.lm2#L69460)

  Копирует и декодирует следующие доступные данные. Возвращает VP8_STATUS_OK, когда изображение успешно декодировано. Возвращает VP8_STATUS_SUSPENDED, если ожидается больше данных. В остальных случаях возвращает ошибку.

  **Форма вызова [`WebPIAppend`](../../docs/core_catalog/bindings/image.lm2#L69460):**

  ```lm2
  image\libwebp\WebPIAppend(input_idec input_data input_data_size)
  ```

  **Реализация C:** [idec_dec.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-804)

  Источник: [decode.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-330) · [Адаптер LMX: image.lm2:69449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69449) · [decode.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-333) · [Адаптер LMX: image.lm2:69449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69449)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_bf53114ed94e0da4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDecode`](../../docs/core_catalog/bindings/image.lm2#L68890)

  Создайте экземпляр нового object инкрементного декодера с запрошенной конфигурацией. Битовый поток можно передать с помощью parameter 'data' и 'data_size', и в этом случае функции будут проанализированы и сохранены в config->input. В противном случае 'data' может быть NULL, и анализ не произойдет.

  **Форма вызова [`WebPIDecode`](../../docs/core_catalog/bindings/image.lm2#L68890):**

  ```lm2
  image\libwebp\WebPIDecode(input_data input_data_size input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте экземпляр нового object инкрементного декодера с запрошенной конфигурацией. Битовый поток можно передать с помощью parameter 'data' и 'data_size', и в этом случае функции будут проанализированы и сохранены в config->input. В противном случае 'data' может быть NULL, и анализ не произойдет.

  Обратите внимание, что 'config' также может быть NULL, и в этом случае используется конфигурация по умолчанию. Если 'config' не NULL, он должен пережить object WebPIDecoder, поскольку будут использоваться некоторые ссылки на его field. Внутренняя копия 'config' не создается.

  Возвращаемый object WebPIDecoder всегда необходимо удалять, вызывая WebPIDelete(). Возвращает NULL в случае ошибки (и config->status тогда будет отражать состояние ошибки, если оно доступно).

  </details>

  **Реализация C:** [idec_dec.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-665)

  Источник: [decode.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:68877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68877) · [decode.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-502) · [Адаптер LMX: image.lm2:68877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68877)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b7074d203398c28e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDecodedArea`](../../docs/core_catalog/bindings/image.lm2#L70109)

  Общий вызов для получения информации об отображаемой области. Если это не NULL, pointer влево/вправо/ширина/высота заполняются видимой прямоугольной областью. Возвращает NULL в случае, если object инкрементального декодера находится в недопустимом состоянии. В противном случае возвращает pointer на внутреннее представление. Эта structure доступна read-only, привязана к сроку службы WebPIDecoder и не должна изменяться.

  **Форма вызова [`WebPIDecodedArea`](../../docs/core_catalog/bindings/image.lm2#L70109):**

  ```lm2
  image\libwebp\WebPIDecodedArea(input_idec input_left input_top input_width input_height)
  ```

  **Реализация C:** [idec_dec.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-861)

  Источник: [decode.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-372) · [Адаптер LMX: image.lm2:70092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70092) · [decode.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-378) · [Адаптер LMX: image.lm2:70092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70092)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3decc44ce71f3c18).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIDelete`](../../docs/core_catalog/bindings/image.lm2#L70650)

  Удаляет object WebPIDecoder и связанную с ним memory. Всегда должен вызываться, если WebPINewDecoder, WebPINewRGB или WebPINewYUV завершились успешно.

  **Форма вызова [`WebPIDelete`](../../docs/core_catalog/bindings/image.lm2#L70650):**

  ```lm2
  image\libwebp\WebPIDelete(input_idec)
  ```

  **Реализация C:** [idec_dec.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-693)

  Источник: [decode.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-326) · [Адаптер LMX: image.lm2:70644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70644) · [decode.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-328) · [Адаптер LMX: image.lm2:70644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70644)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_bce7062b00b5902f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPINewDecoder`](../../docs/core_catalog/bindings/image.lm2#L70617)

  Создает новый инкрементный декодер с предоставленным parameter buffer. Этому output_buffer можно передать NULL, и в этом случае используется output buffer по умолчанию (с MODE_RGB). В противном случае сохраняется внутренняя ссылка на 'output_buffer', а это означает, что срок жизни 'output_buffer' должен быть больше, чем у возвращаемого object WebPIDecoder.

  **Форма вызова [`WebPINewDecoder`](../../docs/core_catalog/bindings/image.lm2#L70617):**

  ```lm2
  image\libwebp\WebPINewDecoder(input_output_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создает новый инкрементный декодер с предоставленным parameter buffer. Этому output_buffer можно передать NULL, и в этом случае используется output buffer по умолчанию (с MODE_RGB). В противном случае сохраняется внутренняя ссылка на 'output_buffer', а это означает, что срок жизни 'output_buffer' должен быть больше, чем у возвращаемого object WebPIDecoder.

  Предоставленное содержимое 'output_buffer' не должно изменяться между вызовами WebPIAppend() или WebPIUpdate(), если для parameter output_buffer.is_external_memory не установлено значение 0. В таком случае разрешено изменять pointer, размер и stride output_buffer.u.RGBA или output_buffer.u.YUVA при условии, что они остаются в допустимых пределах. Все остальные field WebPDecBuffer должны оставаться постоянными между вызовами.

  Возвращает NULL, если выделение не удалось.

  ------------------------------------------------------------------------------ Публичные function

  </details>

  **Реализация C:** [idec_dec.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-661)

  Источник: [idec_dec.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-658) · [decode.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-273) · [Адаптер LMX: image.lm2:70608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70608)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_0c211d5c4434c924).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPINewRGB`](../../docs/core_catalog/bindings/image.lm2#L68636)

  Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить выборки RGB/A, указанные 'csp', в предварительно выделенный buffer 'output_buffer'.

  **Форма вызова [`WebPINewRGB`](../../docs/core_catalog/bindings/image.lm2#L68636):**

  ```lm2
  image\libwebp\WebPINewRGB(input_csp input_output_buffer input_output_buffer_size input_output_stride)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить выборки RGB/A, указанные 'csp', в предварительно выделенный buffer 'output_buffer'. Размер этого buffer составляет не менее 'output_buffer_size', а stride (расстояние в byte между двумя строками развертки) определяется 'output_stride'. Кроме того, output_buffer можно передать NULL, и в этом случае output buffer будет выделен автоматически при запуске декодирования. Цветовое пространство 'csp' учитывается при выделении этого buffer. Все остальные parameter игнорируются. Возвращает NULL, если выделение не удалось или некоторые parameter недействительны.

  ------------------------------------------------------------------------------ Обертка для WebPINewDecoder

  </details>

  **Реализация C:** [idec_dec.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-715)

  Источник: [idec_dec.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-712) · [decode.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-288) · [Адаптер LMX: image.lm2:68620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68620)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7ff7f15c485b24fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPINewYUV`](../../docs/core_catalog/bindings/image.lm2#L70400)

  Устаревшая версия выше, без альфа-плоскости. Сохранено для обратной совместимости.

  **Форма вызова [`WebPINewYUV`](../../docs/core_catalog/bindings/image.lm2#L70400):**

  ```lm2
  image\libwebp\WebPINewYUV(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
  ```

  **Реализация C:** [idec_dec.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-782)

  Источник: [decode.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-319) · [Адаптер LMX: image.lm2:70378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70378) · [decode.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-321) · [Адаптер LMX: image.lm2:70378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70378)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_0059a7469d5b820e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPINewYUVA`](../../docs/core_catalog/bindings/image.lm2#L70373)

  Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить необработанные образцы яркости/цветности в предварительно выделенные плоскости, если они предоставлены. Плоскость яркости определяется pointer 'luma', размером 'luma_size' и stride 'luma_stride'. Аналогично, плоскость цветности-u задается parameter 'u', 'u_size'  и 'u_stride', а плоскость цветности-v — 'v' и 'v_size'.

  **Форма вызова [`WebPINewYUVA`](../../docs/core_catalog/bindings/image.lm2#L70373):**

  ```lm2
  image\libwebp\WebPINewYUVA(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride input_a input_a_size input_a_stride)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить необработанные образцы яркости/цветности в предварительно выделенные плоскости, если они предоставлены. Плоскость яркости определяется pointer 'luma', размером 'luma_size' и stride 'luma_stride'. Аналогично, плоскость цветности-u задается parameter 'u', 'u_size'  и 'u_stride', а плоскость цветности-v — 'v' и 'v_size'.

  То же самое и с альфа-плоскостью. pointer 'a' можно передать через NULL, если плоскость прозрачности не интересует. И наоборот, 'luma' может быть передан NULL, если предварительно выделенные плоскости не указаны. В этом случае output buffer будет автоматически выделен (с помощью MODE_YUVA) при запуске декодирования.

  Все parameter тогда игнорируются. Возвращает NULL, если выделение не удалось или parameter недействителен.

  </details>

  **Реализация C:** [idec_dec.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-739)

  Источник: [decode.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-302) · [Адаптер LMX: image.lm2:70343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70343) · [decode.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-313) · [Адаптер LMX: image.lm2:70343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70343)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_2cee5b557c32f941).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIUpdate`](../../docs/core_catalog/bindings/image.lm2#L69470)

  Вариант вышеуказанной function, который будет использоваться, когда buffer данных с самого начала содержит частичные данные. В этом случае buffer данных не копируется во внутреннюю memory. Обратите внимание, что значение pointer 'data' может меняться между вызовами WebPIUpdate, например, когда размер buffer данных изменяется для соответствия большим данным.

  **Форма вызова [`WebPIUpdate`](../../docs/core_catalog/bindings/image.lm2#L69470):**

  ```lm2
  image\libwebp\WebPIUpdate(input_idec input_data input_data_size)
  ```

  **Реализация C:** [idec_dec.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fidec_dec.c&lang=ru#line-825)

  Источник: [decode.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-336) · [Адаптер LMX: image.lm2:69449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69449) · [decode.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-341) · [Адаптер LMX: image.lm2:69449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69449)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_ef922be3d8759220).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPInitDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L70594)

  Инициализируйте structure как пустую. Должен быть вызван перед любым другим использованием. Возвращает false в случае несоответствия версий

  **Форма вызова [`WebPInitDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L70594):**

  ```lm2
  image\libwebp\WebPInitDecBuffer(input_buffer)
  ```

  **Реализация в заголовке:** [decode.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-224) · [Адаптер LMX: image.lm2:70587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70587)

  Источник: [decode.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-222) · [Адаптер LMX: image.lm2:70587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70587) · [decode.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-224) · [Адаптер LMX: image.lm2:70587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70587)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_1b850d7d394cb499).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPInitDecBufferInternal`](../../docs/core_catalog/bindings/image.lm2#L69431)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPInitDecBufferInternal`](../../docs/core_catalog/bindings/image.lm2#L69431):**

  ```lm2
  image\libwebp\WebPInitDecBufferInternal(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------- Конструкторы/деструкторы

  </details>

  **Реализация C:** [buffer_dec.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=ru#line-233)

  Источник: [buffer_dec.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=ru#line-230) · [decode.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-219) · [Адаптер LMX: image.lm2:69423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69423)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_75c532d2ee127464).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPInitDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L70629)

  Инициализируйте конфигурацию как пустую. Эту function всегда следует вызывать первой, если не требуется вызывать WebPGetFeatures(). Возвращает false в случае несоответствующей версии.

  **Форма вызова [`WebPInitDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L70629):**

  ```lm2
  image\libwebp\WebPInitDecoderConfig(input_config)
  ```

  **Реализация в заголовке:** [decode.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:70622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70622)

  Источник: [decode.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-478) · [Адаптер LMX: image.lm2:70622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70622) · [decode.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:70622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70622)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_f5a5d54ac7373102).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPInitDecoderConfigInternal`](../../docs/core_catalog/bindings/image.lm2#L69444)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPInitDecoderConfigInternal`](../../docs/core_catalog/bindings/image.lm2#L69444):**

  ```lm2
  image\libwebp\WebPInitDecoderConfigInternal(input_arg1 input_arg2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------------ Расширенное декодирование API

  </details>

  **Реализация C:** [webp_dec.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-739)

  Источник: [webp_dec.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-736) · [decode.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:69436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69436)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_a70d581cb47c50cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIsAlphaMode`](../../docs/core_catalog/bindings/image.lm2#L68204)

  **Форма вызова [`WebPIsAlphaMode`](../../docs/core_catalog/bindings/image.lm2#L68204):**

  ```lm2
  image\libwebp\WebPIsAlphaMode(input_mode)
  ```

  **Реализация в заголовке:** [decode.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-171) · [Адаптер LMX: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68199)

  Источник: [decode.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-171) · [Адаптер LMX: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68199)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_f6024dfd2dc0da83).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIsPremultipliedMode`](../../docs/core_catalog/bindings/image.lm2#L68210)

  Несколько полезных макросов:

  **Форма вызова [`WebPIsPremultipliedMode`](../../docs/core_catalog/bindings/image.lm2#L68210):**

  ```lm2
  image\libwebp\WebPIsPremultipliedMode(input_mode)
  ```

  **Реализация в заголовке:** [decode.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-166) · [Адаптер LMX: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68199)

  Источник: [decode.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-165) · [Адаптер LMX: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68199) · [decode.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-166) · [Адаптер LMX: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68199)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_488d43f9ec949f60).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPIsRGBMode`](../../docs/core_catalog/bindings/image.lm2#L68215)

  **Форма вызова [`WebPIsRGBMode`](../../docs/core_catalog/bindings/image.lm2#L68215):**

  ```lm2
  image\libwebp\WebPIsRGBMode(input_mode)
  ```

  **Реализация в заголовке:** [decode.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68199)

  Источник: [decode.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:68199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68199)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_2dee8587081f65cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\spng_decode_row`](../../docs/core_catalog/bindings/image.lm2#L67258)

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

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_decode_row`](../../docs/core_catalog/bindings/image.lm2#L67258):**

  ```lm2
  image\libspng\spng_decode_row(input_ctx input_out input_len)
  ```

  **Реализация C:** [spng.c:3551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3551)

  Источник: [spng.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:67249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249) · [example.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-200)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_9b1d4c0ba9c35ee1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:470 (libspng: spng_decode_row)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:67249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249)

- [`image\spng_decode_scanline`](../../docs/core_catalog/bindings/image.lm2#L67266)

  Прогрессивное декодирование

  **Форма вызова [`spng_decode_scanline`](../../docs/core_catalog/bindings/image.lm2#L67266):**

  ```lm2
  image\libspng\spng_decode_scanline(input_ctx input_out input_len)
  ```

  **Реализация C:** [spng.c:3289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3289)

  Источник: [spng.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-468) · [Адаптер LMX: image.lm2:67249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249) · [spng.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-469) · [Адаптер LMX: image.lm2:67249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ec227e9e25325ecb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:469 (libspng: spng_decode_scanline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-469) · [Адаптер LMX: image.lm2:67249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67249)

- [`image\stbi_load_gif_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78056)

  для stbi_load_from_file pointer файла остается сразу после изображения

  **Форма вызова [`stbi_load_gif_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78056):**

  ```lm2
  image\stb\stbi_load_gif_from_memory(input_buffer input_len input_delays input_x input_y input_z input_comp input_req_comp)
  ```

  **Реализация в заголовке:** [stb_image.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1502) · [Адаптер LMX: image.lm2:78036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78036)

  Источник: [stb_image.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:78036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78036) · [stb_image.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:78036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78036)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b5b10c442ca2b571).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:475 (stb: stbi_load_gif_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:78036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78036)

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

- [`image\LoadBMP`](../../docs/core_catalog/bindings/image.lm2#L74443)

  Загрузите изображение BMP из файла.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadBMP`](../../docs/core_catalog/bindings/image.lm2#L74443):**

  ```lm2
  image\sdl\LoadBMP(input_file)
  ```

  <a id="worked-capi_3a7bce868151416f"></a>
  **Пример на LMX · `SDL_LoadBMP`**

  Сохраним адрес, возвращённый `LoadBMP`, и проверим его перед обращением к данным.

  ```lm2
  @image\sdl\SDL_Surface: address := image\sdl\LoadBMP(file)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Новую поверхность следует освободить с помощью SDL_DestroySurface(). Невыполнение этого требования приведет к утечке memory.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroySurface
  са: SDL_LoadBMP_IO
  са: SDL_SaveBMP

  </details>

  **Реализация C:** [SDL_bmp.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_bmp.c&lang=ru#line-676)

  Источник: [SDL_surface.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-574) · [Адаптер LMX: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74436) · [SDL_surface.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-592) · [Адаптер LMX: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74436)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a7bce868151416f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadBMP](https://wiki.libsdl.org/SDL3/SDL_LoadBMP) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\LoadBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L74696)

  Загрузите изображение BMP из доступного для поиска stream данных SDL.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L74696):**

  ```lm2
  image\sdl\LoadBMP_IO(input_src input_closeio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Новую поверхность следует освободить с помощью SDL_DestroySurface(). Невыполнение этого требования приведет к утечке memory.

  Функцию можно вызывать из любого потока.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_DestroySurface
  са: SDL_LoadBMP
  са: SDL_SaveBMP_IO

  </details>

  **Реализация C:** [SDL_bmp.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_bmp.c&lang=ru#line-210)

  Источник: [SDL_surface.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-552) · [Адаптер LMX: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74687) · [SDL_surface.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-572) · [Адаптер LMX: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39fc47f9b0415e49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadBMP_IO](https://wiki.libsdl.org/SDL3/SDL_LoadBMP_IO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\LoadPNG`](../../docs/core_catalog/bindings/image.lm2#L74450)

  Загрузите изображение PNG из файла.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadPNG`](../../docs/core_catalog/bindings/image.lm2#L74450):**

  ```lm2
  image\sdl\LoadPNG(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это задумано как удобная function для загрузки изображений из надежных источников. Если вы хотите загружать произвольные изображения, вам следует использовать libpng или другую библиотеку загрузки изображений, разработанную с учетом требований безопасности.

  Новую поверхность следует освободить с помощью SDL_DestroySurface(). Невыполнение этого требования приведет к утечке memory.

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_DestroySurface
  са: SDL_LoadPNG_IO
  са: SDL_SavePNG

  </details>

  **Реализация C:** [SDL_stb.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stb.c&lang=ru#line-416)

  Источник: [SDL_surface.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-670) · [Адаптер LMX: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74436) · [SDL_surface.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-692) · [Адаптер LMX: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74436)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1608d6c1b448c77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadPNG](https://wiki.libsdl.org/SDL3/SDL_LoadPNG) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\LoadPNG_IO`](../../docs/core_catalog/bindings/image.lm2#L74704)

  Загрузите изображение PNG из доступного для поиска stream данных SDL.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadPNG_IO`](../../docs/core_catalog/bindings/image.lm2#L74704):**

  ```lm2
  image\sdl\LoadPNG_IO(input_src input_closeio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это задумано как удобная function для загрузки изображений из надежных источников. Если вы хотите загружать произвольные изображения, вам следует использовать libpng или другую библиотеку загрузки изображений, разработанную с учетом требований безопасности.

  Новую поверхность следует освободить с помощью SDL_DestroySurface(). Невыполнение этого требования приведет к утечке memory.

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_DestroySurface
  са: SDL_LoadPNG
  са: SDL_SavePNG_IO

  </details>

  **Реализация C:** [SDL_stb.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stb.c&lang=ru#line-389)

  Источник: [SDL_surface.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-644) · [Адаптер LMX: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74687) · [SDL_surface.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-668) · [Адаптер LMX: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_439de9e0bb774c60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadPNG_IO](https://wiki.libsdl.org/SDL3/SDL_LoadPNG_IO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\LoadSurface`](../../docs/core_catalog/bindings/image.lm2#L74457)

  Загрузите изображение BMP или PNG из файла.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadSurface`](../../docs/core_catalog/bindings/image.lm2#L74457):**

  ```lm2
  image\sdl\LoadSurface(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Новую поверхность следует освободить с помощью SDL_DestroySurface(). Невыполнение этого требования приведет к утечке memory.

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_DestroySurface
  са: SDL_LoadSurface_IO

  </details>

  **Реализация C:** [SDL_surface.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-3134)

  Источник: [SDL_surface.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74436) · [SDL_surface.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-550) · [Адаптер LMX: image.lm2:74436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74436)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a69859430d1651d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadSurface](https://wiki.libsdl.org/SDL3/SDL_LoadSurface) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\LoadSurface_IO`](../../docs/core_catalog/bindings/image.lm2#L74712)

  Загрузите изображение BMP или PNG из доступного для поиска stream данных SDL.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadSurface_IO`](../../docs/core_catalog/bindings/image.lm2#L74712):**

  ```lm2
  image\sdl\LoadSurface_IO(input_src input_closeio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Новую поверхность следует освободить с помощью SDL_DestroySurface(). Невыполнение этого требования приведет к утечке memory.

  Функцию можно вызывать из любого потока.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_DestroySurface
  са: SDL_LoadSurface

  </details>

  **Реализация C:** [SDL_surface.c:3114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-3114)

  Источник: [SDL_surface.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74687) · [SDL_surface.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:74687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74687)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_255061f3065f7ac7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_LoadSurface_IO](https://wiki.libsdl.org/SDL3/SDL_LoadSurface_IO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\jd_prepare`](../../docs/core_catalog/bindings/image.lm2#L82596)

  function TJpgDec API

  **Форма вызова [`jd_prepare`](../../docs/core_catalog/bindings/image.lm2#L82596):**

  ```lm2
  image\tjpgdec\jd_prepare(input_jd input_infunc input_pool input_sz_pool input_dev)
  ```

  **Реализация C:** [tjpgd.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-962)

  Источник: [tjpgd.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=ru#line-93) · [Адаптер LMX: image.lm2:82582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-82582) · [tjpgd.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=ru#line-94) · [Адаптер LMX: image.lm2:82582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-82582)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_tjpgdec.ru.md#method-capi_2d369764c2d816c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Исходники автора: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)

  <a id="scenario-more_systems_jpeg_blocks"></a>
  **Принять блоки декодированного JPEG**

  Дадим TJpgDec рабочую память и два обратных вызова: первый читает исходные байты, второй принимает прямоугольники RGB-пикселей.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_tjpgdec.lm2"

  MoreSystemsJpegBlocks:
      return: int
      run:
          image\tjpgdec\JDEC: decoder
          [4096]uchar: workspace
          TjpgNative\Transfer: io
          io\offset := 0
          io\pixels := 0
          Standard\assert(image\tjpgdec\jd_prepare(@decoder TjpgNative\inputCallback() @workspace[0] 4096 @io) = TjpgNative\JDR_OK())
          Standard\assert(decoder\width = 8 && decoder\height = 8)
          Standard\assert(image\tjpgdec\jd_decomp(@decoder TjpgNative\outputCallback() 0) = TjpgNative\JDR_OK())
          Standard\assert(io\pixels = 64)
          Standard\puts("TJpgDec: 64 RGB pixels received")
          return: 0
  ```

  Декодирование изображения 8 × 8 передаёт 64 пикселя. Обратный вызов проверяет, что все три канала каждого пикселя равны 128.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_blocks.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_blocks.lm3&lang=ru&ref=main#line-1)

- [`image\lodepng_decode24_file`](../../docs/core_catalog/bindings/image.lm2#L71803)

  То же, что lodepng_decode_file, но всегда декодирует в 24-битное необработанное изображение RGB.

  **Форма вызова [`lodepng_decode24_file`](../../docs/core_catalog/bindings/image.lm2#L71803):**

  ```lm2
  image\lodepng\lodepng_decode24_file(input_out input_w input_h input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5621)

  Источник: [lodepng.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-181) · [Адаптер LMX: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71791) · [lodepng.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71791)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_4ef60fb082640e25).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:185 (lodepng: lodepng_decode24_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71791)

- [`image\lodepng_decode32_file`](../../docs/core_catalog/bindings/image.lm2#L71812)

  То же, что lodepng_decode_file, но всегда декодирует в 32-битное необработанное изображение RGBA.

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

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_decode32_file`](../../docs/core_catalog/bindings/image.lm2#L71812):**

  ```lm2
  image\lodepng\lodepng_decode32_file(input_out input_w input_h input_filename)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5617)

  Источник: [lodepng.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-174) · [Адаптер LMX: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71791) · [lodepng.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71791)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a957778a973168d6).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:178 (lodepng: lodepng_decode32_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:71791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71791)

- [`image\lodepng_decode_file`](../../docs/core_catalog/bindings/image.lm2#L71834)

  Загрузите PNG с диска из файла с заданным именем. То же, что и другие function декодирования, но вместо этого принимает на вход имя файла.

  **Форма вызова [`lodepng_decode_file`](../../docs/core_catalog/bindings/image.lm2#L71834):**

  ```lm2
  image\lodepng\lodepng_decode_file(input_out input_w input_h input_filename input_colortype input_bitdepth)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:5603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5603)

  Источник: [lodepng.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:71817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71817) · [lodepng.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-170) · [Адаптер LMX: image.lm2:71817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71817)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_0727a498dc88b698).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:170 (lodepng: lodepng_decode_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-170) · [Адаптер LMX: image.lm2:71817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71817)

- [`image\lodepng_load_file`](../../docs/core_catalog/bindings/image.lm2#L71609)

  Загрузите файл с диска в buffer. function выделяет выходной buffer, и после использования его следует освободить.

  **Результат:** error code (0 означает «ОК»)

  Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и декодирования в memory можно использовать внешний method.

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

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_load_file`](../../docs/core_catalog/bindings/image.lm2#L71609):**

  ```lm2
  image\lodepng\lodepng_load_file(input_out input_outsize input_filename)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-377)

  Источник: [lodepng.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1168) · [Адаптер LMX: image.lm2:71597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71597) · [lodepng.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1179) · [Адаптер LMX: image.lm2:71597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71597)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_849b11263f6983ce).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1179 (lodepng: lodepng_load_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1179) · [Адаптер LMX: image.lm2:71597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71597)

- [`image\stbi_load_16_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77922)

  **Форма вызова [`stbi_load_16_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77922):**

  ```lm2
  image\stb\stbi_load_16_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Реализация в заголовке:** [stb_image.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1474) · [Адаптер LMX: image.lm2:77907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77907)

  Источник: [stb_image.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:77907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77907)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_52b404e7dfec095c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:488 (stb: stbi_load_16_from_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:77907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77907)

- [`image\stbi_load_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77903)

  **Форма вызова [`stbi_load_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77903):**

  ```lm2
  image\stb\stbi_load_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Реализация в заголовке:** [stb_image.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1491) · [Адаптер LMX: image.lm2:77888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77888)

  Источник: [stb_image.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:77888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77888)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_63f4398042afd023).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:466 (stb: stbi_load_from_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:77888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77888)

- [`image\stbi_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L77210)

  **Форма вызова [`stbi_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L77210):**

  ```lm2
  image\stb\stbi_load_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Реализация в заголовке:** [stb_image.h:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1434) · [Адаптер LMX: image.lm2:77197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77197)

  Источник: [stb_image.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:77197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_89715e7a5d12f9cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:470 (stb: stbi_load_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:77197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77197)

- [`image\stbi_load_from_file_16`](../../docs/core_catalog/bindings/image.lm2#L77227)

  **Форма вызова [`stbi_load_from_file_16`](../../docs/core_catalog/bindings/image.lm2#L77227):**

  ```lm2
  image\stb\stbi_load_from_file_16(input_f input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Реализация в заголовке:** [stb_image.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1444) · [Адаптер LMX: image.lm2:77214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77214)

  Источник: [stb_image.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:77214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77214)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_93e91ba8166864dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:492 (stb: stbi_load_from_file_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:77214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77214)

- [`image\stbi_loadf_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77884)

  **Форма вызова [`stbi_loadf_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77884):**

  ```lm2
  image\stb\stbi_loadf_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Реализация в заголовке:** [stb_image.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1540) · [Адаптер LMX: image.lm2:77869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77869)

  Источник: [stb_image.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-501) · [Адаптер LMX: image.lm2:77869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77869)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_16e530e2fafb691d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:501 (stb: stbi_loadf_from_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-501) · [Адаптер LMX: image.lm2:77869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77869)

- [`image\stbi_loadf_from_file`](../../docs/core_catalog/bindings/image.lm2#L77193)

  **Форма вызова [`stbi_loadf_from_file`](../../docs/core_catalog/bindings/image.lm2#L77193):**

  ```lm2
  image\stb\stbi_loadf_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Реализация в заголовке:** [stb_image.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1561) · [Адаптер LMX: image.lm2:77180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77180)

  Источник: [stb_image.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-505) · [Адаптер LMX: image.lm2:77180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8e39fc20fea207ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:505 (stb: stbi_loadf_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-505) · [Адаптер LMX: image.lm2:77180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77180)

<a id="example-capi_2d369764c2d816c7"></a>
#### Пример на LMX · `jd_prepare`

Источник содержит 16 нулевых байтов. Подготовим декодер, рабочую область на 4096 байтов и функцию `readBytes`, которая возвращает 0 на конце потока.

```lm2
ReadJpegHeader:
    @image\tjpgdec\JDEC: decoder
    image\tjpgdec\jd_prepare_infunc_callback: readBytes
    @: pool
    @: source
    return: image\tjpgdec\JRESULT
    run:
        size_t: capacity := 4096
        return: image\tjpgdec\jd_prepare(decoder readBytes pool capacity source)
```

До конца потока не найдено начало JPEG. Код `JDR_INP` (2) показывает, что продолжать декодирование нельзя.

[`jd_prepare`](../../docs/core_catalog/bindings/help/graphics_tjpgdec.ru.md#method-capi_2d369764c2d816c7) · [Исходные данные](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lm2#L64) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_tjpgdec.help.lm2#L81)

**Практические примеры**

- [Принять блоки декодированного JPEG](../../docs/core_catalog/bindings/help/graphics_tjpgdec.ru.md#scenario-more_systems_jpeg_blocks)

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

- [`image\ReadSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L75023)

  Извлекает один пиксель с поверхности.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReadSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L75023):**

  ```lm2
  image\sdl\ReadSurfacePixel(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ставит правильность выше скорости: она подходит для модульных тестов, но не предназначена для использования в игровом движке.

  Как и SDL_GetRGBA, здесь используется весь диапазон 0..255  при преобразовании компонентов цвета из format пикселей с количеством bit менее 8 на компонент RGB.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_surface.c:2760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2760)

  Источник: [SDL_surface.h:1657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-1657) · [Адаптер LMX: image.lm2:75004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75004) · [SDL_surface.h:1685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-1685) · [Адаптер LMX: image.lm2:75004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75004)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f49c37b8c186e64).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadSurfacePixel](https://wiki.libsdl.org/SDL3/SDL_ReadSurfacePixel) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\ReadSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L75051)

  Извлекает один пиксель с поверхности.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReadSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L75051):**

  ```lm2
  image\sdl\ReadSurfacePixelFloat(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ставит правильность выше скорости: она подходит для модульных тестов, но не предназначена для использования в игровом движке.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_surface.c:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2850)

  Источник: [SDL_surface.h:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-1687) · [Адаптер LMX: image.lm2:75028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75028) · [SDL_surface.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-1712) · [Адаптер LMX: image.lm2:75028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75028)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c90578d59c7e9bab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_ReadSurfacePixelFloat](https://wiki.libsdl.org/SDL3/SDL_ReadSurfacePixelFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/bindings/image.lm2#L70793)

  Возьмите внутренний object демультиплексора. Получение object демультиплексора может быть полезно, если вы хотите использовать операции, доступные только через демультиплексор; например чтобы получить метаданные XMP/EXIF/ICC . Возвращенный object демультиплексора принадлежит 'dec' и действителен только до следующего вызова WebPAnimDecoderDelete().

  **Форма вызова [`WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/bindings/image.lm2#L70793):**

  ```lm2
  image\libwebp\WebPAnimDecoderGetDemuxer(input_dec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter:
  dec — instance декодера (in), из которого должен быть получен object демультиплексора.

  </details>

  **Реализация C:** [anim_decode.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-468)

  Источник: [demux.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-349) · [Адаптер LMX: image.lm2:70785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70785) · [demux.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:70785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70785)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_18d57f56c95fea96).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L70488)

  Всегда следует вызывать для инициализации новой structure WebPAnimDecoderOptions перед изменением. Возвращает false в случае несоответствия версий. Прежде чем использовать object 'dec_options', WebPAnimDecoderOptionsInit() должен завершиться успешно.

  **Форма вызова [`WebPAnimDecoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L70488):**

  ```lm2
  image\libwebp\WebPAnimDecoderOptionsInit(input_dec_options)
  ```

  **Реализация в заголовке:** [demux.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-271) · [Адаптер LMX: image.lm2:70479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70479)

  Источник: [demux.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-267) · [Адаптер LMX: image.lm2:70479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70479) · [demux.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-271) · [Адаптер LMX: image.lm2:70479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70479)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_942e9c1c9740dc84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L69254)

  Внутренняя точка входа с проверкой версии.

  **Форма вызова [`WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L69254):**

  ```lm2
  image\libwebp\WebPAnimDecoderOptionsInitInternal(input_arg1 input_arg2)
  ```

  **Реализация C:** [anim_decode.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fanim_decode.c&lang=ru#line-64)

  Источник: [demux.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-263) · [Адаптер LMX: image.lm2:69245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69245) · [demux.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-264) · [Адаптер LMX: image.lm2:69245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69245)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_30b8d87f1888b07c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecode`](../../docs/core_catalog/bindings/image.lm2#L68873)

  Неинкрементная версия. Эта версия декодирует сразу все данные с учетом 'config'. Возвращает статус декодирования (который должен быть VP8_STATUS_OK, если декодирование прошло успешно). Обратите внимание, что 'config' не может быть NULL.

  **Форма вызова [`WebPDecode`](../../docs/core_catalog/bindings/image.lm2#L68873):**

  ```lm2
  image\libwebp\WebPDecode(input_data input_data_size input_config)
  ```

  **Реализация C:** [webp_dec.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-822)

  Источник: [decode.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-505) · [Адаптер LMX: image.lm2:68861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68861) · [decode.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-508) · [Адаптер LMX: image.lm2:68861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68861)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_591f64bd91e96981).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeARGB`](../../docs/core_catalog/bindings/image.lm2#L68942)

  То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные A, R, G, B, A, R, G, B....

  **Форма вызова [`WebPDecodeARGB`](../../docs/core_catalog/bindings/image.lm2#L68942):**

  ```lm2
  image\libwebp\WebPDecodeARGB(input_data input_data_size input_width input_height)
  ```

  **Реализация C:** [webp_dec.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-656)

  Источник: [decode.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-64) · [Адаптер LMX: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68930) · [decode.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-65) · [Адаптер LMX: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68930)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_cc476b7a228e3ee0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeARGBInto`](../../docs/core_catalog/bindings/image.lm2#L69028)

  **Форма вызова [`WebPDecodeARGBInto`](../../docs/core_catalog/bindings/image.lm2#L69028):**

  ```lm2
  image\libwebp\WebPDecodeARGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  **Реализация C:** [webp_dec.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-570)

  Источник: [decode.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-106) · [Адаптер LMX: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69014)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7050e504f2cc5009).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeBGR`](../../docs/core_catalog/bindings/image.lm2#L68951)

  То же, что и WebPDecodeRGB, но возвращает упорядоченные данные B, G, R, B, G, R....

  **Форма вызова [`WebPDecodeBGR`](../../docs/core_catalog/bindings/image.lm2#L68951):**

  ```lm2
  image\libwebp\WebPDecodeBGR(input_data input_data_size input_width input_height)
  ```

  **Реализация C:** [webp_dec.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-661)

  Источник: [decode.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-77) · [Адаптер LMX: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68930) · [decode.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-78) · [Адаптер LMX: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68930)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_acf44acd46b24af9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L68960)

  То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные B, G, R, A, B, G, R, A....

  **Форма вызова [`WebPDecodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L68960):**

  ```lm2
  image\libwebp\WebPDecodeBGRA(input_data input_data_size input_width input_height)
  ```

  **Реализация C:** [webp_dec.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-666)

  Источник: [decode.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-68) · [Адаптер LMX: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68930) · [decode.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-69) · [Адаптер LMX: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68930)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_02837e3b1257497e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeBGRAInto`](../../docs/core_catalog/bindings/image.lm2#L69038)

  **Форма вызова [`WebPDecodeBGRAInto`](../../docs/core_catalog/bindings/image.lm2#L69038):**

  ```lm2
  image\libwebp\WebPDecodeBGRAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  **Реализация C:** [webp_dec.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-580)

  Источник: [decode.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-109) · [Адаптер LMX: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69014)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c82e687311322e00).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeBGRInto`](../../docs/core_catalog/bindings/image.lm2#L69048)

  **Форма вызова [`WebPDecodeBGRInto`](../../docs/core_catalog/bindings/image.lm2#L69048):**

  ```lm2
  image\libwebp\WebPDecodeBGRInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  **Реализация C:** [webp_dec.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-575)

  Источник: [decode.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-118) · [Адаптер LMX: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69014)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_dfc8b2d3fbe836af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeRGB`](../../docs/core_catalog/bindings/image.lm2#L68970)

  То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные R, G, B, R, G, B.... Если битовый поток содержит прозрачность, он игнорируется.

  **Форма вызова [`WebPDecodeRGB`](../../docs/core_catalog/bindings/image.lm2#L68970):**

  ```lm2
  image\libwebp\WebPDecodeRGB(input_data input_data_size input_width input_height)
  ```

  **Реализация C:** [webp_dec.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-646)

  Источник: [decode.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-72) · [Адаптер LMX: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68930) · [decode.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68930)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_4b9f63238488dda1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L68981)

  Декодирует изображения WebP, на которые указывает 'data', и возвращает образцы RGBA вместе с размерами *ширины и *высоты. Выборки в memory располагаются в следующем порядке: R, G, B, A, R, G, B, A... в порядке сканирования (независимо от порядка байтов). Возвращенный pointer следует удалить, вызвав WebPFree(). Возвращает NULL в случае ошибки.

  **Форма вызова [`WebPDecodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L68981):**

  ```lm2
  image\libwebp\WebPDecodeRGBA(input_data input_data_size input_width input_height)
  ```

  **Реализация C:** [webp_dec.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-651)

  Источник: [decode.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-56) · [Адаптер LMX: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68930) · [decode.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-61) · [Адаптер LMX: image.lm2:68930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68930)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_bc8d3e78c0477a13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeRGBAInto`](../../docs/core_catalog/bindings/image.lm2#L69061)

  Эти пять function являются вариантами предыдущих и декодируют изображение непосредственно в заранее выделенный buffer 'output_buffer'. Максимальный объем памяти, доступный в этом buffer, обозначается 'output_buffer_size'. Если этого storage недостаточно (или произошла ошибка), возвращается NULL. В противном случае для удобства возвращается output_buffer. parameter 'output_stride' определяет расстояние (в byte) между строками развертки. Следовательно, ожидается, что output_buffer_size будет как минимум output_stride x высота изображения.

  **Форма вызова [`WebPDecodeRGBAInto`](../../docs/core_catalog/bindings/image.lm2#L69061):**

  ```lm2
  image\libwebp\WebPDecodeRGBAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  **Реализация C:** [webp_dec.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-565)

  Источник: [decode.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-95) · [Адаптер LMX: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69014) · [decode.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-103) · [Адаптер LMX: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69014)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c1b65e9bbb83cc6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeRGBInto`](../../docs/core_catalog/bindings/image.lm2#L69072)

  Варианты RGB и BGR. Здесь также информация о прозрачности, если она присутствует, будет удалена и проигнорирована.

  **Форма вызова [`WebPDecodeRGBInto`](../../docs/core_catalog/bindings/image.lm2#L69072):**

  ```lm2
  image\libwebp\WebPDecodeRGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  **Реализация C:** [webp_dec.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-560)

  Источник: [decode.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-113) · [Адаптер LMX: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69014) · [decode.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-115) · [Адаптер LMX: image.lm2:69014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69014)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_45e3764ce25cc545).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeYUV`](../../docs/core_catalog/bindings/image.lm2#L69009)

  Декодируйте изображения WebP, на которые указывает 'data', в format Y'UV(*).

  **Форма вызова [`WebPDecodeYUV`](../../docs/core_catalog/bindings/image.lm2#L69009):**

  ```lm2
  image\libwebp\WebPDecodeYUV(input_data input_data_size input_width input_height input_u input_v input_stride input_uv_stride)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Декодируйте изображения WebP, на которые указывает 'data', в format Y'UV(*). Возвращаемый pointer — это buffer выборок Y. По возвращении *u и *v будут указывать на данные цветности U и V. Эти buffer U и V не нужно передавать в WebPFree(), в отличие от возвращаемого buffer Y luma. Размеры плоскостей U и V равны (*width + 1) / 2  и (*height + 1) / 2. ). При возврате buffer Y имеет stride, возвращаемый как «*stride», а U и V имеют общий stride, возвращаемый как «*uv_stride». 'width' и 'height' могут быть NULL, остальные pointer быть не должны. Возвращает NULL в случае ошибки. (*) Также называется Y'CbCr. См.: https://en.wikipedia.org/wiki/YCbCr.

  </details>

  **Реализация C:** [webp_dec.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-671)

  Источник: [decode.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:68986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68986) · [decode.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-91) · [Адаптер LMX: image.lm2:68986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68986)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_fc1103b16018c4f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDecodeYUVInto`](../../docs/core_catalog/bindings/image.lm2#L69106)

  WebPDecodeYUVInto() — это вариант WebPDecodeYUV(), который работает непосредственно с предварительно выделенными buffer плоскостей яркости/цветности. Эта function требует передачи stride: одного для плоскости яркости и по одному для каждой из цветных. Размер каждого buffer плоскости передается как 'luma_size', 'u_size'  и 'v_size' соответственно. Возвращается pointer на плоскость яркости ('*luma') или NULL, если во время декодирования произошла ошибка (или если некоторые buffer оказались слишком маленькими).

  **Форма вызова [`WebPDecodeYUVInto`](../../docs/core_catalog/bindings/image.lm2#L69106):**

  ```lm2
  image\libwebp\WebPDecodeYUVInto(input_data input_data_size input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
  ```

  **Реализация C:** [webp_dec.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-585)

  Источник: [decode.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-122) · [Адаптер LMX: image.lm2:69077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69077) · [decode.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-129) · [Адаптер LMX: image.lm2:69077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69077)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_2a8dbbe51df85a97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetDecoderVersion`](../../docs/core_catalog/bindings/image.lm2#L70417)

  Возвращает номер версии декодера, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной/версии. Например: v2.5.7 — 0x020507.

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

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPGetDecoderVersion`](../../docs/core_catalog/bindings/image.lm2#L70417):**

  ```lm2
  image\libwebp\WebPGetDecoderVersion()
  ```

  **Реализация C:** [vp8_dec.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fvp8_dec.c&lang=ru#line-36)

  Источник: [decode.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-39) · [Адаптер LMX: image.lm2:70404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70404) · [decode.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-41) · [Адаптер LMX: image.lm2:70404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70404)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b4fa37c89c11a23d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPValidateDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L70827)

  Возвращает true, если 'config' не NULL и все parameter конфигурации находятся в допустимых диапазонах.

  **Форма вызова [`WebPValidateDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L70827):**

  ```lm2
  image\libwebp\WebPValidateDecoderConfig(input_config)
  ```

  **Реализация C:** [webp_dec.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fwebp_dec.c&lang=ru#line-759)

  Источник: [decode.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-486) · [Адаптер LMX: image.lm2:70821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70821) · [decode.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:70821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70821)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_08225e06c96dde3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\bmp_decode`](../../docs/core_catalog/bindings/image.lm2#L66729)

  Раскодируйте BMP

  **Результат:** BMP_OK об успехе

  **Форма вызова [`bmp_decode`](../../docs/core_catalog/bindings/image.lm2#L66729):**

  ```lm2
  image\libnsbmp\bmp_decode(input_bmp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function декодирует данные BMP так, что bmp->bitmap является допустимым изображением. Состояние bmp->decoded при выходе устанавливается на TRUE, так что можно легко определить, какие BMP находятся в полностью декодированном состоянии.

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1276)

  Источник: [libnsbmp.c:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1275) · [libnsbmp.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-192) · [Адаптер LMX: image.lm2:66722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66722)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_61e3e1c3a25bfd45).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:202 (libnsbmp: bmp_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-202) · [Адаптер LMX: image.lm2:66722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66722)

  <a id="scenario-more_data_nsbmp_pixel"></a>
  **Декодировать пиксель BMP в RGBA**

  Прочитаем встроенный BMP размером один на один пиксель. Обработчики выделяют буфер изображения; библиотека преобразует файловый порядок цветовых каналов в RGBA.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libnsbmp.lm2"
  include: "fixtures/more_data_nsbmp_pixel.lm3"

  NsbmpPixel:
      return: int
      run:
          image\libnsbmp\bmp_bitmap_callback_vt: callbacks := NsBmpNative\bitmapCallbacks()
          image\libnsbmp\bmp_image: bitmapImage
          Standard\assert(image\bmp_create(@bitmapImage, @callbacks) = NsBmpNative\BMP_OK())
          Standard\assert(image\bmp_analyse(@bitmapImage, 58, @BmpPixelFixture\bytes[0]) = NsBmpNative\BMP_OK())
          Standard\assert(bitmapImage\width = 1 && bitmapImage\height = 1)
          Standard\assert(image\bmp_decode(@bitmapImage) = NsBmpNative\BMP_OK())
          @uint8_t: pixel := NsBmpNative\pixelBuffer(bitmapImage\bitmap)
          Standard\assert(pixel[0] = 255 && pixel[1] = 0 && pixel[2] = 0 && pixel[3] = 255)
          image\bmp_finalise(@bitmapImage)
          Standard\puts("BMP 1 x 1: RGBA 255, 0, 0, 255")
          return: 0
  ```

  После анализа размеры равны 1×1, а декодированный пиксель — непрозрачный красный: 255, 0, 0, 255. Завершение декодера освобождает созданный буфер через обработчик destroy.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsbmp_pixel.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsbmp_pixel.lm3&lang=ru&ref=main#line-1)

- [`image\bmp_decode_trans`](../../docs/core_catalog/bindings/image.lm2#L66672)

  Декодируйте BMP с помощью "limited transparency".

  **Результат:** BMP_OK об успехе

  **Форма вызова [`bmp_decode_trans`](../../docs/core_catalog/bindings/image.lm2#L66672):**

  ```lm2
  image\libnsbmp\bmp_decode_trans(input_bmp input_transparent_colour)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Растровые изображения не имеют встроенной поддержки прозрачности.  Однако существует "trick", который используется в некоторых случаях, когда первый пиксель растрового изображения становится "transparency index".  Приложение декодирования может заменить этот index любым цветом фона, который оно выберет, чтобы создать иллюзию прозрачности.

  Когда использовать прозрачность, остается на усмотрение приложения декодирования.

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1343)

  Источник: [libnsbmp.c:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1342) · [libnsbmp.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-204) · [Адаптер LMX: image.lm2:66662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66662)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_a70ae5a64bd1bfb3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:220 (libnsbmp: bmp_decode_trans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-220) · [Адаптер LMX: image.lm2:66662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66662)

- [`image\cp_inflate`](../../docs/core_catalog/bindings/image.lm2#L2469)

  верните 1 в случае успеха, 0 в случае неудачи.

  **Форма вызова [`cp_inflate`](../../docs/core_catalog/bindings/image.lm2#L2469):**

  ```lm2
  image\cute_png\cp_inflate(input_in input_in_bytes input_out input_out_bytes)
  ```

  **Реализация в заголовке:** [cute_png.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-661) · [Адаптер LMX: image.lm2:2457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2457)

  Источник: [cute_png.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-141) · [Адаптер LMX: image.lm2:2457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2457) · [cute_png.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-142) · [Адаптер LMX: image.lm2:2457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2457)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_aaeba1d4aaa853bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_load_blank`](../../docs/core_catalog/bindings/image.lm2#L2356)

  **Форма вызова [`cp_load_blank`](../../docs/core_catalog/bindings/image.lm2#L2356):**

  ```lm2
  image\cute_png\cp_load_blank(input_w input_h)
  ```

  **Реализация в заголовке:** [cute_png.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1332) · [Адаптер LMX: image.lm2:2349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2349)

  Источник: [cute_png.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-171) · [Адаптер LMX: image.lm2:2349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2349)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_c045a2adb353bc95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_load_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2304)

  загружает индексированные (с палитрой) png-файлы, но не разделяет изображение на пиксели RGBA. Эти две function возвращают cp_indexed_image_t::pix как 0. В случае ошибок вызовите бесплатно cp_indexed_image_t::pix, когда закончите, или вызовите cp_free_indexed_png.

  **Форма вызова [`cp_load_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2304):**

  ```lm2
  image\cute_png\cp_load_indexed_png(input_file_name)
  ```

  **Реализация в заголовке:** [cute_png.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1407) · [Адаптер LMX: image.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2296)

  Источник: [cute_png.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2296) · [cute_png.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-181) · [Адаптер LMX: image.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2296)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_d6624ab61d095213).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_load_indexed_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2413)

  **Форма вызова [`cp_load_indexed_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2413):**

  ```lm2
  image\cute_png\cp_load_indexed_png_mem(input_png_data input_png_length)
  ```

  **Реализация в заголовке:** [cute_png.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1445) · [Адаптер LMX: image.lm2:2406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2406)

  Источник: [cute_png.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-182) · [Адаптер LMX: image.lm2:2406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2406)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_91c3e3dc9376e220).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_load_png`](../../docs/core_catalog/bindings/image.lm2#L2292)

  эти две function возвращают cp_image_t::pix как 0 в случае ошибок, вызовите бесплатно cp_image_t::pix после завершения или вызовите cp_free_png

  **Форма вызова [`cp_load_png`](../../docs/core_catalog/bindings/image.lm2#L2292):**

  ```lm2
  image\cute_png\cp_load_png(input_file_name)
  ```

  **Реализация в заголовке:** [cute_png.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1341) · [Адаптер LMX: image.lm2:2285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2285)

  Источник: [cute_png.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-167) · [Адаптер LMX: image.lm2:2285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2285) · [cute_png.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-169) · [Адаптер LMX: image.lm2:2285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2285)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_c45af86eae44e39f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_load_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2402)

  **Форма вызова [`cp_load_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2402):**

  ```lm2
  image\cute_png\cp_load_png_mem(input_png_data input_png_length)
  ```

  **Реализация в заголовке:** [cute_png.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1217) · [Адаптер LMX: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2395)

  Источник: [cute_png.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-170) · [Адаптер LMX: image.lm2:2395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2395)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_45d4b590b141bf91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_cute_png_alpha"></a>
  **Умножить цвет PNG на прозрачность**

  Прочитаем PNG из двух пикселей и умножим цветовые каналы на альфа-канал. Такое представление удобно для последующего смешивания изображений.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsCutePngAlpha:
      return: int
      run:
          image\cute_png\cp_image_t: pixels := image\cute_png\cp_load_png_mem(@SystemsFixtures\png[0] length(SystemsFixtures\png))
          Standard\assert(pixels\pix != 0 && pixels\w = 2 && pixels\h = 1)
          image\cute_png\cp_premultiply(@pixels)
          Standard\assert(pixels\pix[0]\r = 255 && pixels\pix[0]\a = 255)
          Standard\assert(pixels\pix[1]\g = 128 && pixels\pix[1]\a = 128)
          image\cute_png\cp_saved_png_t: encoded := image\cute_png\cp_save_png_to_memory(@pixels)
          Standard\assert(encoded\data != 0 && encoded\size > 0)
          image\cute_png\cp_image_t: restored := image\cute_png\cp_load_png_mem(encoded\data encoded\size)
          Standard\assert(restored\pix != 0 && restored\w = 2 && restored\h = 1)
          Standard\assert(Standard\memcmp(restored\pix pixels\pix 8) = 0)
          image\cute_png\cp_free_png(@restored)
          Standard\free(encoded\data)
          image\cute_png\cp_free_png(@pixels)
          Standard\puts("premultiplied green = 128; alpha = 128")
          return: 0
  ```

  Зелёный канал полупрозрачного пикселя меняется с 255 на 128, его альфа остаётся 128. Запись и повторное чтение PNG сохраняют эти байты.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_png_alpha.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_png_alpha.lm3&lang=ru&ref=main#line-1)

- [`image\cp_load_png_wh`](../../docs/core_catalog/bindings/image.lm2#L2429)

  Считывает w/h png без выполнения какой-либо другой распаковки или анализа.

  **Форма вызова [`cp_load_png_wh`](../../docs/core_catalog/bindings/image.lm2#L2429):**

  ```lm2
  image\cute_png\cp_load_png_wh(input_png_data input_png_length input_w input_h)
  ```

  **Реализация в заголовке:** [cute_png.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1380) · [Адаптер LMX: image.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2418)

  Источник: [cute_png.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-175) · [Адаптер LMX: image.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2418) · [cute_png.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:2418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2418)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_1f6c5ef8d872f001).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\jd_decomp`](../../docs/core_catalog/bindings/image.lm2#L82577)

  **Форма вызова [`jd_decomp`](../../docs/core_catalog/bindings/image.lm2#L82577):**

  ```lm2
  image\tjpgdec\jd_decomp(input_jd input_outfunc input_scale)
  ```

  **Реализация C:** [tjpgd.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-1118)

  Источник: [tjpgd.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=ru#line-95) · [Адаптер LMX: image.lm2:82568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-82568) · [tjpgd.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=ru#line-1119)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_tjpgdec.ru.md#method-capi_ad25fd77f65640fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Исходники автора: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)

- [`image\lodepng_decode`](../../docs/core_catalog/bindings/image.lm2#L71912)

  То же, что lodepng_decode_memory, но использует LodePNGState, чтобы разрешить пользовательские настройки и получить гораздо больше информации об изображении PNG и цветовом режиме.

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

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_decode`](../../docs/core_catalog/bindings/image.lm2#L71912):**

  ```lm2
  image\lodepng\lodepng_decode(input_out input_w input_h input_state input_in input_insize)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:5532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5532)

  Источник: [lodepng.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-980) · [Адаптер LMX: image.lm2:71895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71895) · [lodepng.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-984) · [Адаптер LMX: image.lm2:71895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71895)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_35d8146afdd8698b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:984 (lodepng: lodepng_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-984) · [Адаптер LMX: image.lm2:71895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71895)

- [`image\lodepng_decode24`](../../docs/core_catalog/bindings/image.lm2#L71853)

  То же, что lodepng_decode_memory, но всегда декодирует в 24-битное необработанное изображение RGB.

  **Форма вызова [`lodepng_decode24`](../../docs/core_catalog/bindings/image.lm2#L71853):**

  ```lm2
  image\lodepng\lodepng_decode24(input_out input_w input_h input_in input_insize)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:5598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5598)

  Источник: [lodepng.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71839) · [lodepng.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-160) · [Адаптер LMX: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71839)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a3f6bf3e99e19775).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:160 (lodepng: lodepng_decode24)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-160) · [Адаптер LMX: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71839)

- [`image\lodepng_decode32`](../../docs/core_catalog/bindings/image.lm2#L71863)

  То же, что lodepng_decode_memory, но всегда декодирует в 32-битное необработанное изображение RGBA.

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

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_decode32`](../../docs/core_catalog/bindings/image.lm2#L71863):**

  ```lm2
  image\lodepng\lodepng_decode32(input_out input_w input_h input_in input_insize)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:5594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5594)

  Источник: [lodepng.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-155) · [Адаптер LMX: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71839) · [lodepng.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-156) · [Адаптер LMX: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71839)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_caf3978dd36bb36a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:156 (lodepng: lodepng_decode32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-156) · [Адаптер LMX: image.lm2:71839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71839)

- [`image\lodepng_decode_memory`](../../docs/core_catalog/bindings/image.lm2#L71890)

  Преобразует данные PNG в memory в необработанные данные пикселей. После декодирования его размер на w*h*(byte на пиксель) byte больше, чем изначально. Количество byte на пиксель зависит от типа цвета и разрядности. Должен быть освобожден после использования с free(*out). Примечание. Для цветов 16 (bit на канал) используется format с прямым порядком byte, как в PNG.

  **Результат:** error code LodePNG (0 означает отсутствие ошибки).

  **Форма вызова [`lodepng_decode_memory`](../../docs/core_catalog/bindings/image.lm2#L71890):**

  ```lm2
  image\lodepng\lodepng_decode_memory(input_out input_w input_h input_in input_insize input_colortype input_bitdepth)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:5577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5577)

  Источник: [lodepng.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-136) · [Адаптер LMX: image.lm2:71868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71868) · [lodepng.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-151) · [Адаптер LMX: image.lm2:71868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71868)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_61b08626f94e1fb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:151 (lodepng: lodepng_decode_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-151) · [Адаптер LMX: image.lm2:71868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71868)

- [`image\lodepng_decoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L72051)

  **Форма вызова [`lodepng_decoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L72051):**

  ```lm2
  image\lodepng\lodepng_decoder_settings_init(input_settings)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:5626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5626)

  Источник: [lodepng.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-848) · [Адаптер LMX: image.lm2:72047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72047) · [lodepng.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-848) · [Адаптер LMX: image.lm2:72047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72047)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_55d09ab62f1b7a04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:848 (lodepng: lodepng_decoder_settings_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-848) · [Адаптер LMX: image.lm2:72047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72047)

- [`image\lodepng_inflate`](../../docs/core_catalog/bindings/image.lm2#L71676)

  Раздуть buffer. Накачивание — это этап декомпрессии сдувания. После использования buffer должен быть освобожден.

  **Форма вызова [`lodepng_inflate`](../../docs/core_catalog/bindings/image.lm2#L71676):**

  ```lm2
  image\lodepng\lodepng_inflate(input_out input_outsize input_in input_insize input_settings)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-1399)

  Источник: [lodepng.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1124) · [Адаптер LMX: image.lm2:71661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71661) · [lodepng.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1125) · [Адаптер LMX: image.lm2:71661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71661)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_68eb03b9f9913253).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1125 (lodepng: lodepng_inflate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1125) · [Адаптер LMX: image.lm2:71661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71661)

- [`image\njDecode`](../../docs/core_catalog/bindings/image.lm2#L72516)

  njDecode: декодировать изображение JPEG. Декодирует дамп memory файла JPEG во внутренние buffer. parameter: jpeg = pointer на дамп memory. размер = Размер файла JPEG.

  **Результат:** error code в случае неудачи или NJ_OK (ноль) в случае успеха.

  **Форма вызова [`njDecode`](../../docs/core_catalog/bindings/image.lm2#L72516):**

  ```lm2
  image\nanojpeg\njDecode(input_jpeg input_size)
  ```

  **Реализация C:** [nanojpeg.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-881)

  Источник: [nanojpeg.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-132) · [nanojpeg.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-138)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_1fe68c07d348c766).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\nsgif_frame_decode`](../../docs/core_catalog/bindings/image.lm2#L66916)

  Декодирует frame GIF.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_frame_decode`](../../docs/core_catalog/bindings/image.lm2#L66916):**

  ```lm2
  image\libnsgif\nsgif_frame_decode(input_gif input_frame input_bitmap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1951)

  Источник: [gif.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1950) · [nsgif.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-348) · [Адаптер LMX: image.lm2:66904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66904)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_bf297ee77f7bb39e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:358 (libnsgif: nsgif_frame_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-358) · [Адаптер LMX: image.lm2:66904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66904)

  <a id="scenario-more_data_nsgif_frame"></a>
  **Декодировать кадр GIF**

  Передадим декодеру встроенный GIF и явно отметим окончание данных. После сканирования можно проверить размеры и число кадров, прежде чем выделять изображение кадра.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libnsgif.lm2"
  include: "fixtures/more_data_nsgif_frame.lm3"

  NsgifFrame:
      return: int
      run:
          NsGifNative\BitmapCallbacks: callbacks := NsGifNative\bitmapCallbacks()
          @image\libnsgif\nsgif_t: decoder
          @image\libnsgif\nsgif_bitmap_t: bitmap
          Standard\assert(image\nsgif_create(@callbacks, NsGifNative\NSGIF_BITMAP_FMT_R8G8B8A8(), @decoder) = NsGifNative\NSGIF_OK())
          Standard\assert(image\nsgif_data_scan(decoder, 35, @GifFrameFixture\bytes[0]) = NsGifNative\NSGIF_OK())
          image\nsgif_data_complete(decoder)
          const: @image\libnsgif\nsgif_info_t: info := image\nsgif_get_info(decoder)
          Standard\assert(info != 0 && info\width = 1 && info\height = 1 && info\frame_count = 1)
          Standard\assert(image\nsgif_frame_decode(decoder, 0, @bitmap) = NsGifNative\NSGIF_OK())
          @uint8_t: pixel := NsGifNative\pixelBuffer(bitmap)
          Standard\assert(pixel[0] = 255 && pixel[1] = 0 && pixel[2] = 0 && pixel[3] = 255)
          image\nsgif_destroy(decoder)
          Standard\puts("GIF frame 0: RGBA 255, 0, 0, 255")
          return: 0
  ```

  GIF содержит один кадр размером 1×1 с непрозрачным красным пикселем. Декодер владеет буфером кадра и освобождает его через переданные обработчики.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsgif_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsgif_frame.lm3&lang=ru&ref=main#line-1)

- [`image\qoi_decode`](../../docs/core_catalog/bindings/image.lm2#L73193)

  Декодируйте изображение QOI из memory.

  **Форма вызова [`qoi_decode`](../../docs/core_catalog/bindings/image.lm2#L73193):**

  ```lm2
  image\qoi\qoi_decode(input_data input_size input_desc input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function либо возвращает NULL в случае сбоя (неверные parameter или сбой malloc), либо pointer на декодированные пиксели. В случае успеха структура qoi_desc заполняется описанием из заголовка файла.

  После использования возвращаемые данные пикселей должны иметь вид free()d.

  </details>

  **Реализация в заголовке:** [qoi.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-488) · [Адаптер LMX: image.lm2:73181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73181)

  Источник: [qoi.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-281) · [Адаптер LMX: image.lm2:73181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73181) · [qoi.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-289) · [Адаптер LMX: image.lm2:73181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73181)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_qoi.ru.md#method-capi_3d56ff4bdb00c6eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QOI (image format) (англ.)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: qoi.h:289 (qoi: qoi_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-289) · [Адаптер LMX: image.lm2:73181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73181)

- [`image\spng_decode_chunks`](../../docs/core_catalog/bindings/image.lm2#L67796)

  **Форма вызова [`spng_decode_chunks`](../../docs/core_catalog/bindings/image.lm2#L67796):**

  ```lm2
  image\libspng\spng_decode_chunks(input_ctx)
  ```

  **Реализация C:** [spng.c:3608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3608)

  Источник: [spng.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:67791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67791)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_8713fcb90bc83a7c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:471 (libspng: spng_decode_chunks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:67791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67791)

- [`image\spng_decode_image`](../../docs/core_catalog/bindings/image.lm2#L67285)

  Декодировать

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

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_decode_image`](../../docs/core_catalog/bindings/image.lm2#L67285):**

  ```lm2
  image\libspng\spng_decode_image(input_ctx input_out input_len input_fmt input_flags)
  ```

  **Реализация C:** [spng.c:3618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-3618)

  Источник: [spng.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-465) · [Адаптер LMX: image.lm2:67271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67271) · [spng.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:67271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67271)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ff43f251bf1564b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:466 (libspng: spng_decode_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:67271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67271)

- [`image\spng_decoded_image_size`](../../docs/core_catalog/bindings/image.lm2#L67232)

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

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_decoded_image_size`](../../docs/core_catalog/bindings/image.lm2#L67232):**

  ```lm2
  image\libspng\spng_decoded_image_size(input_ctx input_fmt input_len)
  ```

  **Реализация C:** [spng.c:5360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5360)

  Источник: [spng.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-463) · [Адаптер LMX: image.lm2:67223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67223) · [example.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_990f3d70ee3bd816).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:463 (libspng: spng_decoded_image_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-463) · [Адаптер LMX: image.lm2:67223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67223)

- [`image\stbi_load`](../../docs/core_catalog/bindings/image.lm2#L77028)

  **Форма вызова [`stbi_load`](../../docs/core_catalog/bindings/image.lm2#L77028):**

  ```lm2
  image\stb\stbi_load(input_filename input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Реализация в заголовке:** [stb_image.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1424) · [Адаптер LMX: image.lm2:77015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77015)

  Источник: [stb_image.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-469) · [Адаптер LMX: image.lm2:77015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77015)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ef4d228ee73a8300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:469 (stb: stbi_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-469) · [Адаптер LMX: image.lm2:77015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77015)

- [`image\stbi_load_16`](../../docs/core_catalog/bindings/image.lm2#L77045)

  **Форма вызова [`stbi_load_16`](../../docs/core_catalog/bindings/image.lm2#L77045):**

  ```lm2
  image\stb\stbi_load_16(input_filename input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Реализация в заголовке:** [stb_image.h:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1454) · [Адаптер LMX: image.lm2:77032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77032)

  Источник: [stb_image.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:77032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77032)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f3d1c88d30a1d8ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:491 (stb: stbi_load_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-491) · [Адаптер LMX: image.lm2:77032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77032)

- [`image\stbi_load_16_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78031)

  /////////////////////////////////

  **Форма вызова [`stbi_load_16_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78031):**

  ```lm2
  image\stb\stbi_load_16_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  16-bit на канал интерфейс

  </details>

  **Реализация в заголовке:** [stb_image.h:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1467) · [Адаптер LMX: image.lm2:78015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78015)

  Источник: [stb_image.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-482) · [Адаптер LMX: image.lm2:78015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78015) · [stb_image.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:78015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78015)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1a22a48a124f22b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:487 (stb: stbi_load_16_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:78015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78015)

- [`image\stbi_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78011)

  /////////////////////////////////

  **Форма вызова [`stbi_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78011):**

  ```lm2
  image\stb\stbi_load_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  8-bit на канал интерфейс

  </details>

  **Реализация в заголовке:** [stb_image.h:1484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1484) · [Адаптер LMX: image.lm2:77995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77995)

  Источник: [stb_image.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:77995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77995) · [stb_image.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-465) · [Адаптер LMX: image.lm2:77995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_063ce5573bf961ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:465 (stb: stbi_load_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-465) · [Адаптер LMX: image.lm2:77995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77995)

- [`image\stbi_loadf`](../../docs/core_catalog/bindings/image.lm2#L77011)

  **Форма вызова [`stbi_loadf`](../../docs/core_catalog/bindings/image.lm2#L77011):**

  ```lm2
  image\stb\stbi_loadf(input_filename input_x input_y input_channels_in_file input_desired_channels)
  ```

  **Реализация в заголовке:** [stb_image.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1551) · [Адаптер LMX: image.lm2:76998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76998)

  Источник: [stb_image.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-504) · [Адаптер LMX: image.lm2:76998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76998)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e47d197b591ac2dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:504 (stb: stbi_loadf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-504) · [Адаптер LMX: image.lm2:76998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76998)

- [`image\stbi_loadf_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77991)

  /////////////////////////////////

  **Форма вызова [`stbi_loadf_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77991):**

  ```lm2
  image\stb\stbi_loadf_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  float-поканальный интерфейс

  </details>

  **Реализация в заголовке:** [stb_image.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1533) · [Адаптер LMX: image.lm2:77975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77975)

  Источник: [stb_image.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-495) · [Адаптер LMX: image.lm2:77975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77975) · [stb_image.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:77975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77975)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_2ecb151984dd9342).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:500 (stb: stbi_loadf_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-500) · [Адаптер LMX: image.lm2:77975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77975)

- [`image\stbi_set_flip_vertically_on_load`](../../docs/core_catalog/bindings/image.lm2#L76583)

  переверните изображение по вертикали, чтобы первый пиксель в выходном array был внизу слева

  **Форма вызова [`stbi_set_flip_vertically_on_load`](../../docs/core_catalog/bindings/image.lm2#L76583):**

  ```lm2
  image\stb\stbi_set_flip_vertically_on_load(input_flag_true_if_should_flip)
  ```

  **Реализация в заголовке:** [stb_image.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1179) · [Адаптер LMX: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76578)

  Источник: [stb_image.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-581) · [Адаптер LMX: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76578) · [stb_image.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-582) · [Адаптер LMX: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f6a8bf57c199493f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:582 (stb: stbi_set_flip_vertically_on_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-582) · [Адаптер LMX: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76578)

- [`image\stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L76588)

  **Форма вызова [`stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L76588):**

  ```lm2
  image\stb\stbi_set_flip_vertically_on_load_thread(input_flag_true_if_should_flip)
  ```

  **Реализация в заголовке:** [stb_image.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1189) · [Адаптер LMX: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76578)

  Источник: [stb_image.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-589) · [Адаптер LMX: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76578) · [stb_image.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-589) · [Адаптер LMX: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8aaf4d9f0d959019).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:589 (stb: stbi_set_flip_vertically_on_load_thread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-589) · [Адаптер LMX: image.lm2:76578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76578)

- [`image\stbi_set_unpremultiply_on_load`](../../docs/core_catalog/bindings/image.lm2#L76599)

  для format изображений, в которых явно указано, что у них предварительно умножена альфа, мы просто возвращаем цвета, хранящиеся в файле. установите этот flag, чтобы принудительно отменить предварительное умножение. результаты не определены, если переполнение без предварительного умножения.

  **Форма вызова [`stbi_set_unpremultiply_on_load`](../../docs/core_catalog/bindings/image.lm2#L76599):**

  ```lm2
  image\stb\stbi_set_unpremultiply_on_load(input_flag_true_if_should_unpremultiply)
  ```

  **Реализация в заголовке:** [stb_image.h:5077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5077) · [Адаптер LMX: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76592)

  Источник: [stb_image.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-572) · [Адаптер LMX: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76592) · [stb_image.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fe812cfdf83974c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:575 (stb: stbi_set_unpremultiply_on_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76592)

- [`image\stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L76608)

  как указано выше, но применяется только к изображениям, загруженным в thread, вызывающий function. Эта function доступна только в том случае, если ваш compiler поддерживает локальные переменные thread; вызов его не сможет связать, если ваш compiler этого не сделает

  **Форма вызова [`stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L76608):**

  ```lm2
  image\stb\stbi_set_unpremultiply_on_load_thread(input_flag_true_if_should_unpremultiply)
  ```

  **Реализация в заголовке:** [stb_image.h:5094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-5094) · [Адаптер LMX: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76592)

  Источник: [stb_image.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-584) · [Адаптер LMX: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76592) · [stb_image.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ef438d1748b09964).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:587 (stb: stbi_set_unpremultiply_on_load_thread)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:76592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76592)

- [`image\stbi_zlib_decode_buffer`](../../docs/core_catalog/bindings/image.lm2#L77578)

  **Форма вызова [`stbi_zlib_decode_buffer`](../../docs/core_catalog/bindings/image.lm2#L77578):**

  ```lm2
  image\stb\stbi_zlib_decode_buffer(input_obuffer input_olen input_ibuffer input_ilen)
  ```

  Источник: [stb_image.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-596) · [Адаптер LMX: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77567) · [stb_image.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-596) · [Адаптер LMX: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77567)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a9e633ae3dc3039a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:596 (stb: stbi_zlib_decode_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-596) · [Адаптер LMX: image.lm2:77567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77567)

- [`image\stbi_zlib_decode_malloc`](../../docs/core_catalog/bindings/image.lm2#L76948)

  **Форма вызова [`stbi_zlib_decode_malloc`](../../docs/core_catalog/bindings/image.lm2#L76948):**

  ```lm2
  image\stb\stbi_zlib_decode_malloc(input_buffer input_len input_outlen)
  ```

  Источник: [stb_image.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-595) · [Адаптер LMX: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76939) · [stb_image.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-595) · [Адаптер LMX: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76939)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6769853cc17a587f).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:595 (stb: stbi_zlib_decode_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-595) · [Адаптер LMX: image.lm2:76939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76939)

- [`image\stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/bindings/image.lm2#L76916)

  Клиент ZLIB — используется PNG, доступен для других целей.

  **Форма вызова [`stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/bindings/image.lm2#L76916):**

  ```lm2
  image\stb\stbi_zlib_decode_malloc_guesssize(input_buffer input_len input_initial_size input_outlen)
  ```

  <a id="worked-capi_ea955e0063a4c42e"></a>
  **Пример на LMX · `stbi_zlib_decode_malloc_guesssize`**

  Сохраним адрес, возвращённый `stbi_zlib_decode_malloc_guesssize`, и проверим его перед обращением к данным.

  ```lm2
  @char: address := image\stb\stbi_zlib_decode_malloc_guesssize(buffer len initial_size outlen)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [stb_image.h:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-4600) · [Адаптер LMX: image.lm2:76904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76904)

  Источник: [stb_image.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-591) · [Адаптер LMX: image.lm2:76904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76904) · [stb_image.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:76904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76904)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ea955e0063a4c42e).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:593 (stb: stbi_zlib_decode_malloc_guesssize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:76904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76904)

<a id="example-capi_b4fa37c89c11a23d"></a>
#### Пример на LMX · `WebPGetDecoderVersion`

Версия декодера WebP представлена тремя байтами. Например, 1.6.0 записана как `0x010600`.

```lm2
WebpMajorVersion:
    return: int
    run:
        int: version := image\libwebp\WebPGetDecoderVersion()
        return: version >> 16
```

Сдвиг на два байта оставляет 1. Этого достаточно, чтобы определить основную ветку декодера.

[`WebPGetDecoderVersion`](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b4fa37c89c11a23d) · [Исходные данные](../../docs/core_catalog/bindings/media_libwebp.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/media_libwebp.help.lm2#L54)

**Практические примеры**

- [Сохранить RGBA без потерь в WebP](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#scenario-more_systems_webp_lossless)

<a id="example-capi_aaeba1d4aaa853bc"></a>
#### Пример на LMX · `cp_inflate`

Блок DEFLATE содержит байты `01 03 00 FC FF 61 62 63` в шестнадцатеричной записи. Выделим три байта под распакованные данные.

```lm2
UnpackLetters:
    @: block
    @: letters
    return: int
    run:
        int: packedBytes := 8
        int: capacity := 3
        return: image\cute_png\cp_inflate(block packedBytes letters capacity)
```

При результате 1 буфер `letters` содержит `abc`. Первые пять байтов исходного блока описывали способ хранения и длину.

[`cp_inflate`](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_aaeba1d4aaa853bc) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2#L66) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2#L88)

**Практические примеры**

- [Умножить цвет PNG на прозрачность](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#scenario-more_systems_cute_png_alpha)

<a id="example-capi_3d56ff4bdb00c6eb"></a>
#### Пример на LMX · `qoi_decode`

Передадим декодеру QOI 22 нулевых байта, место под описание изображения и запросим вывод с четырьмя каналами.

```lm2
DecodeInvalidHeader:
    const: @: data
    @image\qoi\qoi_desc: descriptor
    return: @
    run:
        int: size := 22
        int: channels := 4
        return: image\qoi\qoi_decode(data size descriptor channels)
```

Без сигнатуры QOI декодер возвращает пустой указатель. После такого отказа размеры из `descriptor` использовать нельзя.

[`qoi_decode`](../../docs/core_catalog/bindings/help/graphics_qoi.ru.md#method-capi_3d56ff4bdb00c6eb) · [Исходные данные](../../docs/core_catalog/bindings/graphics_qoi.help.lm2#L60) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_qoi.help.lm2#L76)

**Практические примеры**

- [Сохранить прозрачные пиксели в QOI](../../docs/core_catalog/bindings/help/graphics_qoi.ru.md#scenario-more_systems_qoi_pixels)

<a id="example-capi_990f3d70ee3bd816"></a>
#### Пример на LMX · `spng_decoded_image_size`

Загрузим в декодер PNG размером 1 × 1. Для вывода выберем формат RGBA8 (код 1), в котором на цвет и прозрачность отведено четыре байта. Подготовим поле для размера.

```lm2
PixelStorage:
    @image\libspng\spng_ctx: decoder
    @size_t: byteCount
    return: int
    run:
        int: format := 1
        return: image\libspng\spng_decoded_image_size(decoder format byteCount)
```

При успехе функция вернёт 0, а в `byteCount` запишет 4. Размер выходного буфера читают только после проверки кода.

[`spng_decoded_image_size`](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_990f3d70ee3bd816) · [Исходные данные](../../docs/core_catalog/bindings/graphics_libspng.help.lm2#L61) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_libspng.help.lm2#L82)

**Практические примеры**

- [Рассчитать буфер и декодировать PNG через libspng](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#scenario-more_systems_spng_decode)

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

- [`image\WebPFreeDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L70604)

  Освободите всю memory, связанную с buffer. Всегда должен вызываться последним.

  **Форма вызова [`WebPFreeDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L70604):**

  ```lm2
  image\libwebp\WebPFreeDecBuffer(input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Освободите всю memory, связанную с buffer. Всегда должен вызываться последним.

  Примечание: не освобождает саму structure 'buffer'.

  </details>

  **Реализация C:** [buffer_dec.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdec%2Fbuffer_dec.c&lang=ru#line-242)

  Источник: [decode.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-228) · [Адаптер LMX: image.lm2:70598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70598) · [decode.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdecode.h&lang=ru#line-230) · [Адаптер LMX: image.lm2:70598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70598)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_d20537252f8d2b7d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\bmp_analyse`](../../docs/core_catalog/bindings/image.lm2#L66657)

  Проанализируйте BMP перед декодированием.

  **Результат:** BMP_OK в случае успеха или error code в случае сбоя.

  **Форма вызова [`bmp_analyse`](../../docs/core_catalog/bindings/image.lm2#L66657):**

  ```lm2
  image\libnsbmp\bmp_analyse(input_bmp input_size input_data)
  ```

  <a id="worked-capi_8759baff11e227d5"></a>
  **Пример на LMX · `bmp_analyse`**

  Соберём входные данные для `bmp_analyse` в одном описании метода.

  ```lm2
  ReadBmpAnalyse:
      @image\libnsbmp\bmp_image: bmp
      size_t: size
      @uint8_t: data
      return: image\libnsbmp\bmp_result
      run:
          return: image\libnsbmp\bmp_analyse(bmp size data)
  ```

  При вызове `run` получим значение типа `bmp_result`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это позволит отсканировать предоставленные данные и выполнить проверку, чтобы убедиться, что данные являются допустимыми BMP, и подготовит structure растрового изображения, готовую к декодированию.

  Эту function необходимо вызвать и вернуть BMP_OK перед bmp_decode(), поскольку она подготавливает внутреннее состояние bmp для процесса декодирования.

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1239)

  Источник: [libnsbmp.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1238) · [libnsbmp.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:66646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66646)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_8759baff11e227d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:175 (libnsbmp: bmp_analyse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-175) · [Адаптер LMX: image.lm2:66646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66646)

- [`image\gd_open_gif`](../../docs/core_catalog/bindings/image.lm2#L2561)

  **Форма вызова [`gd_open_gif`](../../docs/core_catalog/bindings/image.lm2#L2561):**

  ```lm2
  image\gifdec\gd_open_gif(input_fname)
  ```

  **Реализация C:** [gifdec.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-41)

  Источник: [gifdec.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2556) · [gifdec.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2556)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_3f53eb9c0fa1f275).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: gifdec.h:45 (gifdec: gd_open_gif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-45) · [Адаптер LMX: image.lm2:2556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2556)

  <a id="scenario-more_systems_gif_single_frame"></a>
  **Прочитать кадр GIF и вернуться к началу**

  Запишем минимальный GIF с красным пикселем во временный файл. gifdec читает кадры последовательно; палитра преобразуется в RGB.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsGifSingleFrame:
      return: int
      run:
          @Standard\File: file := Standard\fopen("pixel.gif" "wb")
          Standard\assert(file != 0 && Standard\fwrite(@SystemsFixtures\gif[0] 1 length(SystemsFixtures\gif) file) = length(SystemsFixtures\gif))
          Standard\assert(Standard\fclose(file) = 0)
          @image\gifdec\gd_GIF: gif := image\gifdec\gd_open_gif("pixel.gif")
          Standard\assert(gif != 0 && gif\width = 1 && gif\height = 1)
          [3]uchar: rgb
          Standard\assert(image\gifdec\gd_get_frame(gif) = 1)
          image\gifdec\gd_render_frame(gif @rgb[0])
          Standard\assert(rgb[0] = 255 && rgb[1] = 0 && rgb[2] = 0)
          Standard\assert(image\gifdec\gd_get_frame(gif) = 0)
          image\gifdec\gd_rewind(gif)
          Standard\assert(image\gifdec\gd_get_frame(gif) = 1)
          image\gifdec\gd_close_gif(gif)
          Standard\assert(Standard\remove("pixel.gif") = 0)
          Standard\puts("GIF: red frame, end, rewind")
          return: 0
  ```

  Первый кадр даёт (255, 0, 0), затем наступает конец. После перемотки тот же кадр снова доступен.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gif_single_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gif_single_frame.lm3&lang=ru&ref=main#line-1)

- [`image\ico_analyse`](../../docs/core_catalog/bindings/image.lm2#L66702)

  Проанализируйте ICO перед декодированием.

  **Результат:** BMP_OK об успехе

  **Форма вызова [`ico_analyse`](../../docs/core_catalog/bindings/image.lm2#L66702):**

  ```lm2
  image\libnsbmp\ico_analyse(input_ico input_size input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function просканирует предоставленные данные и выполнит проверку, чтобы убедиться, что данные являются действительными ICO.

  Эту function необходимо вызывать до ico_find().

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1261)

  Источник: [libnsbmp.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1260) · [libnsbmp.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:66691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66691)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_2baf7620b7ee73b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:190 (libnsbmp: ico_analyse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-190) · [Адаптер LMX: image.lm2:66691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66691)

- [`image\qoi_read`](../../docs/core_catalog/bindings/image.lm2#L73176)

  Считайте и декодируйте образ QOI из файловой системы. Если каналы — 0, используется количество каналов из заголовка файла. Если каналы 3 или 4, выходной format будет принудительно соответствовать этому количеству каналов.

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

  Укажите входной файл PNG или QOI и имя результата с расширением .png или .qoi. Лицензия примера — MIT.

  **Форма вызова [`qoi_read`](../../docs/core_catalog/bindings/image.lm2#L73176):**

  ```lm2
  image\qoi\qoi_read(input_filename input_desc input_channels)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function либо возвращает NULL в случае сбоя (неверные данные, сбой malloc или fopen), либо pointer на декодированные пиксели. В случае успеха структура qoi_desc будет заполнена описанием из заголовка файла.

  После использования возвращаемые данные пикселей должны иметь вид free()d.

  </details>

  **Реализация в заголовке:** [qoi.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:73165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73165)

  Источник: [qoi.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-255) · [Адаптер LMX: image.lm2:73165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73165) · [qoi.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-265) · [Адаптер LMX: image.lm2:73165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73165)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_qoi.ru.md#method-capi_0f9e4e5c78e5c435).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QOI (image format) (англ.)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: qoi.h:265 (qoi: qoi_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-265) · [Адаптер LMX: image.lm2:73165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73165)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
