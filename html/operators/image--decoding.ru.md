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

  Удаляет object WebPAnimDecoder. parameter: dec - instance декодера (вход/выход), который необходимо удалить.

  **Форма вызова [`WebPAnimDecoderDelete`](../../docs/core_catalog/bindings/image.lm2#L62928):**

  ```lm2
  image\libwebp\WebPAnimDecoderDelete(input_dec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demux.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L360) · [demux.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_66075bf45dd6b172).

- [`image\WebPAnimDecoderGetInfo`](../../docs/core_catalog/bindings/image.lm2#L61205)

  Получите глобальную информацию об анимации. parameter: dec - instance декодера (in), из которого нужно получить информацию. info — глобальная информация (out), полученная из анимации.

  **Результат:** Правда об успехе.

  **Форма вызова [`WebPAnimDecoderGetInfo`](../../docs/core_catalog/bindings/image.lm2#L61205):**

  ```lm2
  image\libwebp\WebPAnimDecoderGetInfo(input_dec input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demux.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L307) · [demux.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_02dde58c9e069586).

- [`image\WebPAnimDecoderNew`](../../docs/core_catalog/bindings/image.lm2#L61270)

  Создает и инициализирует object WebPAnimDecoder. parameter: битовый поток webp_data - (in) WebP. Это должно оставаться неизменным в течение всего срока существования выходного object WebPAnimDecoder. dec_options - (in) parameter декодирования. Можно передать NULL, чтобы выбрать разумные значения по умолчанию (в частности, будет выбран цветовой режим MODE_RGBA).

  **Результат:** pointer на вновь созданный object WebPAnimDecoder или NULL в случае ошибки синтаксического анализа, недопустимой опции или ошибки memory.

  **Форма вызова [`WebPAnimDecoderNew`](../../docs/core_catalog/bindings/image.lm2#L61270):**

  ```lm2
  image\libwebp\WebPAnimDecoderNew(input_webp_data input_dec_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demux.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L281) · [demux.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_95db820e57ddacec).

- [`image\WebPAnimDecoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L61253)

  Внутренняя точка входа с проверкой версии.

  **Форма вызова [`WebPAnimDecoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L61253):**

  ```lm2
  image\libwebp\WebPAnimDecoderNewInternal(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demux.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L277) · [demux.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L278)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_e22a86c2433a1f0e).

- [`image\WebPAnimDecoderReset`](../../docs/core_catalog/bindings/image.lm2#L62936)

  Сбрасывает object WebPAnimDecoder, чтобы следующий вызов WebPAnimDecoderGetNext() перезапустил декодирование с 1-го frame. Это будет полезно, когда все frame необходимо декодировать несколько раз (например, info.loop_count раз) без разрушения и воссоздания object 'dec'. parameter: dec - instance декодера (вход/выход), который необходимо сбросить.

  **Форма вызова [`WebPAnimDecoderReset`](../../docs/core_catalog/bindings/image.lm2#L62936):**

  ```lm2
  image\libwebp\WebPAnimDecoderReset(input_dec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demux.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L341) · [demux.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_98afffb434fd0f73).

- [`image\WebPGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L61907)

  Извлеките function из битового потока. structure *features заполняется информацией, полученной из битового потока. Возвращает VP8_STATUS_OK при успешном извлечении объектов. Возвращает VP8_STATUS_NOT_ENOUGH_DATA, когда для извлечения объектов из заголовков требуется больше данных. В остальных случаях возвращает ошибку. Примечание. Следующие последовательности фрагментов (до необработанных данных VP8/VP8L ) считаются допустимыми для этой function: RIFF + VP8(L) RIFF + VP8X + (необязательные фрагменты) + VP8(L) ALPH + VP8 <-- Недопустимый format WebP: разрешен только для внутренних целей. VP8(L) <-- Недопустимый format WebP: разрешен только для внутренних целей.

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L61907):**

  ```lm2
  image\libwebp\WebPGetFeatures(input_data input_data_size input_features)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L429) · [decode.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c741ecf142d92c30).

- [`image\WebPGetFeaturesInternal`](../../docs/core_catalog/bindings/image.lm2#L61889)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPGetFeaturesInternal`](../../docs/core_catalog/bindings/image.lm2#L61889):**

  ```lm2
  image\libwebp\WebPGetFeaturesInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L425) · [decode.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L426)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_16104e47d61a86fa).

- [`image\WebPGetInfo`](../../docs/core_catalog/bindings/image.lm2#L62081)

  Получите основную информацию заголовка: ширину, высоту. Эта function также проверяет заголовок, возвращая true в случае успеха и false в противном случае. '*width' и '*height' действительны только при успешном возврате. pointer 'width' и 'height' могут передаваться NULL, если они считаются нерелевантными. Примечание. Следующие последовательности фрагментов (до необработанных данных VP8/VP8L ) считаются допустимыми для этой function: RIFF + VP8(L) RIFF + VP8X + (необязательные фрагменты) + VP8(L) ALPH + VP8 <-- Недопустимый format WebP: разрешен только для внутренних целей. VP8(L) <- Недопустимый format WebP: разрешен только для внутренних целей.

  **Форма вызова [`WebPGetInfo`](../../docs/core_catalog/bindings/image.lm2#L62081):**

  ```lm2
  image\libwebp\WebPGetInfo(input_data input_data_size input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [webp_dec.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/webp_dec.c#L715) · [decode.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7c1bbc2db18b2bae).

- [`image\WebPIDecGetRGB`](../../docs/core_catalog/bindings/image.lm2#L61425)

  Возвращает декодированное на данный момент изображение RGB/A. Возвращает NULL, если выходные параметры еще не инициализированы. type вывода RGB/A соответствует цветовому пространству, указанному во время вызова WebPINewDecoder() или WebPINewRGB(). *last_y — index последней декодированной строки в порядке растрового сканирования. Некоторые pointer (*last_y, *width и т. д.) могут иметь вид NULL, если соответствующая информация не требуется. Значения в этих pointer действительны только при успешном возврате (не NULL).

  **Форма вызова [`WebPIDecGetRGB`](../../docs/core_catalog/bindings/image.lm2#L61425):**

  ```lm2
  image\libwebp\WebPIDecGetRGB(input_idec input_last_y input_width input_height input_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L344) · [decode.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c2c085d0415ee669).

- [`image\WebPIDecGetYUV`](../../docs/core_catalog/bindings/image.lm2#L61502)

  Устаревшая версия WebPIDecGetYUVA() без альфа-версии: она будет игнорировать информацию об альфа-версии (если она присутствует). Сохранено для обратной совместимости.

  **Форма вызова [`WebPIDecGetYUV`](../../docs/core_catalog/bindings/image.lm2#L61502):**

  ```lm2
  image\libwebp\WebPIDecGetYUV(input_idec input_last_y input_u input_v input_width input_height input_stride input_uv_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L363) · [decode.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b2d698f8b40eca13).

- [`image\WebPIDecGetYUVA`](../../docs/core_catalog/bindings/image.lm2#L61476)

  То же, что и выше, для получения изображения YUVA. Возвращает pointer на плоскость яркости или NULL в случае ошибки. Если информация об альфе отсутствует, будет возвращен pointer альфа «*a» NULL.

  **Форма вызова [`WebPIDecGetYUVA`](../../docs/core_catalog/bindings/image.lm2#L61476):**

  ```lm2
  image\libwebp\WebPIDecGetYUVA(input_idec input_last_y input_u input_v input_a input_width input_height input_stride input_uv_stride input_a_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L355) · [decode.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_40d124326ab6c82f).

- [`image\stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/bindings/image.lm2#L68425)

  **Форма вызова [`stbi_zlib_decode_malloc_guesssize_headerflag`](../../docs/core_catalog/bindings/image.lm2#L68425):**

  ```lm2
  image\stb\stbi_zlib_decode_malloc_guesssize_headerflag(input_buffer input_len input_initial_size input_outlen input_parse_header)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:594](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c66a0c5218e9642b).

- [`image\stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/bindings/image.lm2#L70153)

  **Форма вызова [`stbi_zlib_decode_noheader_buffer`](../../docs/core_catalog/bindings/image.lm2#L70153):**

  ```lm2
  image\stb\stbi_zlib_decode_noheader_buffer(input_obuffer input_olen input_ibuffer input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:599](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L599)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8762bef6a229dccd).

- [`image\stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/bindings/image.lm2#L68446)

  **Форма вызова [`stbi_zlib_decode_noheader_malloc`](../../docs/core_catalog/bindings/image.lm2#L68446):**

  ```lm2
  image\stb\stbi_zlib_decode_noheader_malloc(input_buffer input_len input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:598](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L598)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c9689ef6f7256d9e).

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

  Получите следующий frame из 'dec' на основе parameter, предоставленных WebPAnimDecoderNew(). Это будет полностью реконструированный холст размера canvas_width * 4 * canvas_height, а не только подпрямоугольник frame. Возвращенный buffer 'buf' действителен только до следующего вызова WebPAnimDecoderGetNext(), WebPAnimDecoderReset() или WebPAnimDecoderDelete(). parameter: dec - instance декодера (вход/выход), из которого должен быть получен следующий frame. buf — декодированный frame (out). timestamp — (out) timestamp frame в миллисекундах.

  **Результат:** Ложь, если какой-либо из argument равен NULL, или если произошла ошибка синтаксического анализа или декодирования, или если frame больше нет. В противном случае возвращает true.

  **Форма вызова [`WebPAnimDecoderGetNext`](../../docs/core_catalog/bindings/image.lm2#L62286):**

  ```lm2
  image\libwebp\WebPAnimDecoderGetNext(input_dec input_buf input_timestamp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demux.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L316) · [demux.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_13a135dceeaaa027).

- [`image\WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/bindings/image.lm2#L61055)

  Проверьте, осталось ли еще frame для декодирования. parameter: dec - instance декодера (in), который необходимо проверить.

  **Результат:** Верно, если 'dec' не является NULL и некоторые frame еще не декодированы.
  В противном случае возвращает ложь.

  **Форма вызова [`WebPAnimDecoderHasMoreFrames`](../../docs/core_catalog/bindings/image.lm2#L61055):**

  ```lm2
  image\libwebp\WebPAnimDecoderHasMoreFrames(input_dec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demux.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L332) · [demux.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_dfcac8f66bb386c1).

- [`image\WebPIAppend`](../../docs/core_catalog/bindings/image.lm2#L62465)

  Копирует и декодирует следующие доступные данные. Возвращает VP8_STATUS_OK, когда изображение успешно декодировано. Возвращает VP8_STATUS_SUSPENDED, если ожидается больше данных. В остальных случаях возвращает ошибку.

  **Форма вызова [`WebPIAppend`](../../docs/core_catalog/bindings/image.lm2#L62465):**

  ```lm2
  image\libwebp\WebPIAppend(input_idec input_data input_data_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L330) · [decode.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_bf53114ed94e0da4).

- [`image\WebPIDecode`](../../docs/core_catalog/bindings/image.lm2#L61941)

  Создайте экземпляр нового object инкрементного декодера с запрошенной конфигурацией. Битовый поток можно передать с помощью parameter 'data' и 'data_size', и в этом случае функции будут проанализированы и сохранены в config->input. В противном случае 'data' может быть NULL, и анализ не произойдет. Обратите внимание, что 'config' также может быть NULL, и в этом случае используется конфигурация по умолчанию. Если 'config' не NULL, он должен пережить object WebPIDecoder, поскольку будут использоваться некоторые ссылки на его field. Внутренняя копия 'config' не создается. Возвращаемый object WebPIDecoder всегда необходимо удалять, вызывая WebPIDelete(). Возвращает NULL в случае ошибки (и config->status тогда будет отражать состояние ошибки, если оно доступно).

  **Форма вызова [`WebPIDecode`](../../docs/core_catalog/bindings/image.lm2#L61941):**

  ```lm2
  image\libwebp\WebPIDecode(input_data input_data_size input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L491) · [decode.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b7074d203398c28e).

- [`image\WebPIDecodedArea`](../../docs/core_catalog/bindings/image.lm2#L61446)

  Общий вызов для получения информации об отображаемой области. Если это не NULL, pointer влево/вправо/ширина/высота заполняются видимой прямоугольной областью. Возвращает NULL в случае, если object инкрементального декодера находится в недопустимом состоянии. В противном случае возвращает pointer на внутреннее представление. Эта structure доступна read-only, привязана к сроку службы WebPIDecoder и не должна изменяться.

  **Форма вызова [`WebPIDecodedArea`](../../docs/core_catalog/bindings/image.lm2#L61446):**

  ```lm2
  image\libwebp\WebPIDecodedArea(input_idec input_left input_top input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L372) · [decode.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3decc44ce71f3c18).

- [`image\WebPIDelete`](../../docs/core_catalog/bindings/image.lm2#L63110)

  Удаляет object WebPIDecoder и связанную с ним memory. Всегда должен вызываться, если WebPINewDecoder, WebPINewRGB или WebPINewYUV завершились успешно.

  **Форма вызова [`WebPIDelete`](../../docs/core_catalog/bindings/image.lm2#L63110):**

  ```lm2
  image\libwebp\WebPIDelete(input_idec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L326) · [decode.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L328)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_bce7062b00b5902f).

- [`image\WebPINewDecoder`](../../docs/core_catalog/bindings/image.lm2#L63077)

  Создает новый инкрементный декодер с предоставленным parameter buffer. Этому output_buffer можно передать NULL, и в этом случае используется output buffer по умолчанию (с MODE_RGB). В противном случае сохраняется внутренняя ссылка на 'output_buffer', а это означает, что срок жизни 'output_buffer' должен быть больше, чем у возвращаемого object WebPIDecoder. Предоставленное содержимое 'output_buffer' не должно изменяться между вызовами WebPIAppend() или WebPIUpdate(), если для parameter output_buffer.is_external_memory не установлено значение 0. В таком случае разрешено изменять pointer, размер и stride output_buffer.u.RGBA или output_buffer.u.YUVA при условии, что они остаются в допустимых пределах. Все остальные field WebPDecBuffer должны оставаться постоянными между вызовами. Возвращает NULL, если выделение не удалось.

  **Форма вызова [`WebPINewDecoder`](../../docs/core_catalog/bindings/image.lm2#L63077):**

  ```lm2
  image\libwebp\WebPINewDecoder(input_output_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [idec_dec.c:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/idec_dec.c#L658) · [decode.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_0c211d5c4434c924).

- [`image\WebPINewRGB`](../../docs/core_catalog/bindings/image.lm2#L61149)

  Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить выборки RGB/A, указанные 'csp', в предварительно выделенный buffer 'output_buffer'. Размер этого buffer составляет не менее 'output_buffer_size', а stride (расстояние в byte между двумя строками развертки) определяется 'output_stride'. Кроме того, output_buffer можно передать NULL, и в этом случае output buffer будет выделен автоматически при запуске декодирования. Цветовое пространство 'csp' учитывается при выделении этого buffer. Все остальные parameter игнорируются. Возвращает NULL, если выделение не удалось или некоторые parameter недействительны.

  **Форма вызова [`WebPINewRGB`](../../docs/core_catalog/bindings/image.lm2#L61149):**

  ```lm2
  image\libwebp\WebPINewRGB(input_csp input_output_buffer input_output_buffer_size input_output_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [idec_dec.c:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/idec_dec.c#L712) · [decode.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7ff7f15c485b24fd).

- [`image\WebPINewYUV`](../../docs/core_catalog/bindings/image.lm2#L62862)

  Устаревшая версия выше, без альфа-плоскости. Сохранено для обратной совместимости.

  **Форма вызова [`WebPINewYUV`](../../docs/core_catalog/bindings/image.lm2#L62862):**

  ```lm2
  image\libwebp\WebPINewYUV(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L319) · [decode.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_0059a7469d5b820e).

- [`image\WebPINewYUVA`](../../docs/core_catalog/bindings/image.lm2#L62835)

  Эта function выделяет и инициализирует object инкрементального декодера, который будет выводить необработанные образцы яркости/цветности в предварительно выделенные плоскости, если они предоставлены. Плоскость яркости определяется pointer 'luma', размером 'luma_size' и stride 'luma_stride'. Аналогично, плоскость цветности-u задается parameter 'u', 'u_size'  и 'u_stride', а плоскость цветности-v — 'v' и 'v_size'. То же самое и с альфа-плоскостью. pointer 'a' можно передать через NULL, если плоскость прозрачности не интересует. И наоборот, 'luma' может быть передан NULL, если предварительно выделенные плоскости не указаны. В этом случае output buffer будет автоматически выделен (с помощью MODE_YUVA) при запуске декодирования. Все parameter тогда игнорируются. Возвращает NULL, если выделение не удалось или parameter недействителен.

  **Форма вызова [`WebPINewYUVA`](../../docs/core_catalog/bindings/image.lm2#L62835):**

  ```lm2
  image\libwebp\WebPINewYUVA(input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride input_a input_a_size input_a_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L302) · [decode.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_2cee5b557c32f941).

- [`image\WebPIUpdate`](../../docs/core_catalog/bindings/image.lm2#L62475)

  Вариант вышеуказанной function, который будет использоваться, когда buffer данных с самого начала содержит частичные данные. В этом случае buffer данных не копируется во внутреннюю memory. Обратите внимание, что значение pointer 'data' может меняться между вызовами WebPIUpdate, например, когда размер buffer данных изменяется для соответствия большим данным.

  **Форма вызова [`WebPIUpdate`](../../docs/core_catalog/bindings/image.lm2#L62475):**

  ```lm2
  image\libwebp\WebPIUpdate(input_idec input_data input_data_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L336) · [decode.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_ef922be3d8759220).

- [`image\WebPInitDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L63054)

  Инициализируйте structure как пустую. Должен быть вызван перед любым другим использованием. Возвращает false в случае несоответствия версий

  **Форма вызова [`WebPInitDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L63054):**

  ```lm2
  image\libwebp\WebPInitDecBuffer(input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L222) · [decode.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_1b850d7d394cb499).

- [`image\WebPInitDecBufferInternal`](../../docs/core_catalog/bindings/image.lm2#L62436)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPInitDecBufferInternal`](../../docs/core_catalog/bindings/image.lm2#L62436):**

  ```lm2
  image\libwebp\WebPInitDecBufferInternal(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [buffer_dec.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/buffer_dec.c#L230) · [decode.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_75c532d2ee127464).

- [`image\WebPInitDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L63089)

  Инициализируйте конфигурацию как пустую. Эту function всегда следует вызывать первой, если не требуется вызывать WebPGetFeatures(). Возвращает false в случае несоответствующей версии.

  **Форма вызова [`WebPInitDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L63089):**

  ```lm2
  image\libwebp\WebPInitDecoderConfig(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L478) · [decode.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_f5a5d54ac7373102).

- [`image\WebPInitDecoderConfigInternal`](../../docs/core_catalog/bindings/image.lm2#L62449)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPInitDecoderConfigInternal`](../../docs/core_catalog/bindings/image.lm2#L62449):**

  ```lm2
  image\libwebp\WebPInitDecoderConfigInternal(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [webp_dec.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/dec/webp_dec.c#L736) · [decode.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_a70d581cb47c50cf).

- [`image\WebPIsAlphaMode`](../../docs/core_catalog/bindings/image.lm2#L61032)

  **Форма вызова [`WebPIsAlphaMode`](../../docs/core_catalog/bindings/image.lm2#L61032):**

  ```lm2
  image\libwebp\WebPIsAlphaMode(input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_f6024dfd2dc0da83).

- [`image\WebPIsPremultipliedMode`](../../docs/core_catalog/bindings/image.lm2#L61038)

  Несколько полезных макросов:

  **Форма вызова [`WebPIsPremultipliedMode`](../../docs/core_catalog/bindings/image.lm2#L61038):**

  ```lm2
  image\libwebp\WebPIsPremultipliedMode(input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L165) · [decode.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_488d43f9ec949f60).

- [`image\WebPIsRGBMode`](../../docs/core_catalog/bindings/image.lm2#L61043)

  **Форма вызова [`WebPIsRGBMode`](../../docs/core_catalog/bindings/image.lm2#L61043):**

  ```lm2
  image\libwebp\WebPIsRGBMode(input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_2dee8587081f65cc).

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_decode_row`](../../docs/core_catalog/bindings/image.lm2#L60720):**

  ```lm2
  image\libspng\spng_decode_row(input_ctx input_out input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [spng.h:470](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L470) · [example.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_9b1d4c0ba9c35ee1).

- [`image\spng_decode_scanline`](../../docs/core_catalog/bindings/image.lm2#L60728)

  Прогрессивное декодирование

  **Форма вызова [`spng_decode_scanline`](../../docs/core_catalog/bindings/image.lm2#L60728):**

  ```lm2
  image\libspng\spng_decode_scanline(input_ctx input_out input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [spng.h:468](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L468) · [spng.h:469](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ec227e9e25325ecb).

- [`image\stbi_load_gif_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68823)

  для stbi_load_from_file pointer файла остается сразу после изображения

  **Форма вызова [`stbi_load_gif_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68823):**

  ```lm2
  image\stb\stbi_load_gif_from_memory(input_buffer input_len input_delays input_x input_y input_z input_comp input_req_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:471](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L471) · [stb_image.h:475](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_b5b10c442ca2b571).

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

  Загрузите изображение BMP из файла.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadBMP`](../../docs/core_catalog/bindings/image.lm2#L66174):**

  ```lm2
  image\sdl\LoadBMP(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_surface.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L574) · [SDL_surface.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L592)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_3a7bce868151416f).

- [`image\LoadBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L66651)

  Загрузите изображение BMP из доступного для поиска stream данных SDL.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L66651):**

  ```lm2
  image\sdl\LoadBMP_IO(input_src input_closeio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_surface.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L552) · [SDL_surface.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_39fc47f9b0415e49).

- [`image\LoadPNG`](../../docs/core_catalog/bindings/image.lm2#L66181)

  Загрузите изображение PNG из файла.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadPNG`](../../docs/core_catalog/bindings/image.lm2#L66181):**

  ```lm2
  image\sdl\LoadPNG(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_surface.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L670) · [SDL_surface.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L692)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f1608d6c1b448c77).

- [`image\LoadPNG_IO`](../../docs/core_catalog/bindings/image.lm2#L66659)

  Загрузите изображение PNG из доступного для поиска stream данных SDL.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadPNG_IO`](../../docs/core_catalog/bindings/image.lm2#L66659):**

  ```lm2
  image\sdl\LoadPNG_IO(input_src input_closeio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_surface.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L644) · [SDL_surface.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L668)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_439de9e0bb774c60).

- [`image\LoadSurface`](../../docs/core_catalog/bindings/image.lm2#L66188)

  Загрузите изображение BMP или PNG из файла.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadSurface`](../../docs/core_catalog/bindings/image.lm2#L66188):**

  ```lm2
  image\sdl\LoadSurface(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_surface.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L533) · [SDL_surface.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7a69859430d1651d).

- [`image\LoadSurface_IO`](../../docs/core_catalog/bindings/image.lm2#L66667)

  Загрузите изображение BMP или PNG из доступного для поиска stream данных SDL.

  **Результат:** pointer на новую structure SDL_Surface или NULL в случае сбоя; позвоните SDL_GetError() для получения дополнительной информации.

  **Форма вызова [`SDL_LoadSurface_IO`](../../docs/core_catalog/bindings/image.lm2#L66667):**

  ```lm2
  image\sdl\LoadSurface_IO(input_src input_closeio)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_surface.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L512) · [SDL_surface.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L531)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_255061f3065f7ac7).

- [`image\jd_prepare`](../../docs/core_catalog/bindings/image.lm2#L73394)

  function TJpgDec API

  **Форма вызова [`jd_prepare`](../../docs/core_catalog/bindings/image.lm2#L73394):**

  ```lm2
  image\tjpgdec\jd_prepare(input_jd input_infunc input_pool input_sz_pool input_dev)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tjpgd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L93) · [tjpgd.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_tjpgdec.ru.md#method-capi_2d369764c2d816c7).

- [`image\lodepng_decode24_file`](../../docs/core_catalog/bindings/image.lm2#L64136)

  То же, что lodepng_decode_file, но всегда декодирует в 24-битное необработанное изображение RGB.

  **Форма вызова [`lodepng_decode24_file`](../../docs/core_catalog/bindings/image.lm2#L64136):**

  ```lm2
  image\lodepng\lodepng_decode24_file(input_out input_w input_h input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lodepng.h:181](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L181) · [lodepng.h:185](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_4ef60fb082640e25).

- [`image\lodepng_decode32_file`](../../docs/core_catalog/bindings/image.lm2#L64145)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

  **Форма вызова [`lodepng_decode32_file`](../../docs/core_catalog/bindings/image.lm2#L64145):**

  ```lm2
  image\lodepng\lodepng_decode32_file(input_out input_w input_h input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lodepng.h:174](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L174) · [lodepng.h:178](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a957778a973168d6).

- [`image\lodepng_decode_file`](../../docs/core_catalog/bindings/image.lm2#L64119)

  Загрузите PNG с диска из файла с заданным именем. То же, что и другие function декодирования, но вместо этого принимает на вход имя файла.

  **Форма вызова [`lodepng_decode_file`](../../docs/core_catalog/bindings/image.lm2#L64119):**

  ```lm2
  image\lodepng\lodepng_decode_file(input_out input_w input_h input_filename input_colortype input_bitdepth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lodepng.h:164](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L164) · [lodepng.h:170](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_0727a498dc88b698).

- [`image\lodepng_load_file`](../../docs/core_catalog/bindings/image.lm2#L63922)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

  **Форма вызова [`lodepng_load_file`](../../docs/core_catalog/bindings/image.lm2#L63922):**

  ```lm2
  image\lodepng\lodepng_load_file(input_out input_outsize input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lodepng.h:1168](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1168) · [lodepng.h:1179](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1179)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_849b11263f6983ce).

- [`image\stbi_load_16_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L68670)

  **Форма вызова [`stbi_load_16_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L68670):**

  ```lm2
  image\stb\stbi_load_16_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:488](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_52b404e7dfec095c).

- [`image\stbi_load_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L68651)

  **Форма вызова [`stbi_load_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L68651):**

  ```lm2
  image\stb\stbi_load_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:466](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_63f4398042afd023).

- [`image\stbi_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L68927)

  **Форма вызова [`stbi_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L68927):**

  ```lm2
  image\stb\stbi_load_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:470](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L470)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_89715e7a5d12f9cc).

- [`image\stbi_load_from_file_16`](../../docs/core_catalog/bindings/image.lm2#L68944)

  **Форма вызова [`stbi_load_from_file_16`](../../docs/core_catalog/bindings/image.lm2#L68944):**

  ```lm2
  image\stb\stbi_load_from_file_16(input_f input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:492](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_93e91ba8166864dd).

- [`image\stbi_loadf_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L68689)

  **Форма вызова [`stbi_loadf_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L68689):**

  ```lm2
  image\stb\stbi_loadf_from_callbacks(input_clbk input_user input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:501](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_16e530e2fafb691d).

- [`image\stbi_loadf_from_file`](../../docs/core_catalog/bindings/image.lm2#L68961)

  **Форма вызова [`stbi_loadf_from_file`](../../docs/core_catalog/bindings/image.lm2#L68961):**

  ```lm2
  image\stb\stbi_loadf_from_file(input_f input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:505](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L505)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8e39fc20fea207ce).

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
            return: image\jd_prepare(jd infunc pool sz_pool dev)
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

  Извлекает один пиксель с поверхности.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReadSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L67221):**

  ```lm2
  image\sdl\ReadSurfacePixel(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_surface.h:1657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1657) · [SDL_surface.h:1685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1685)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_1f49c37b8c186e64).

- [`image\ReadSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L67249)

  Извлекает один пиксель с поверхности.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_ReadSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L67249):**

  ```lm2
  image\sdl\ReadSurfacePixelFloat(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SDL_surface.h:1687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1687) · [SDL_surface.h:1712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_surface.h#L1712)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_c90578d59c7e9bab).

- [`image\WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/bindings/image.lm2#L61067)

  Возьмите внутренний object демультиплексора. Получение object демультиплексора может быть полезно, если вы хотите использовать операции, доступные только через демультиплексор; например чтобы получить метаданные XMP/EXIF/ICC . Возвращенный object демультиплексора принадлежит 'dec' и действителен только до следующего вызова WebPAnimDecoderDelete().

  **Форма вызова [`WebPAnimDecoderGetDemuxer`](../../docs/core_catalog/bindings/image.lm2#L61067):**

  ```lm2
  image\libwebp\WebPAnimDecoderGetDemuxer(input_dec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demux.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L349) · [demux.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_18d57f56c95fea96).

- [`image\WebPAnimDecoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L62949)

  Всегда следует вызывать для инициализации новой structure WebPAnimDecoderOptions перед изменением. Возвращает false в случае несоответствия версий. Прежде чем использовать object 'dec_options', WebPAnimDecoderOptionsInit() должен завершиться успешно.

  **Форма вызова [`WebPAnimDecoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L62949):**

  ```lm2
  image\libwebp\WebPAnimDecoderOptionsInit(input_dec_options)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demux.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L267) · [demux.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_942e9c1c9740dc84).

- [`image\WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L62266)

  Внутренняя точка входа с проверкой версии.

  **Форма вызова [`WebPAnimDecoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L62266):**

  ```lm2
  image\libwebp\WebPAnimDecoderOptionsInitInternal(input_arg1 input_arg2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [demux.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L263) · [demux.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_30b8d87f1888b07c).

- [`image\WebPDecode`](../../docs/core_catalog/bindings/image.lm2#L61924)

  Неинкрементная версия. Эта версия декодирует сразу все данные с учетом 'config'. Возвращает статус декодирования (который должен быть VP8_STATUS_OK, если декодирование прошло успешно). Обратите внимание, что 'config' не может быть NULL.

  **Форма вызова [`WebPDecode`](../../docs/core_catalog/bindings/image.lm2#L61924):**

  ```lm2
  image\libwebp\WebPDecode(input_data input_data_size input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L505) · [decode.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_591f64bd91e96981).

- [`image\WebPDecodeARGB`](../../docs/core_catalog/bindings/image.lm2#L62097)

  То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные A, R, G, B, A, R, G, B....

  **Форма вызова [`WebPDecodeARGB`](../../docs/core_catalog/bindings/image.lm2#L62097):**

  ```lm2
  image\libwebp\WebPDecodeARGB(input_data input_data_size input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L64) · [decode.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_cc476b7a228e3ee0).

- [`image\WebPDecodeARGBInto`](../../docs/core_catalog/bindings/image.lm2#L61993)

  **Форма вызова [`WebPDecodeARGBInto`](../../docs/core_catalog/bindings/image.lm2#L61993):**

  ```lm2
  image\libwebp\WebPDecodeARGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7050e504f2cc5009).

- [`image\WebPDecodeBGR`](../../docs/core_catalog/bindings/image.lm2#L62106)

  То же, что и WebPDecodeRGB, но возвращает упорядоченные данные B, G, R, B, G, R....

  **Форма вызова [`WebPDecodeBGR`](../../docs/core_catalog/bindings/image.lm2#L62106):**

  ```lm2
  image\libwebp\WebPDecodeBGR(input_data input_data_size input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L77) · [decode.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_acf44acd46b24af9).

- [`image\WebPDecodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L62115)

  То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные B, G, R, A, B, G, R, A....

  **Форма вызова [`WebPDecodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L62115):**

  ```lm2
  image\libwebp\WebPDecodeBGRA(input_data input_data_size input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L68) · [decode.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_02837e3b1257497e).

- [`image\WebPDecodeBGRAInto`](../../docs/core_catalog/bindings/image.lm2#L62002)

  **Форма вызова [`WebPDecodeBGRAInto`](../../docs/core_catalog/bindings/image.lm2#L62002):**

  ```lm2
  image\libwebp\WebPDecodeBGRAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c82e687311322e00).

- [`image\WebPDecodeBGRInto`](../../docs/core_catalog/bindings/image.lm2#L62011)

  **Форма вызова [`WebPDecodeBGRInto`](../../docs/core_catalog/bindings/image.lm2#L62011):**

  ```lm2
  image\libwebp\WebPDecodeBGRInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_dfc8b2d3fbe836af).

- [`image\WebPDecodeRGB`](../../docs/core_catalog/bindings/image.lm2#L62125)

  То же, что и WebPDecodeRGBA, но возвращает упорядоченные данные R, G, B, R, G, B.... Если битовый поток содержит прозрачность, он игнорируется.

  **Форма вызова [`WebPDecodeRGB`](../../docs/core_catalog/bindings/image.lm2#L62125):**

  ```lm2
  image\libwebp\WebPDecodeRGB(input_data input_data_size input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L72) · [decode.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_4b9f63238488dda1).

- [`image\WebPDecodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L62136)

  Декодирует изображения WebP, на которые указывает 'data', и возвращает образцы RGBA вместе с размерами *ширины и *высоты. Выборки в memory располагаются в следующем порядке: R, G, B, A, R, G, B, A... в порядке сканирования (независимо от порядка байтов). Возвращенный pointer следует удалить, вызвав WebPFree(). Возвращает NULL в случае ошибки.

  **Форма вызова [`WebPDecodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L62136):**

  ```lm2
  image\libwebp\WebPDecodeRGBA(input_data input_data_size input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L56) · [decode.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_bc8d3e78c0477a13).

- [`image\WebPDecodeRGBAInto`](../../docs/core_catalog/bindings/image.lm2#L62023)

  Эти пять function являются вариантами предыдущих и декодируют изображение непосредственно в заранее выделенный buffer 'output_buffer'. Максимальный объем памяти, доступный в этом buffer, обозначается 'output_buffer_size'. Если этого storage недостаточно (или произошла ошибка), возвращается NULL. В противном случае для удобства возвращается output_buffer. parameter 'output_stride' определяет расстояние (в byte) между строками развертки. Следовательно, ожидается, что output_buffer_size будет как минимум output_stride x высота изображения.

  **Форма вызова [`WebPDecodeRGBAInto`](../../docs/core_catalog/bindings/image.lm2#L62023):**

  ```lm2
  image\libwebp\WebPDecodeRGBAInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L95) · [decode.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c1b65e9bbb83cc6d).

- [`image\WebPDecodeRGBInto`](../../docs/core_catalog/bindings/image.lm2#L62033)

  Варианты RGB и BGR. Здесь также информация о прозрачности, если она присутствует, будет удалена и проигнорирована.

  **Форма вызова [`WebPDecodeRGBInto`](../../docs/core_catalog/bindings/image.lm2#L62033):**

  ```lm2
  image\libwebp\WebPDecodeRGBInto(input_data input_data_size input_output_buffer input_output_buffer_size input_output_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L113) · [decode.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_45e3764ce25cc545).

- [`image\WebPDecodeYUV`](../../docs/core_catalog/bindings/image.lm2#L62061)

  Декодируйте изображения WebP, на которые указывает 'data', в format Y'UV(*). Возвращаемый pointer — это buffer выборок Y. По возвращении *u и *v будут указывать на данные цветности U и V. Эти buffer U и V не нужно передавать в WebPFree(), в отличие от возвращаемого buffer Y luma. Размеры плоскостей U и V равны (*width + 1) / 2  и (*height + 1) / 2. ). При возврате buffer Y имеет stride, возвращаемый как «*stride», а U и V имеют общий stride, возвращаемый как «*uv_stride». 'width' и 'height' могут быть NULL, остальные pointer быть не должны. Возвращает NULL в случае ошибки. (*) Также называется Y'CbCr. См.: https://en.wikipedia.org/wiki/YCbCr.

  **Форма вызова [`WebPDecodeYUV`](../../docs/core_catalog/bindings/image.lm2#L62061):**

  ```lm2
  image\libwebp\WebPDecodeYUV(input_data input_data_size input_width input_height input_u input_v input_stride input_uv_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L81) · [decode.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_fc1103b16018c4f2).

- [`image\WebPDecodeYUVInto`](../../docs/core_catalog/bindings/image.lm2#L61975)

  WebPDecodeYUVInto() — это вариант WebPDecodeYUV(), который работает непосредственно с предварительно выделенными buffer плоскостей яркости/цветности. Эта function требует передачи stride: одного для плоскости яркости и по одному для каждой из цветных. Размер каждого buffer плоскости передается как 'luma_size', 'u_size'  и 'v_size' соответственно. Возвращается pointer на плоскость яркости ('*luma') или NULL, если во время декодирования произошла ошибка (или если некоторые buffer оказались слишком маленькими).

  **Форма вызова [`WebPDecodeYUVInto`](../../docs/core_catalog/bindings/image.lm2#L61975):**

  ```lm2
  image\libwebp\WebPDecodeYUVInto(input_data input_data_size input_luma input_luma_size input_luma_stride input_u input_u_size input_u_stride input_v input_v_size input_v_stride)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L122) · [decode.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_2a8dbbe51df85a97).

- [`image\WebPGetDecoderVersion`](../../docs/core_catalog/bindings/image.lm2#L62889)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPGetDecoderVersion`](../../docs/core_catalog/bindings/image.lm2#L62889):**

  ```lm2
  image\libwebp\WebPGetDecoderVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [decode.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L39) · [decode.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b4fa37c89c11a23d).

- [`image\WebPValidateDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L61101)

  Возвращает true, если 'config' не NULL и все parameter конфигурации находятся в допустимых диапазонах.

  **Форма вызова [`WebPValidateDecoderConfig`](../../docs/core_catalog/bindings/image.lm2#L61101):**

  ```lm2
  image\libwebp\WebPValidateDecoderConfig(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L486) · [decode.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_08225e06c96dde3f).

- [`image\bmp_decode`](../../docs/core_catalog/bindings/image.lm2#L59920)

  Раскодируйте BMP

  **Результат:** BMP_OK об успехе

  **Форма вызова [`bmp_decode`](../../docs/core_catalog/bindings/image.lm2#L59920):**

  ```lm2
  image\libnsbmp\bmp_decode(input_bmp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libnsbmp.c:1275](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1275) · [libnsbmp.h:192](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_61e3e1c3a25bfd45).

- [`image\bmp_decode_trans`](../../docs/core_catalog/bindings/image.lm2#L59833)

  Декодируйте BMP с помощью "limited transparency".

  **Результат:** BMP_OK об успехе

  **Форма вызова [`bmp_decode_trans`](../../docs/core_catalog/bindings/image.lm2#L59833):**

  ```lm2
  image\libnsbmp\bmp_decode_trans(input_bmp input_transparent_colour)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libnsbmp.c:1342](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1342) · [libnsbmp.h:204](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_a70ae5a64bd1bfb3).

- [`image\cp_inflate`](../../docs/core_catalog/bindings/image.lm2#L2134)

  верните 1 в случае успеха, 0 в случае неудачи.

  **Форма вызова [`cp_inflate`](../../docs/core_catalog/bindings/image.lm2#L2134):**

  ```lm2
  image\cute_png\cp_inflate(input_in input_in_bytes input_out input_out_bytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_png.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L141) · [cute_png.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_aaeba1d4aaa853bc).

- [`image\cp_load_blank`](../../docs/core_catalog/bindings/image.lm2#L2022)

  **Форма вызова [`cp_load_blank`](../../docs/core_catalog/bindings/image.lm2#L2022):**

  ```lm2
  image\cute_png\cp_load_blank(input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_png.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_c045a2adb353bc95).

- [`image\cp_load_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L1999)

  загружает индексированные (с палитрой) png-файлы, но не разделяет изображение на пиксели RGBA. Эти две function возвращают cp_indexed_image_t::pix как 0. В случае ошибок вызовите бесплатно cp_indexed_image_t::pix, когда закончите, или вызовите cp_free_indexed_png.

  **Форма вызова [`cp_load_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L1999):**

  ```lm2
  image\cute_png\cp_load_indexed_png(input_file_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_png.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L178) · [cute_png.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_d6624ab61d095213).

- [`image\cp_load_indexed_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2079)

  **Форма вызова [`cp_load_indexed_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2079):**

  ```lm2
  image\cute_png\cp_load_indexed_png_mem(input_png_data input_png_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_png.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_91c3e3dc9376e220).

- [`image\cp_load_png`](../../docs/core_catalog/bindings/image.lm2#L1987)

  эти две function возвращают cp_image_t::pix как 0 в случае ошибок, вызовите бесплатно cp_image_t::pix после завершения или вызовите cp_free_png

  **Форма вызова [`cp_load_png`](../../docs/core_catalog/bindings/image.lm2#L1987):**

  ```lm2
  image\cute_png\cp_load_png(input_file_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_png.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L167) · [cute_png.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_c45af86eae44e39f).

- [`image\cp_load_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2068)

  **Форма вызова [`cp_load_png_mem`](../../docs/core_catalog/bindings/image.lm2#L2068):**

  ```lm2
  image\cute_png\cp_load_png_mem(input_png_data input_png_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_png.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_45d4b590b141bf91).

- [`image\cp_load_png_wh`](../../docs/core_catalog/bindings/image.lm2#L2095)

  Считывает w/h png без выполнения какой-либо другой распаковки или анализа.

  **Форма вызова [`cp_load_png_wh`](../../docs/core_catalog/bindings/image.lm2#L2095):**

  ```lm2
  image\cute_png\cp_load_png_wh(input_png_data input_png_length input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [cute_png.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L175) · [cute_png.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_1f6c5ef8d872f001).

- [`image\jd_decomp`](../../docs/core_catalog/bindings/image.lm2#L73375)

  **Форма вызова [`jd_decomp`](../../docs/core_catalog/bindings/image.lm2#L73375):**

  ```lm2
  image\tjpgdec\jd_decomp(input_jd input_outfunc input_scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tjpgd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.h#L95) · [tjpgd.c:1119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tjpgdec/src/tjpgd.c#L1119)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_tjpgdec.ru.md#method-capi_ad25fd77f65640fe).

- [`image\lodepng_decode`](../../docs/core_catalog/bindings/image.lm2#L64097)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

  **Форма вызова [`lodepng_decode`](../../docs/core_catalog/bindings/image.lm2#L64097):**

  ```lm2
  image\lodepng\lodepng_decode(input_out input_w input_h input_state input_in input_insize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lodepng.h:980](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L980) · [lodepng.h:984](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_35d8146afdd8698b).

- [`image\lodepng_decode24`](../../docs/core_catalog/bindings/image.lm2#L64065)

  То же, что lodepng_decode_memory, но всегда декодирует в 24-битное необработанное изображение RGB.

  **Форма вызова [`lodepng_decode24`](../../docs/core_catalog/bindings/image.lm2#L64065):**

  ```lm2
  image\lodepng\lodepng_decode24(input_out input_w input_h input_in input_insize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lodepng.h:159](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L159) · [lodepng.h:160](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a3f6bf3e99e19775).

- [`image\lodepng_decode32`](../../docs/core_catalog/bindings/image.lm2#L64075)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

  **Форма вызова [`lodepng_decode32`](../../docs/core_catalog/bindings/image.lm2#L64075):**

  ```lm2
  image\lodepng\lodepng_decode32(input_out input_w input_h input_in input_insize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lodepng.h:155](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L155) · [lodepng.h:156](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_caf3978dd36bb36a).

- [`image\lodepng_decode_memory`](../../docs/core_catalog/bindings/image.lm2#L64046)

  Преобразует данные PNG в memory в необработанные данные пикселей. После декодирования его размер на w*h*(byte на пиксель) byte больше, чем изначально. Количество byte на пиксель зависит от типа цвета и разрядности. Должен быть освобожден после использования с free(*out). Примечание. Для цветов 16 (bit на канал) используется format с прямым порядком byte, как в PNG.

  **Результат:** error code LodePNG (0 означает отсутствие ошибки).

  **Форма вызова [`lodepng_decode_memory`](../../docs/core_catalog/bindings/image.lm2#L64046):**

  ```lm2
  image\lodepng\lodepng_decode_memory(input_out input_w input_h input_in input_insize input_colortype input_bitdepth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lodepng.h:136](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L136) · [lodepng.h:151](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_61b08626f94e1fb0).

- [`image\lodepng_decoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L64408)

  **Форма вызова [`lodepng_decoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L64408):**

  ```lm2
  image\lodepng\lodepng_decoder_settings_init(input_settings)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lodepng.h:848](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L848)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_55d09ab62f1b7a04).

- [`image\lodepng_inflate`](../../docs/core_catalog/bindings/image.lm2#L63867)

  Раздуть buffer. Накачивание — это этап декомпрессии сдувания. После использования buffer должен быть освобожден.

  **Форма вызова [`lodepng_inflate`](../../docs/core_catalog/bindings/image.lm2#L63867):**

  ```lm2
  image\lodepng\lodepng_inflate(input_out input_outsize input_in input_insize input_settings)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lodepng.h:1124](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1124) · [lodepng.h:1125](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_68eb03b9f9913253).

- [`image\njDecode`](../../docs/core_catalog/bindings/image.lm2#L64756)

  njDecode: декодировать изображение JPEG. Декодирует дамп memory файла JPEG во внутренние buffer. parameter: jpeg = pointer на дамп memory. размер = Размер файла JPEG.

  **Результат:** error code в случае неудачи или NJ_OK (ноль) в случае успеха.

  **Форма вызова [`njDecode`](../../docs/core_catalog/bindings/image.lm2#L64756):**

  ```lm2
  image\nanojpeg\njDecode(input_jpeg input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [nanojpeg.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L132) · [nanojpeg.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_1fe68c07d348c766).

- [`image\nsgif_frame_decode`](../../docs/core_catalog/bindings/image.lm2#L60087)

  Декодирует frame GIF.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_frame_decode`](../../docs/core_catalog/bindings/image.lm2#L60087):**

  ```lm2
  image\libnsgif\nsgif_frame_decode(input_gif input_frame input_bitmap)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gif.c:1950](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1950) · [nsgif.h:348](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_bf297ee77f7bb39e).

- [`image\qoi_decode`](../../docs/core_catalog/bindings/image.lm2#L65408)

  Декодируйте изображение QOI из memory.

  **Форма вызова [`qoi_decode`](../../docs/core_catalog/bindings/image.lm2#L65408):**

  ```lm2
  image\qoi\qoi_decode(input_data input_size input_desc input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qoi.h:281](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L281) · [qoi.h:289](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_qoi.ru.md#method-capi_3d56ff4bdb00c6eb).

- [`image\spng_decode_chunks`](../../docs/core_catalog/bindings/image.lm2#L60884)

  **Форма вызова [`spng_decode_chunks`](../../docs/core_catalog/bindings/image.lm2#L60884):**

  ```lm2
  image\libspng\spng_decode_chunks(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [spng.h:471](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_8713fcb90bc83a7c).

- [`image\spng_decode_image`](../../docs/core_catalog/bindings/image.lm2#L60747)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_decode_image`](../../docs/core_catalog/bindings/image.lm2#L60747):**

  ```lm2
  image\libspng\spng_decode_image(input_ctx input_out input_len input_fmt input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [spng.h:465](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L465) · [spng.h:466](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L466)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ff43f251bf1564b7).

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_decoded_image_size`](../../docs/core_catalog/bindings/image.lm2#L60706):**

  ```lm2
  image\libspng\spng_decoded_image_size(input_ctx input_fmt input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [spng.h:463](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L463) · [example.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_990f3d70ee3bd816).

- [`image\stbi_load`](../../docs/core_catalog/bindings/image.lm2#L68319)

  **Форма вызова [`stbi_load`](../../docs/core_catalog/bindings/image.lm2#L68319):**

  ```lm2
  image\stb\stbi_load(input_filename input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:469](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ef4d228ee73a8300).

- [`image\stbi_load_16`](../../docs/core_catalog/bindings/image.lm2#L68336)

  **Форма вызова [`stbi_load_16`](../../docs/core_catalog/bindings/image.lm2#L68336):**

  ```lm2
  image\stb\stbi_load_16(input_filename input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:491](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f3d1c88d30a1d8ac).

- [`image\stbi_load_16_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68778)

  /////////////////////////////////

  **Форма вызова [`stbi_load_16_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68778):**

  ```lm2
  image\stb\stbi_load_16_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:482](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L482) · [stb_image.h:487](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1a22a48a124f22b0).

- [`image\stbi_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68758)

  /////////////////////////////////

  **Форма вызова [`stbi_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68758):**

  ```lm2
  image\stb\stbi_load_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:460](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L460) · [stb_image.h:465](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_063ce5573bf961ee).

- [`image\stbi_loadf`](../../docs/core_catalog/bindings/image.lm2#L68353)

  **Форма вызова [`stbi_loadf`](../../docs/core_catalog/bindings/image.lm2#L68353):**

  ```lm2
  image\stb\stbi_loadf(input_filename input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:504](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e47d197b591ac2dc).

- [`image\stbi_loadf_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68798)

  /////////////////////////////////

  **Форма вызова [`stbi_loadf_from_memory`](../../docs/core_catalog/bindings/image.lm2#L68798):**

  ```lm2
  image\stb\stbi_loadf_from_memory(input_buffer input_len input_x input_y input_channels_in_file input_desired_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:495](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L495) · [stb_image.h:500](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_2ecb151984dd9342).

- [`image\stbi_set_flip_vertically_on_load`](../../docs/core_catalog/bindings/image.lm2#L68008)

  переверните изображение по вертикали, чтобы первый пиксель в выходном array был внизу слева

  **Форма вызова [`stbi_set_flip_vertically_on_load`](../../docs/core_catalog/bindings/image.lm2#L68008):**

  ```lm2
  image\stb\stbi_set_flip_vertically_on_load(input_flag_true_if_should_flip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:581](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L581) · [stb_image.h:582](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f6a8bf57c199493f).

- [`image\stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L68013)

  **Форма вызова [`stbi_set_flip_vertically_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L68013):**

  ```lm2
  image\stb\stbi_set_flip_vertically_on_load_thread(input_flag_true_if_should_flip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:589](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L589)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8aaf4d9f0d959019).

- [`image\stbi_set_unpremultiply_on_load`](../../docs/core_catalog/bindings/image.lm2#L68023)

  для format изображений, в которых явно указано, что у них предварительно умножена альфа, мы просто возвращаем цвета, хранящиеся в файле. установите этот flag, чтобы принудительно отменить предварительное умножение. результаты не определены, если переполнение без предварительного умножения.

  **Форма вызова [`stbi_set_unpremultiply_on_load`](../../docs/core_catalog/bindings/image.lm2#L68023):**

  ```lm2
  image\stb\stbi_set_unpremultiply_on_load(input_flag_true_if_should_unpremultiply)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:572](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L572) · [stb_image.h:575](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fe812cfdf83974c7).

- [`image\stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L68031)

  как указано выше, но применяется только к изображениям, загруженным в thread, вызывающий function. Эта function доступна только в том случае, если ваш compiler поддерживает локальные переменные thread; вызов его не сможет связать, если ваш compiler этого не сделает

  **Форма вызова [`stbi_set_unpremultiply_on_load_thread`](../../docs/core_catalog/bindings/image.lm2#L68031):**

  ```lm2
  image\stb\stbi_set_unpremultiply_on_load_thread(input_flag_true_if_should_unpremultiply)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:584](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L584) · [stb_image.h:587](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ef438d1748b09964).

- [`image\stbi_zlib_decode_buffer`](../../docs/core_catalog/bindings/image.lm2#L70145)

  **Форма вызова [`stbi_zlib_decode_buffer`](../../docs/core_catalog/bindings/image.lm2#L70145):**

  ```lm2
  image\stb\stbi_zlib_decode_buffer(input_obuffer input_olen input_ibuffer input_ilen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:596](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a9e633ae3dc3039a).

- [`image\stbi_zlib_decode_malloc`](../../docs/core_catalog/bindings/image.lm2#L68439)

  **Форма вызова [`stbi_zlib_decode_malloc`](../../docs/core_catalog/bindings/image.lm2#L68439):**

  ```lm2
  image\stb\stbi_zlib_decode_malloc(input_buffer input_len input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:595](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6769853cc17a587f).

- [`image\stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/bindings/image.lm2#L68407)

  Клиент ZLIB — используется PNG, доступен для других целей.

  **Форма вызова [`stbi_zlib_decode_malloc_guesssize`](../../docs/core_catalog/bindings/image.lm2#L68407):**

  ```lm2
  image\stb\stbi_zlib_decode_malloc_guesssize(input_buffer input_len input_initial_size input_outlen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [stb_image.h:591](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L591) · [stb_image.h:593](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ea955e0063a4c42e).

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
            return: image\cp_inflate(in in_bytes out out_bytes)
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
            return: image\qoi_decode(data size desc channels)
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
            return: image\spng_decoded_image_size(ctx fmt len)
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

  Освободите всю memory, связанную с buffer. Всегда должен вызываться последним. Примечание: не освобождает саму structure 'buffer'.

  **Форма вызова [`WebPFreeDecBuffer`](../../docs/core_catalog/bindings/image.lm2#L63064):**

  ```lm2
  image\libwebp\WebPFreeDecBuffer(input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [decode.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L228) · [decode.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/decode.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_d20537252f8d2b7d).

- [`image\bmp_analyse`](../../docs/core_catalog/bindings/image.lm2#L59863)

  Проанализируйте BMP перед декодированием.

  **Результат:** BMP_OK в случае успеха или error code в случае сбоя.

  **Форма вызова [`bmp_analyse`](../../docs/core_catalog/bindings/image.lm2#L59863):**

  ```lm2
  image\libnsbmp\bmp_analyse(input_bmp input_size input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libnsbmp.c:1238](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1238) · [libnsbmp.h:161](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_8759baff11e227d5).

- [`image\gd_open_gif`](../../docs/core_catalog/bindings/image.lm2#L2215)

  **Форма вызова [`gd_open_gif`](../../docs/core_catalog/bindings/image.lm2#L2215):**

  ```lm2
  image\gifdec\gd_open_gif(input_fname)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gifdec.h:45](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_3f53eb9c0fa1f275).

- [`image\ico_analyse`](../../docs/core_catalog/bindings/image.lm2#L59908)

  Проанализируйте ICO перед декодированием.

  **Результат:** BMP_OK об успехе

  **Форма вызова [`ico_analyse`](../../docs/core_catalog/bindings/image.lm2#L59908):**

  ```lm2
  image\libnsbmp\ico_analyse(input_ico input_size input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [libnsbmp.c:1260](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1260) · [libnsbmp.h:177](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_2baf7620b7ee73b3).

- [`image\qoi_read`](../../docs/core_catalog/bindings/image.lm2#L65376)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Входной PNG/QOI и имя выходного файла с расширением .png либо .qoi.

  **Форма вызова [`qoi_read`](../../docs/core_catalog/bindings/image.lm2#L65376):**

  ```lm2
  image\qoi\qoi_read(input_filename input_desc input_channels)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [qoi.h:255](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L255) · [qoi.h:265](https://github.com/phoboslab/qoi/blob/ffb2d2cb74a1de60819b21b939f7209aa53e91c1/qoi.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_qoi.ru.md#method-capi_0f9e4e5c78e5c435).

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
