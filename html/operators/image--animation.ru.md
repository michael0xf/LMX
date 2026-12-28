# Кадры и анимация

Кадры и анимация — библиотеки gifdec, jo_gif, LibNSGIF, libwebp, msf_gif и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| gifdec | [Справка](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2503) | Декодирование кадров GIF и композиция RGB-изображений с использованием действующего декодера и его текущей палитры. |
| msf_gif | [Справка](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L69866) | Кодирование кадров анимированного GIF в буферы с явным освобождением кодера и результата. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70110) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| jo_gif | [Справка](../../docs/core_catalog/bindings/media_jo_gif.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64132) | Запись изображений и анимации в GIF. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L65726) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSGIF | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L64377) | Сканирование и декодирование анимированного GIF с различением общей палитры и палитр отдельных кадров. |

<a id="purpose-animation"></a>
## Кадры и анимация

Анимация объединяет кадры, их длительность и правила обновления общего изображения. При чтении переходите по кадрам и учитывайте палитру; при записи сначала создайте последовательность, добавьте кадры и завершите поток.

<a id="family-animation-read"></a>
### Разбор кадров и частей анимации

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | У WebPDemuxInternal: описание байтов WebP, разрешение частичного входа, выходное состояние разбора и версия ABI — в порядке arg1…arg4. |
| `gif`, `dmux`, `state` | Действующее состояние анимации, декодера или контейнера. |
| `data`, `size`, `buffer` | Входные/выходные данные контейнера либо пиксели кадра; pitchInBytes задаёт шаг строки пикселей. |
| `frame`, `frame_new`, `frame_number`, `iter`, `chunk_number`, `fourcc` | Номер кадра/части, идентификатор части и место для её описания или количества. |
| `delay_cs`, `delay_default`, `delay_min`, `disposal` | Длительность кадра в сотых долях секунды, повторение анимации и способ замены предыдущего кадра. |
| `table`, `entries`, `color`, `bitmap_fmt`, `bitmap_vt`, `feature` | Палитра, формат пикселей, настройки качества/контейнера и способ владения копируемыми данными. |
| `gif_out`, `area`, `err` | Приёмник записи или места для результата, области изменения и кода ошибки. |

- [`image.WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L68352)

  Анализирует полный файл WebP, заданный 'data'. Для отдельных изображений может отсутствовать только заголовок файла WebP или заголовок файла и заголовок фрагмента. Возвращает object WebPDemuxer при успешном анализе, в противном случае — NULL.

  **Форма вызова [`WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L68352):**

  ```lm2
  image.libwebp\WebPDemux(input_data)
  ```

  **Реализация в заголовке:** [demux.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-97) · [LMX adapter: image.lm2:68345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68345)

  Источник: [demux.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-94) · [LMX adapter: image.lm2:68345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68345) · [demux.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-97) · [LMX adapter: image.lm2:68345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68345)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3204c87f4198c840).

  <a id="reading-method-capi_3204c87f4198c840"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L68175)

  Освобождает memory, связанную с 'dmux'.

  **Форма вызова [`WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L68175):**

  ```lm2
  image.libwebp\WebPDemuxDelete(input_dmux)
  ```

  **Реализация C:** [demux.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-767)

  Источник: [demux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-114) · [LMX adapter: image.lm2:68170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68170) · [demux.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-115) · [LMX adapter: image.lm2:68170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68170)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_fdd599e080b05f82).

  <a id="reading-method-capi_fdd599e080b05f82"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67605)

  Извлекает instance 'chunk_number' чанка с идентификатором 'fourcc' из 'dmux'. 'fourcc'  — array символов, содержащего Fourcc возвращаемого чанка, например "ICCP", "XMP ", "EXIF", etc. Установка 'chunk_number' равным 0 вернет последний фрагмент в наборе. Возвращает true, если чанк найден, и false в противном случае. Доступ к payload фрагмента изображения осуществляется через WebPDemuxGetFrame() и связанные function. Вызовите WebPDemuxReleaseChunkIterator(), когда использование iterator будет завершено. примечание: 'dmux' должен сохраняться на протяжении всего lifetime iterator.

  **Форма вызова [`WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67605):**

  ```lm2
  image.libwebp\WebPDemuxGetChunk(input_dmux input_fourcc input_chunk_number input_iter)
  ```

  **Реализация C:** [demux.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-947)

  Источник: [demux.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-199) · [LMX adapter: image.lm2:67590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67590) · [demux.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-208) · [LMX adapter: image.lm2:67590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67590)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b6c544d4c0221619).

  <a id="reading-method-capi_b6c544d4c0221619"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L67623)

  Извлекает frame 'frame_number' из 'dmux'. 'iter->fragment' указывает на frame при возврате из этой function. Установка 'frame_number' равным 0 вернет последний frame изображения. Возвращает false, если 'dmux' равен NULL или frame 'frame_number' отсутствует. Вызовите WebPDemuxReleaseIterator() после завершения использования iterator. примечание: 'dmux' должен сохраняться в течение всего срока службы 'iter'.

  **Форма вызова [`WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L67623):**

  ```lm2
  image.libwebp\WebPDemuxGetFrame(input_dmux input_frame_number input_iter)
  ```

  **Реализация C:** [demux.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-875)

  Источник: [demux.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-164) · [LMX adapter: image.lm2:67610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67610) · [demux.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-170) · [LMX adapter: image.lm2:67610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67610)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_91749a3286fe859c).

  <a id="reading-method-capi_91749a3286fe859c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L67585)

  Получите значение 'feature' из 'dmux'. примечание: значения действительны только в том случае, если использовался WebPDemux() или WebPDemuxPartial() вернул состояние > WEBP_DEMUX_PARSING_HEADER. Если 'feature' — WEBP_FF_FORMAT_FLAGS, возвращаемое значение представляет собой побитовую комбинацию значений WebPFeatureFlags. Если 'feature' — WEBP_FF_LOOP_COUNT, WEBP_FF_BACKGROUND_COLOR, , возвращаемое значение имеет смысл только в том случае, если битовый поток анимирован.

  **Форма вызова [`WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L67585):**

  ```lm2
  image.libwebp\WebPDemuxGetI(input_dmux input_feature)
  ```

  **Реализация C:** [demux.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-787)

  Источник: [demux.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-133) · [LMX adapter: image.lm2:67573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67573) · [demux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-140) · [LMX adapter: image.lm2:67573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67573)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_299a4f1be02a42b0).

  <a id="reading-method-capi_299a4f1be02a42b0"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L67503)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L67503):**

  ```lm2
  image.libwebp\WebPDemuxInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [demux.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-708)

  Источник: [demux.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-90) · [LMX adapter: image.lm2:67491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67491) · [demux.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-91) · [LMX adapter: image.lm2:67491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67491)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7d7641b573db065d).

  <a id="reading-method-capi_7d7641b573db065d"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L68074)

  Устанавливает 'iter->chunk' так, чтобы он указывал на следующий ('iter->chunk_num' + 1) или предыдущий ('iter->chunk_num' - 1) чанк. Эти function не зацикливаются. Возвращает true в случае успеха и false в противном случае.

  **Форма вызова [`WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L68074):**

  ```lm2
  image.libwebp\WebPDemuxNextChunk(input_iter)
  ```

  **Реализация C:** [demux.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-957)

  Источник: [demux.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-213) · [LMX adapter: image.lm2:68067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68067) · [demux.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-216) · [LMX adapter: image.lm2:68067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68067)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_10a1fda2e3ec0ba4).

  <a id="reading-method-capi_10a1fda2e3ec0ba4"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L68198)

  Устанавливает 'iter->fragment' так, чтобы он указывал на следующий ('iter->frame_num' + 1) или предыдущий ('iter->frame_num' - 1) frame. Эти function не зацикливаются. Возвращает true в случае успеха и false в противном случае.

  **Форма вызова [`WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L68198):**

  ```lm2
  image.libwebp\WebPDemuxNextFrame(input_iter)
  ```

  **Реализация C:** [demux.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-883)

  Источник: [demux.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-173) · [LMX adapter: image.lm2:68191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68191) · [demux.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-176) · [LMX adapter: image.lm2:68191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68191)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_5524db8ae23c92ae).

  <a id="reading-method-capi_5524db8ae23c92ae"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L67533)

  Анализирует возможно неполный файл WebP, заданный 'data'. Если 'state' не NULL, он будет установлен для указания состояния демультиплексора. Возвращает NULL в случае ошибки или если данных недостаточно для начала анализа; и object WebPDemuxer при успешном анализе. Обратите внимание, что WebPDemuxer сохраняет внутренние pointer на сегмент memory 'data'. Если эти данные нестабильны, object демультиплексора следует удалить (путем вызова WebPDemuxDelete()) и повторного вызова WebPDemuxPartial() для новых данных. Обычно это недорогая операция.

  **Форма вызова [`WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L67533):**

  ```lm2
  image.libwebp\WebPDemuxPartial(input_data input_state)
  ```

  **Реализация в заголовке:** [demux.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-109) · [LMX adapter: image.lm2:67521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67521)

  Источник: [demux.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-101) · [LMX adapter: image.lm2:67521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67521) · [demux.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-109) · [LMX adapter: image.lm2:67521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67521)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_8fd0075f38566ecf).

  <a id="reading-method-capi_8fd0075f38566ecf"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L68079)

  **Форма вызова [`WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L68079):**

  ```lm2
  image.libwebp\WebPDemuxPrevChunk(input_iter)
  ```

  **Реализация C:** [demux.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-966)

  Источник: [demux.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-217) · [LMX adapter: image.lm2:68067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68067)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_698356ffdf68dc4a).

  <a id="reading-method-capi_698356ffdf68dc4a"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L68203)

  **Форма вызова [`WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L68203):**

  ```lm2
  image.libwebp\WebPDemuxPrevFrame(input_iter)
  ```

  **Реализация C:** [demux.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-888)

  Источник: [demux.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-177) · [LMX adapter: image.lm2:68191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68191)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_76f0738567f8ad79).

  <a id="reading-method-capi_76f0738567f8ad79"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L68089)

  Освобождает всю memory, связанную с 'iter'. Должен быть вызван перед уничтожением связанного WebPDemuxer с помощью WebPDemuxDelete().

  **Форма вызова [`WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L68089):**

  ```lm2
  image.libwebp\WebPDemuxReleaseChunkIterator(input_iter)
  ```

  **Реализация C:** [demux.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-975)

  Источник: [demux.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-219) · [LMX adapter: image.lm2:68083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68083) · [demux.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-222) · [LMX adapter: image.lm2:68083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68083)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_20a1b105fc736cfa).

  <a id="reading-method-capi_20a1b105fc736cfa"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L68213)

  Освобождает всю memory, связанную с 'iter'. Должен вызываться перед любыми последующими вызовами WebPDemuxGetChunk() на том же итере. Кроме того, его необходимо вызывать перед уничтожением связанного WebPDemuxer с помощью WebPDemuxDelete().

  **Форма вызова [`WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L68213):**

  ```lm2
  image.libwebp\WebPDemuxReleaseIterator(input_iter)
  ```

  **Реализация C:** [demux.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-894)

  Источник: [demux.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-179) · [LMX adapter: image.lm2:68207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68207) · [demux.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-183) · [LMX adapter: image.lm2:68207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68207)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_ad8121c5f1924fc7).

  <a id="reading-method-capi_ad8121c5f1924fc7"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L67959)

  ------------------------------------------------------------------------------

  **Форма вызова [`WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L67959):**

  ```lm2
  image.libwebp\WebPGetDemuxVersion()
  ```

  <a id="worked-capi_63dd141c89e87558"></a>
  **Пример на LMX · `WebPGetDemuxVersion`**

  Проверим, совпадает ли числовая версия с сохранённой в `expectedVersion`.

  ```lm2
  int:
      versionCode := image.libwebp\WebPGetDemuxVersion()
      sameVersion := versionCode = expectedVersion
  ```

  При несовпадении у нас есть оба номера версии, их можно вывести вместе.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает номер версии демультиплексной библиотеки, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной/версии. Например: v2.5.7 — 0x020507.

  </details>

  **Реализация C:** [demux.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-105)

  Источник: [demux.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-73) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67940) · [demux.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-77) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67940)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_63dd141c89e87558).

  <a id="reading-method-capi_63dd141c89e87558"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L2554)

  **Форма вызова [`gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L2554):**

  ```lm2
  image.gifdec\gd_close_gif(input_gif)
  ```

  **Реализация C:** [gifdec.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-525)

  Источник: [gifdec.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-50) · [LMX adapter: image.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2550) · [gifdec.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-50) · [LMX adapter: image.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2550)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_4de055fe79192dc9).

  <a id="reading-method-capi_4de055fe79192dc9"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L2546)

  Вернуть 1, если получен frame; 0, если есть прицеп GIF; -1 в случае ошибки.

  **Форма вызова [`gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L2546):**

  ```lm2
  image.gifdec\gd_get_frame(input_gif)
  ```

  **Реализация C:** [gifdec.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-486)

  Источник: [gifdec.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-484) · [gifdec.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-46) · [LMX adapter: image.lm2:2540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_d4936fc32c91ea9e).

  <a id="reading-method-capi_d4936fc32c91ea9e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L2535)

  **Форма вызова [`gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L2535):**

  ```lm2
  image.gifdec\gd_is_bgcolor(input_gif input_color)
  ```

  **Реализация C:** [gifdec.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-513)

  Источник: [gifdec.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-48) · [LMX adapter: image.lm2:2528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2528) · [gifdec.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-48) · [LMX adapter: image.lm2:2528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2528)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_f3edcc8f2606fd75).

  <a id="reading-method-capi_f3edcc8f2606fd75"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L2523)

  **Форма вызова [`gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L2523):**

  ```lm2
  image.gifdec\gd_render_frame(input_gif input_buffer)
  ```

  **Реализация C:** [gifdec.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-506)

  Источник: [gifdec.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-47) · [LMX adapter: image.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2517) · [gifdec.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-47) · [LMX adapter: image.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2517)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_7201a249ce2ea2f3).

  <a id="reading-method-capi_7201a249ce2ea2f3"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L2559)

  **Форма вызова [`gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L2559):**

  ```lm2
  image.gifdec\gd_rewind(input_gif)
  ```

  **Реализация C:** [gifdec.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-519)

  Источник: [gifdec.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-49) · [LMX adapter: image.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2550) · [gifdec.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-49) · [LMX adapter: image.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2550)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_873df9178571cf2c).

  <a id="reading-method-capi_873df9178571cf2c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L64404)

  Создайте object NSGIF.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L64404):**

  ```lm2
  image.libnsgif\nsgif_create(input_bitmap_vt input_bitmap_fmt input_gif_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1492)

  Источник: [gif.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1491) · [nsgif.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-251) · [LMX adapter: image.lm2:64393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64393)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_98e336c155c20086).

  <a id="reading-method-capi_98e336c155c20086"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L64558)

  Сообщите libnsgif, что все данные gif предоставлены.

  **Форма вызова [`nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L64558):**

  ```lm2
  image.libnsgif\nsgif_data_complete(input_gif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите это после вызова `nsgif_data_scan` со всеми исходными данными GIF. Вы можете вызывать `nsgif_data_scan` несколько раз, пока это не будет вызвано, и после этого `nsgif_data_scan` вернет ошибку.

  Вы можете декодировать GIF до его вызова, однако он не сможет декодировать какие-либо усеченные данные конечного frame и не будет выполнять циклы при управлении через `nsgif_frame_prepare` (поскольку он не знает, будут ли в будущих данных предоставлены еще frame).

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1767)

  Источник: [gif.c:1766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1766) · [nsgif.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-306) · [LMX adapter: image.lm2:64553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64553)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_246cd58d9ad18755).

  <a id="reading-method-capi_246cd58d9ad18755"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L64483)

  Сканируйте данные исходного изображения.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L64483):**

  ```lm2
  image.libnsgif\nsgif_data_scan(input_gif input_size input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это используется для подачи исходных данных в LibNSGIF. Это необходимо вызвать перед вызовом `nsgif_frame_decode`.

  Его можно вызывать несколько раз с увеличением размера. Если он вызывается несколько раз, поскольку доступно больше данных (например, медленная выборка по сети), каждый раз необходимо предоставлять данные, уже переданные в `nsgif_data_scan`.

  Как только все данные будут предоставлены, позвоните по `nsgif_data_complete`.

  Например, если вы вызываете `nsgif_data_scan` с byte данных 25, а затем извлекаете другие byte 10, вам нужно будет вызвать `nsgif_data_scan` с размером 35 byte, и все byte 35 должны находиться в непрерывной memory. Безопасно использовать `realloc` в исходном buffer между вызовами `nsgif_data_scan`.
  (Фактический pointer данных может быть другим.)

  В случае возникновения ошибки все ранее отсканированные frame сохраняются.

  Обратите внимание, что ошибка, возвращаемая этой function, носит чисто информационный характер.
  Пока доступен хотя бы один frame, вы можете отображать frame.

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1612)

  Источник: [gif.c:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1611) · [nsgif.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-272) · [LMX adapter: image.lm2:64472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64472)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_2c56dfa10ef8b568).

  <a id="reading-method-capi_2c56dfa10ef8b568"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L64564)

  Освободите object NSGIF.

  **Форма вызова [`nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L64564):**

  ```lm2
  image.libnsgif\nsgif_destroy(input_gif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1387)

  Источник: [gif.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1386) · [nsgif.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-265) · [LMX adapter: image.lm2:64553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64553)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_f91738f806f53732).

  <a id="reading-method-capi_f91738f806f53732"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L64467)

  Приготовьтесь показать frame.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L64467):**

  ```lm2
  image.libnsgif\nsgif_frame_prepare(input_gif input_area input_delay_cs input_frame_new)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если это последний frame анимации с конечным количеством циклов, возвращаемый `delay_cs` будет `NSGIF_INFINITE`, что указывает на то, что frame должен отображаться вечно.

  Обратите внимание: если для этого gif-файла не был вызван `nsgif_data_complete`, анимированные GIF-файлы не будут возвращаться к началу. Вместо этого он вернет NSGIF_ERR_END_OF_DATA.

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1877)

  Источник: [gif.c:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1876) · [nsgif.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-324) · [LMX adapter: image.lm2:64455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64455)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_f79d51bb6df6f93e).

  <a id="reading-method-capi_f79d51bb6df6f93e"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L64418)

  Получите информацию о GIF из object `nsgif_t`.

  **Результат:** Информация о frame gif или NULL в случае ошибки.

  **Форма вызова [`nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L64418):**

  ```lm2
  image.libnsgif\nsgif_get_frame_info(input_gif input_frame)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1994)

  Источник: [gif.c:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1993) · [nsgif.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-452) · [LMX adapter: image.lm2:64409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64409)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_033b2f8e2b6ab4f6).

  <a id="reading-method-capi_033b2f8e2b6ab4f6"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L64537)

  Получите информацию о GIF из object `nsgif_t`.

  **Результат:** Информация о gif или NULL в случае ошибки.

  **Форма вызова [`nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L64537):**

  ```lm2
  image.libnsgif\nsgif_get_info(input_gif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1988)

  Источник: [gif.c:1987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1987) · [nsgif.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-443) · [LMX adapter: image.lm2:64530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64530)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_ee651b4a8b37800a).

  <a id="reading-method-capi_ee651b4a8b37800a"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L64432)

  Получите глобальную цветовую палитру.

  **Форма вызова [`nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L64432):**

  ```lm2
  image.libnsgif\nsgif_global_palette(input_gif input_table input_entries)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если у GIF нет глобальной таблицы цветов, будет возвращена цветовая палитра по умолчанию.

  Цвета в том же format пикселей, что и `nsgif_bitmap_t`.

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2006)

  Источник: [gif.c:2005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2005) · [nsgif.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-464) · [LMX adapter: image.lm2:64423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64423)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_7ced7007f6340456).

  <a id="reading-method-capi_7ced7007f6340456"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L64450)

  Получите локальную цветовую палитру для frame.

  **Результат:** true, если возвращается палитра, в противном случае — false.

  **Форма вызова [`nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L64450):**

  ```lm2
  image.libnsgif\nsgif_local_palette(input_gif input_frame input_table input_entries)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Фреймы могут не иметь локальной палитры. В этом случае они используют глобальную палитру.
  Эта function возвращает false, если у фрейма нет локальной палитры.

  Цвета в том же format пикселей, что и `nsgif_bitmap_t`.

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2018)

  Источник: [gif.c:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2017) · [nsgif.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-481) · [LMX adapter: image.lm2:64437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64437)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_7824027916fd19fc).

  <a id="reading-method-capi_7824027916fd19fc"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L64549)

  Сбросьте анимацию GIF.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L64549):**

  ```lm2
  image.libnsgif\nsgif_reset(input_gif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Некоторые анимации предназначены для повторения только N раз, а затем навсегда показывают последний frame. Эта function сбрасывает счетчики циклов и frame, чтобы анимацию можно было воспроизвести без затрат на воссоздание object `nsgif_t` и повторное сканирование необработанных данных.

  </details>

  **Реализация C:** [gif.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1867)

  Источник: [nsgif.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-363) · [LMX adapter: image.lm2:64542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64542) · [nsgif.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-375) · [LMX adapter: image.lm2:64542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64542)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_5acdbee38771f57c).

  <a id="reading-method-capi_5acdbee38771f57c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L64496)

  Настройте обработку небольших задержек frame.

  **Форма вызова [`nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L64496):**

  ```lm2
  image.libnsgif\nsgif_set_frame_delay_behaviour(input_gif input_delay_min input_delay_default)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Исторически люди создавали GIF-файлы с небольшой задержкой frame, однако из-за медленного оборудования того времени они фактически воспроизводились намного медленнее. По мере того, как компьютеры ускорялись, декодеры стали игнорировать слишком малые задержки frame, чтобы предотвратить воспроизведение анимации быстрее, чем предполагалось.

  По умолчанию управляемая анимация `nsgif_frame_prepare`() переопределяет задержки frame менее 2 сантисекунд с задержкой frame по умолчанию 10 сантисекунд. Это соответствует поведению веб-браузеров и других средств визуализации.

  Как минимальные значения, так и значения по умолчанию могут быть переопределены клиентом для данного GIF. Чтобы получить задержки frame точно так, как указано в файле GIF, установите `delay_min` на ноль.

  Обратите внимание, что это не влияет на задержку frame в structure информации о frame (`nsgif_frame_info_t`), которая всегда будет содержать значения, указанные в GIF.

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1518)

  Источник: [gif.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1517) · [nsgif.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-501) · [LMX adapter: image.lm2:64488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64488)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_d009b30a7b436657).

  <a id="reading-method-capi_d009b30a7b436657"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L64388)

  Преобразуйте method удаления в string.

  **Результат:** Строковое представление данного method утилизации.

  **Форма вызова [`nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L64388):**

  ```lm2
  image.libnsgif\nsgif_str_disposal(input_disposal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2065)

  Источник: [gif.c:2064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2064) · [nsgif.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-414) · [LMX adapter: image.lm2:64381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64381)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_2c8edb29c9478e34).

  <a id="reading-method-capi_2c8edb29c9478e34"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L64525)

  Преобразуйте error code в string.

  **Результат:** Строковое представление данного error code.

  **Форма вызова [`nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L64525):**

  ```lm2
  image.libnsgif\nsgif_strerror(input_err)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2043)

  Источник: [gif.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2042) · [nsgif.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-243) · [LMX adapter: image.lm2:64518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64518)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_8e35f8b1b5e35732).

  <a id="reading-method-capi_8e35f8b1b5e35732"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="example-capi_f3edcc8f2606fd75"></a>
#### Пример на LMX · `gd_is_bgcolor`

В активной палитре GIF фону соответствует цвет с компонентами 10, 20 и 30. Передадим их тремя байтами в порядке красный, зелёный, синий.

```lm2
IsBackground:
    gif :@image.gifdec\gd_GIF
    rgb :@[]uint8_t
    return: int
    run:
        return: image.gifdec\gd_is_bgcolor(gif rgb)
```

Результат 1 означает совпадение с фоном текущей палитры.

[`gd_is_bgcolor`](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_f3edcc8f2606fd75) · [Исходные данные](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2#L65)

**Практические примеры**

- [Прочитать кадр GIF и вернуться к началу](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#scenario-more_systems_gif_single_frame)

<a id="example-capi_7824027916fd19fc"></a>
#### Пример на LMX · `nsgif_local_palette`

В разобранном GIF первый кадр использует общую палитру. Запросим палитру кадра 0, предоставив массив на `NSGIF_MAX_COLOURS` цветов и поле количества.

```lm2
HasLocalPalette:
    const: gif :@image.libnsgif\nsgif_t
    palette :@[]uint32_t
    entries :@size_t
    return: native_bool
    run:
        frame :uint32_t 0
        return: image.libnsgif\nsgif_local_palette(gif frame palette entries)
```

Метод вернёт ложь. Отдельной палитры у кадра нет, поэтому нужно взять общую палитру файла.

[`nsgif_local_palette`](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_7824027916fd19fc) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2#L65) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2#L87)

**Практические примеры**

- [Декодировать кадр GIF](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#scenario-more_data_nsgif_frame)

<a id="family-animation-write"></a>
### Создание анимации

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `gif`, `handle` | Действующее состояние анимации, декодера или контейнера. |
| `width`, `height` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `rgba`, `pixelData`, `pitchInBytes` | Входные/выходные данные контейнера либо пиксели кадра; pitchInBytes задаёт шаг строки пикселей. |
| `centiSecondsPerFrame`, `delayCsec`, `repeat` | Длительность кадра в сотых долях секунды, повторение анимации и способ замены предыдущего кадра. |
| `quality`, `localPalette`, `palSize` | Палитра, формат пикселей, настройки качества/контейнера и способ владения копируемыми данными. |
| `filePointer`, `filename`, `func`, `result` | Приёмник записи или места для результата, области изменения и кода ошибки. |

- [`image.jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L64178)

  гиф | состояние (возвращено из jo_gif_start)

  **Форма вызова [`jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L64178):**

  ```lm2
  image.jo_gif\jo_gif_end(input_gif)
  ```

  Источник: [jo_gif.cpp:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-46) · [jo_gif.cpp:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_b51b879aeb0dccae).

  <a id="reading-method-capi_b51b879aeb0dccae"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L64168)

  гиф | состояние (возвращено из jo_gif_start) rgba | пиксели delayCsec | промежуток времени между frame (в сантисекундах) localPalette | true, если вы хотите, чтобы для этого frame была создана уникальная палитра (не влияет на будущие frame)

  **Форма вызова [`jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L64168):**

  ```lm2
  image.jo_gif\jo_gif_frame(input_gif input_rgba input_delayCsec input_localPalette)
  ```

  Источник: [jo_gif.cpp:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-40) · [jo_gif.cpp:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_d0152a072505d0ae).

  <a id="reading-method-capi_d0152a072505d0ae"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L64149)

  ширина/высота | то же самое для каждого повтора frame | 0 = повторяться вечно, 1 = повторяться один раз и т. д. palSize | должна быть степенью 2 - 1. so, 255, а не 256.

  **Форма вызова [`jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L64149):**

  ```lm2
  image.jo_gif\jo_gif_start(input_filename input_width input_height input_repeat input_palSize)
  ```

  Источник: [jo_gif.cpp:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-35) · [jo_gif.cpp:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_004a3b6330597532).

  <a id="reading-method-capi_004a3b6330597532"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

  <a id="scenario-more_systems_jo_gif_file"></a>
  **Записать кадр GIF с локальной палитрой**

  Создадим красный кадр 4 × 4 и передадим его jo_gif. Палитра — таблица цветов, к которой обращаются пиксели GIF.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsJoGifFile:
      return: int
      run:
          pixels :[64]uchar
          i :int 0
          while: i < 16
              pixels[4 * i] := 255
              pixels[4 * i + 1] := 0
              pixels[4 * i + 2] := 0
              pixels[4 * i + 3] := 255
              i += 1
          writer :image.jo_gif\jo_gif_t image.jo_gif\jo_gif_start("palette.gif" 4 4 0 255)
          standard.assert(writer\fp != 0)
          image.jo_gif\jo_gif_frame(@writer @pixels[0] 5 0)
          image.jo_gif\jo_gif_end(@writer)
          reader :@image.gifdec\gd_GIF image.gifdec\gd_open_gif("palette.gif")
          standard.assert(reader != 0 && reader\width = 4 && reader\height = 4)
          standard.assert(image.gifdec\gd_get_frame(reader) = 1 && reader\gce\delay = 5)
          rgb :[48]uchar
          image.gifdec\gd_render_frame(reader @rgb[0])
          i := 0
          while: i < 16
              standard.assert(rgb[3 * i] >= 240 && rgb[3 * i + 1] <= 16 && rgb[3 * i + 2] <= 16)
              i += 1
          standard.assert(image.gifdec\gd_get_frame(reader) = 0)
          image.gifdec\gd_close_gif(reader)
          standard.assert(standard.remove("palette.gif") = 0)
          standard.puts("jo_gif: red 4x4 frame, delay = 5 cs")
          return: 0
  ```

  После закрытия файла gifdec читает красный кадр 4 × 4 с задержкой 5 сотых секунды. Цвет проверяется с учётом округления при подборе палитры.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jo_gif_file.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jo_gif_file.lm3&lang=ru&ref=main#line-1)

- [`image.msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L69918)

  **Результат:** Ненулевое значение в случае успеха, 0 в случае ошибки.

  **Форма вызова [`msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L69918):**

  ```lm2
  image.msf_gif\msf_gif_begin(input_handle input_width input_height)
  ```

  **Реализация в заголовке:** [msf_gif.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-560) · [LMX adapter: image.lm2:69909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69909)

  Источник: [msf_gif.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-114) · [LMX adapter: image.lm2:69909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69909) · [msf_gif.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-119) · [LMX adapter: image.lm2:69909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69909)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_a98b7ab22c3a203c).

  <a id="reading-method-capi_a98b7ab22c3a203c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

  <a id="scenario-more_systems_msf_gif_memory"></a>
  **Собрать GIF в памяти и прочитать его кадр**

  Закодируем красное изображение 2 × 2 в GIF с задержкой 10 сотых секунды. Готовый буфер прочитаем через stb_image, который поддерживает локальную палитру GIF.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMsfGifMemory:
      return: int
      run:
          pixels :[]uchar [255 0 0 255 255 0 0 255 255 0 0 255 255 0 0 255]
          state :image.msf_gif\MsfGifState
          standard.memset(@state 0 sizeof(state))
          standard.assert(image.msf_gif\msf_gif_begin(@state 2 2))
          standard.assert(image.msf_gif\msf_gif_frame(@state @pixels[0] 10 16 8))
          result :image.msf_gif\MsfGifResult image.msf_gif\msf_gif_end(@state)
          standard.assert(result\data != 0 && result\dataSize > 0)
          int:
              width := 0
              height := 0
              channels := 0
          rgb :@uchar image.stb\stbi_load_from_memory(result\data result\dataSize @width @height @channels 3)
          standard.assert(rgb != 0 && width = 2 && height = 2)
          i :int 0
          while: i < 4
              standard.assert(rgb[3 * i] >= 248 && rgb[3 * i + 1] <= 7 && rgb[3 * i + 2] <= 7)
              i += 1
          image.stb\stbi_image_free(rgb)
          image.msf_gif\msf_gif_free(result)
          standard.puts("GIF memory encode: 2x2 red, delay = 10 cs")
          return: 0
  ```

  Читатель восстанавливает красный кадр нужного размера. Освободим GIF-буфер специальной функцией msf_gif_free.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_msf_gif_memory.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_msf_gif_memory.lm3&lang=ru&ref=main#line-1)

- [`image.msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L69939)

  TO-FILE FUNCTIONS Эти function эквивалентны приведенным выше, но они записывают результаты в файл постепенно, вместо создания buffer в memory. Это может привести к снижению использования memory при сохранении больших изображений GIF, поскольку использование memory ограничено только размером одного frame и не зависит от количества frame. В настоящее время нет причин использовать их, если только вы не находитесь на платформе с ограниченным объемом memory.

  **Форма вызова [`msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L69939):**

  ```lm2
  image.msf_gif\msf_gif_begin_to_file(input_handle input_width input_height input_func input_filePointer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TO-FILE FUNCTIONS Эти function эквивалентны приведенным выше, но они записывают результаты в файл постепенно, вместо создания buffer в memory. Это может привести к снижению использования memory при сохранении больших изображений GIF, поскольку использование memory ограничено только размером одного frame и не зависит от количества frame. В настоящее время нет причин использовать их, если только вы не находитесь на платформе с ограниченным объемом memory.

  Если вы сомневаетесь в том, какой API использовать, сейчас вам следует использовать обычные (не файловые) function, описанные выше.

  Для удобства подпись MsfGifFileWriteFunc соответствует fwrite, поэтому вы можете использовать файл C API следующим образом: FILE * fp = fopen("MyGif.gif", "wb"); msf_gif_begin_to_file(&handle, width, height, (MsfGifFileWriteFunc) fwrite, (void *) fp); msf_gif_frame_to_file(...) msf_gif_end_to_file(&ручка); fзакрыть (фп); Если вы используете собственную function записи файла, вы должны позаботиться о том, чтобы возвращать те же значения, которые возвращает fwrite(). Обратите внимание, что все три function потенциально будут записывать данные в файл.

  </details>

  **Реализация в заголовке:** [msf_gif.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-667) · [LMX adapter: image.lm2:69923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69923)

  Источник: [msf_gif.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-162) · [LMX adapter: image.lm2:69923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69923) · [msf_gif.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-176) · [LMX adapter: image.lm2:69923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69923)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_e2465970a924a42c).

  <a id="reading-method-capi_e2465970a924a42c"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L69986)

  **Результат:** Блок memory, содержащий данные файла gif или NULL в случае ошибки.
  Вы несете ответственность за его освобождение через `msf_gif_free()`.

  **Форма вызова [`msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L69986):**

  ```lm2
  image.msf_gif\msf_gif_end(input_handle)
  ```

  <a id="worked-capi_e362bf5394bf3291"></a>
  **Пример на LMX · `msf_gif_end`**

  Соберём входные данные для `msf_gif_end` в одном описании метода.

  ```lm2
  ReadMsfGifEnd:
      handle :@image.msf_gif\MsfGifState
      return: image.msf_gif\MsfGifResult
      run:
          return: image.msf_gif\msf_gif_end(handle)
  ```

  При вызове `run` получим значение типа `MsfGifResult`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [msf_gif.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-634) · [LMX adapter: image.lm2:69979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69979)

  Источник: [msf_gif.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-140) · [LMX adapter: image.lm2:69979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69979) · [msf_gif.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-144) · [LMX adapter: image.lm2:69979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69979)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_e362bf5394bf3291).

  <a id="reading-method-capi_e362bf5394bf3291"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L69995)

  **Форма вызова [`msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L69995):**

  ```lm2
  image.msf_gif\msf_gif_end_to_file(input_handle)
  ```

  **Реализация в заголовке:** [msf_gif.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-684) · [LMX adapter: image.lm2:69990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69990)

  Источник: [msf_gif.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-178) · [LMX adapter: image.lm2:69990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69990) · [msf_gif.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-178) · [LMX adapter: image.lm2:69990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69990)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_bfd93ef75c1c7915).

  <a id="reading-method-capi_bfd93ef75c1c7915"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L69965)

  **Результат:** Ненулевое значение в случае успеха, 0 в случае ошибки.

  **Форма вызова [`msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L69965):**

  ```lm2
  image.msf_gif\msf_gif_frame(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
  ```

  **Реализация в заголовке:** [msf_gif.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-607) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69944)

  Источник: [msf_gif.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-121) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69944) · [msf_gif.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-138) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69944)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_3ceab790ef2a7849).

  <a id="reading-method-capi_3ceab790ef2a7849"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L69974)

  **Форма вызова [`msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L69974):**

  ```lm2
  image.msf_gif\msf_gif_frame_to_file(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
  ```

  **Реализация в заголовке:** [msf_gif.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-673) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69944)

  Источник: [msf_gif.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-177) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69944) · [msf_gif.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-177) · [LMX adapter: image.lm2:69944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69944)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_9736a133ad7c4c13).

  <a id="reading-method-capi_9736a133ad7c4c13"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L69904)

  **Форма вызова [`msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L69904):**

  ```lm2
  image.msf_gif\msf_gif_free(input_result)
  ```

  **Реализация в заголовке:** [msf_gif.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-659) · [LMX adapter: image.lm2:69900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69900)

  Источник: [msf_gif.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-146) · [LMX adapter: image.lm2:69900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69900) · [msf_gif.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-149) · [LMX adapter: image.lm2:69900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69900)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_5cc2ad6823eafb44).

  <a id="reading-method-capi_5cc2ad6823eafb44"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="example-capi_004a3b6330597532"></a>
#### Пример на LMX · `jo_gif_start`

Передадим имя нового файла GIF строкой C. Создадим изображение 16 × 16 с палитрой из 32 цветов. Нуль в поле повторения задаёт бесконечный цикл.

```lm2
CreateSmallGif:
    const: filename :@char
    return: image.jo_gif\jo_gif_t
    run:
        short:
            width := 16
            height := 16
            repeat := 0
        colors :int 32
        return: image.jo_gif\jo_gif_start(filename width height repeat colors)
```

Результат хранит состояние записи. Проверьте поле `fp`, затем добавьте кадр через `jo_gif_frame` и завершите файл вызовом `jo_gif_end`.

[`jo_gif_start`](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_004a3b6330597532) · [Исходные данные](../../docs/core_catalog/bindings/media_jo_gif.help.lm2#L76) · [Проверка вызова](../../docs/core_catalog/bindings/media_jo_gif.help.lm2#L115)

**Практические примеры**

- [Записать кадр GIF с локальной палитрой](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#scenario-more_systems_jo_gif_file)

<a id="example-capi_a98b7ab22c3a203c"></a>
#### Пример на LMX · `msf_gif_begin`

Начнём запись анимации GIF размером 16 × 16. Подготовим новую структуру кодировщика, заполнив её нулями.

```lm2
StartAnimation:
    encoder :@image.msf_gif\MsfGifState
    return: int
    run:
        int:
            width := 16, height := 16
        return: image.msf_gif\msf_gif_begin(encoder width height)
```

Результат 1 разрешает добавлять кадры. Завершите запись через `msf_gif_end`, а после использования освободите полученный буфер через `msf_gif_free`.

[`msf_gif_begin`](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_a98b7ab22c3a203c) · [Исходные данные](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2#L64) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2#L96)

**Практические примеры**

- [Собрать GIF в памяти и прочитать его кадр](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#scenario-more_systems_msf_gif_memory)

<a id="family-animation-data"></a>
### Память анимационных данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `webp_data`, `src`, `dst` | Описание массива байтов WebP; src читается при копировании, dst получает собственную копию. Clear освобождает данные выбранного описания. |

- [`image.WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L68112)

  Очищает содержимое object 'webp_data' путем вызова WebPFree(). Не освобождает сам object.

  **Фрагмент исходного примера:**

  ```c

  void ExUtilDeleteCommandLineArguments(CommandLineArguments* const args) {
    if (args != NULL) {
      if (args->own_argv) {
        WebPFree((void*)args->argv);
        WebPDataClear(&args->argv_data);
      }
      ResetCommandLineArguments(0, NULL, args);
    }
  }

  #define MAX_ARGC 16384
  int ExUtilInitCommandLineArguments(int argc, const char* argv[],
  ```

  Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L68112):**

  ```lm2
  image.libwebp\WebPDataClear(input_webp_data)
  ```

  **Реализация в заголовке:** [mux_types.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-74) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68107)

  Источник: [mux_types.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-72) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68107) · [mux_types.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-74) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68107)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_33279b1754e93e04).

  <a id="reading-method-capi_33279b1754e93e04"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L67516)

  Выделяет необходимое пространство для 'dst' и копирует содержимое 'src'. Возвращает true в случае успеха.

  **Форма вызова [`WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L67516):**

  ```lm2
  image.libwebp\WebPDataCopy(input_src input_dst)
  ```

  **Реализация в заголовке:** [mux_types.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-83) · [LMX adapter: image.lm2:67508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67508)

  Источник: [mux_types.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-81) · [LMX adapter: image.lm2:67508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67508) · [mux_types.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-83) · [LMX adapter: image.lm2:67508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67508)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7144bfcf73b1bf73).

  <a id="reading-method-capi_7144bfcf73b1bf73"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L68118)

  Инициализирует содержимое object 'webp_data' значениями по умолчанию.

  **Фрагмент исходного примера:**

  ```c
                                        CommandLineArguments* const args) {
    assert(args != NULL);
    args->argc = argc;
    args->argv = argv;
    args->own_argv = 0;
    WebPDataInit(&args->argv_data);
  }

  void ExUtilDeleteCommandLineArguments(CommandLineArguments* const args) {
    if (args != NULL) {
      if (args->own_argv) {
        WebPFree((void*)args->argv);
        WebPDataClear(&args->argv_data);
  ```

  Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L68118):**

  ```lm2
  image.libwebp\WebPDataInit(input_webp_data)
  ```

  <a id="worked-capi_ed404817c844e0d8"></a>
  **Пример на LMX · `WebPDataInit`**

  Вызовем `WebPDataInit` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image.libwebp\WebPDataInit(webp_data)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [mux_types.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-66) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68107)

  Источник: [mux_types.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-65) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68107) · [mux_types.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-66) · [LMX adapter: image.lm2:68107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68107)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_ed404817c844e0d8).

  <a id="reading-method-capi_ed404817c844e0d8"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="family-animation-container"></a>
### Кадры и части контейнера WebP

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | WebPMuxCreateInternal получает входной bitstream, флаг копирования данных и версию ABI. У WebPNewInternal единственный arg1 — версия ABI. |
| `mux` | Действующее состояние анимации, декодера или контейнера. |
| `width`, `height` | Ширина и высота в пикселях. Для преобразования отдельно задаются размеры входного и выходного изображения. |
| `bitstream`, `chunk_data`, `assembled_data` | Входные/выходные данные контейнера либо пиксели кадра; pitchInBytes задаёт шаг строки пикселей. |
| `frame`, `nth`, `fourcc`, `id`, `num_elements` | Номер кадра/части, идентификатор части и место для её описания или количества. |
| `params`, `flags`, `copy_data` | Палитра, формат пикселей, настройки качества/контейнера и способ владения копируемыми данными. |

- [`image.WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L67972)

  ------------------------------------------------------------------------------

  **Фрагмент исходного примера:**

  ```c
    PrintHelp();
    DeleteConfig(config);
    LOCAL_FREE((W_CHAR** const)unicode_argv);
    exit(0);
  } else if (!strcmp(argv[i], "-version")) {
    const int version = WebPGetMuxVersion();
    printf("%d.%d.%d\n",
           (version >> 16) & 0xff, (version >> 8) & 0xff, version & 0xff);
    DeleteConfig(config);
    LOCAL_FREE((W_CHAR** const)unicode_argv);
    exit(0);
  } else if (!strcmp(argv[i], "--")) {
    if (i < argc - 1) {
  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L67972):**

  ```lm2
  image.libwebp\WebPGetMuxVersion()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает номер версии библиотеки мультиплексирования, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной версии/версии. Например: v2.5.7 — 0x020507.

  </details>

  **Реализация C:** [muxinternal.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxinternal.c&lang=ru#line-45)

  Источник: [mux.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-98) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67940) · [mux.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-102) · [LMX adapter: image.lm2:67940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67940)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_876e6ad063c417b6).

  <a id="reading-method-capi_876e6ad063c417b6"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L67106)

  Собирает все фрагменты в format WebP RIFF и возвращает в format 'assembled_data'. Эта function также проверяет object мультиплексора. Примечание. Содержимое 'assembled_data' будет проигнорировано и перезаписано. Кроме того, содержимое 'assembled_data' выделяется с помощью WebPMalloc() и не принадлежит object 'mux'. Он должен быть освобожден вызывающей стороной путем вызова WebPDataClear(). Всегда безопасно вызывать WebPDataClear() по возвращении, даже в случае ошибки. parameter: mux - object (вход/выход), фрагменты которого должны быть собраны. assembled_data - (out) assembled данные WebP.

  **Результат:** WEBP_MUX_BAD_DATA — если object мультиплексирования недействителен.
  WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или assembled_data — ошибка распределения memory NULL.
  WEBP_MUX_MEMORY_ERROR - on.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c
  }

  static int WriteWebP(WebPMux* const mux, const char* filename) {
    int ok;
    WebPData webp_data;
    const WebPMuxError err = WebPMuxAssemble(mux, &webp_data);
    if (err != WEBP_MUX_OK) {
      fprintf(stderr, "Error (%s) assembling the WebP file.\n", ErrorString(err));
      return 0;
    }
    ok = WriteData(filename, &webp_data);
    WebPDataClear(&webp_data);
    return ok;
  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L67106):**

  ```lm2
  image.libwebp\WebPMuxAssemble(input_mux input_assembled_data)
  ```

  **Реализация C:** [muxedit.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-610)

  Источник: [mux.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-386) · [LMX adapter: image.lm2:67093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67093) · [mux.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-401) · [LMX adapter: image.lm2:67093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67093)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_92cd8b0256c94397).

  <a id="reading-method-capi_92cd8b0256c94397"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L67471)

  Создает object мультиплексирования из необработанных данных, заданных в format WebP RIFF. parameter: битовый поток - (in) данные битового потока в format WebP RIFF copy_data - (in) value 1 указывает, что данные WILL копируются в object мультиплексора, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать в течение всего времени существования object мультиплексирования.

  **Результат:** pointer на object мультиплексирования, созданный на основе заданных данных — в случае успеха.
  NULL — В случае неверных данных или ошибки memory.

  **Фрагмент исходного примера:**

  ```c

  static int CreateMux(const char* const filename, WebPMux** mux) {
    WebPData bitstream;
    assert(mux != NULL);
    if (!ExUtilReadFileToWebPData(filename, &bitstream)) return 0;
    *mux = WebPMuxCreate(&bitstream, 1);
    WebPDataClear(&bitstream);
    if (*mux != NULL) return 1;
    WFPRINTF(stderr, "Failed to create mux object from file %s.\n",
             (const W_CHAR*)filename);
    return 0;
  }

  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L67471):**

  ```lm2
  image.libwebp\WebPMuxCreate(input_bitstream input_copy_data)
  ```

  **Реализация в заголовке:** [mux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-140) · [LMX adapter: image.lm2:67458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67458)

  Источник: [mux.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-130) · [LMX adapter: image.lm2:67458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67458) · [mux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-140) · [LMX adapter: image.lm2:67458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67458)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_4e495e7a65bdb14b).

  <a id="reading-method-capi_4e495e7a65bdb14b"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L67486)

  ------------------------------------------------------------------------------ Создайте мультиплексный object из данных WebP-RIFF.

  **Форма вызова [`WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L67486):**

  ```lm2
  image.libwebp\WebPMuxCreateInternal(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [muxread.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-187)

  Источник: [muxread.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-184) · [mux.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-127) · [LMX adapter: image.lm2:67476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67476)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c67f2c99f5ae8dc2).

  <a id="reading-method-capi_c67f2c99f5ae8dc2"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L68241)

  Удаляет object мультиплексирования. parameter: mux - object (вход/выход), который необходимо удалить.

  **Фрагмент исходного примера:**

  ```c
      }
    }

   End:
    if (!ok) {
      WebPMuxDelete(new_mux);
      new_mux = NULL;
    }
    return new_mux;
  }

  static int ParseFrameArgs(const char* args, WebPMuxFrameInfo* const info) {
    int dispose_method, unused;
  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L68241):**

  ```lm2
  image.libwebp\WebPMuxDelete(input_mux)
  ```

  **Реализация C:** [muxedit.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-65)

  Источник: [mux.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-118) · [LMX adapter: image.lm2:68236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68236) · [mux.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-121) · [LMX adapter: image.lm2:68236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68236)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_4ae08005508cae8b).

  <a id="reading-method-capi_4ae08005508cae8b"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L67051)

  Удаляет чанк с заданным 'fourcc' из object мультиплексирования. parameter: mux - object (входной/выходной), из которого необходимо удалить чанк fourcc - (in) array символов, содержащий Fourcc чанка; например, "ICCP", "XMP ", "EXIF" и т. д.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если mux или fourcc равен NULL или fourcc соответствует фрагменту изображения.
  WEBP_MUX_NOT_FOUND — если мультиплексор не содержит чанка с заданным fourcc.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c
  case ACTION_STRIP: {
    ok = CreateMux(config->input, &mux);
    if (!ok) goto Err2;
    if (config->type == FEATURE_ICCP || config->type == FEATURE_EXIF ||
        config->type == FEATURE_XMP) {
      err = WebPMuxDeleteChunk(mux, kFourccList[config->type]);
      if (err != WEBP_MUX_OK) {
        ERROR_GOTO3("ERROR (%s): Could not strip the %s.\n",
                    ErrorString(err), kDescriptions[config->type], Err2);
      }
    } else {
      ERROR_GOTO1("ERROR: Invalid feature for action 'strip'.\n", Err2);
      break;
  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L67051):**

  ```lm2
  image.libwebp\WebPMuxDeleteChunk(input_mux input_fourcc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------------ Удалить API(s).

  </details>

  **Реализация C:** [muxedit.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-386)

  Источник: [muxedit.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-383) · [mux.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-188) · [LMX adapter: image.lm2:67038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67038)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7b617a39a3d0712a).

  <a id="reading-method-capi_7b617a39a3d0712a"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L67180)

  Удаляет frame из object мультиплексирования. nth=0 имеет особое значение — последняя позиция. parameter: mux - object (входной/выходной), из которого должен быть удален frame nth - (in) Позиция, из которой должен быть удален frame

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор равен NULL.
  WEBP_MUX_NOT_FOUND - . Если перед удалением в object мультиплексирования меньше n-ных frame.
  WEBP_MUX_OK - об успехе.

  **Форма вызова [`WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L67180):**

  ```lm2
  image.libwebp\WebPMuxDeleteFrame(input_mux input_nth)
  ```

  **Реализация C:** [muxedit.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-391)

  Источник: [mux.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-275) · [LMX adapter: image.lm2:67169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67169) · [mux.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-285) · [LMX adapter: image.lm2:67169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67169)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b1f340c9d7d08b34).

  <a id="reading-method-capi_b1f340c9d7d08b34"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L67761)

  Получает parameter анимации из object мультиплексирования. parameter: mux — object (in), из которого извлекаются parameter анимации. params — parameter анимации (out), извлеченные из фрагмента ANIM.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или параметры равны NULL.
  WEBP_MUX_NOT_FOUND - , если чанк ANIM отсутствует в object мультиплексирования.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c
  const WebPChunkId id = WEBP_CHUNK_ANMF;
  const char* const type_str = "frame";
  int nFrames;

  WebPMuxAnimParams params;
  err = WebPMuxGetAnimationParams(mux, &params);
  assert(err == WEBP_MUX_OK);
  printf("Background color : 0x%.8X  Loop Count : %d\n",
         params.bgcolor, params.loop_count);

  err = WebPMuxNumChunks(mux, id, &nFrames);
  assert(err == WEBP_MUX_OK);

  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L67761):**

  ```lm2
  image.libwebp\WebPMuxGetAnimationParams(input_mux input_params)
  ```

  **Реализация C:** [muxread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-515)

  Источник: [mux.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-312) · [LMX adapter: image.lm2:67750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67750) · [mux.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-320) · [LMX adapter: image.lm2:67750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67750)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_0d295b5817b0c8a5).

  <a id="reading-method-capi_0d295b5817b0c8a5"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L67779)

  Получает размер холста из object мультиплексирования. Примечание. Этот method предполагает, что чанк VP8X, если он присутствует, обновлен. То есть object мультиплексора не изменялся с момента последнего вызова WebPMuxAssemble() или WebPMuxCreate(). parameter: mux — object (in), из которого нужно получить размер холста, ширина — ширина холста (out), высота — высота холста (out).

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор, ширина или высота равны NULL.
  WEBP_MUX_BAD_DATA - , если фрагмент VP8X/VP8/VP8L  или размер холста недействителен.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c

  static WebPMuxError DisplayInfo(const WebPMux* mux) {
    int width, height;
    uint32_t flag;

    WebPMuxError err = WebPMuxGetCanvasSize(mux, &width, &height);
    assert(err == WEBP_MUX_OK);  // As WebPMuxCreate() was successful earlier.
    printf("Canvas size: %d x %d\n", width, height);

    err = WebPMuxGetFeatures(mux, &flag);
    RETURN_IF_ERROR("Failed to retrieve features\n");

    if (flag == 0) {
  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L67779):**

  ```lm2
  image.libwebp\WebPMuxGetCanvasSize(input_mux input_width input_height)
  ```

  **Реализация C:** [muxread.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-374)

  Источник: [mux.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-344) · [LMX adapter: image.lm2:67766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67766) · [mux.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-356) · [LMX adapter: image.lm2:67766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67766)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_2e8cb8d63b3f2d90).

  <a id="reading-method-capi_2e8cb8d63b3f2d90"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67745)

  Получает ссылку на данные фрагмента с идентификатором 'fourcc' в object mux. Вызывающий код НЕ должен освобождать возвращённые данные. parameter: mux — (in) object, из которого извлекаются данные фрагмента; fourcc — (in) array символов с кодом fourcc фрагмента, например "ICCP", "XMP ", "EXIF"; chunk_data — (out) возвращаемые данные фрагмента.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если mux, fourcc или chunk_data — это NULL или если fourcc соответствует фрагменту изображения.
  WEBP_MUX_NOT_FOUND — если мультиплексор не содержит чанка с заданным идентификатором.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c
    }
  }

  if (flag & ICCP_FLAG) {
    WebPData icc_profile;
    err = WebPMuxGetChunk(mux, "ICCP", &icc_profile);
    assert(err == WEBP_MUX_OK);
    printf("Size of the ICC profile data: %d\n", (int)icc_profile.size);
  }

  if (flag & EXIF_FLAG) {
    WebPData exif;
    err = WebPMuxGetChunk(mux, "EXIF", &exif);
  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67745):**

  ```lm2
  image.libwebp\WebPMuxGetChunk(input_mux input_fourcc input_chunk_data)
  ```

  **Реализация C:** [muxread.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-437)

  Источник: [mux.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-173) · [LMX adapter: image.lm2:67729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67729) · [mux.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-185) · [LMX adapter: image.lm2:67729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67729)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_52e3cd93051553c8).

  <a id="reading-method-capi_52e3cd93051553c8"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L67798)

  Получает flag функций из object мультиплексирования. Примечание. Этот method предполагает, что чанк VP8X, если он присутствует, обновлен. То есть object мультиплексора не изменялся с момента последнего вызова WebPMuxAssemble() или WebPMuxCreate(). parameter: mux — object (in), из которого должны быть извлечены функции, flag — (out) flag, указывающие, какие функции присутствуют в object мультиплексирования. Это будет OR с различными значениями flag. Enum 'WebPFeatureFlags' можно использовать для проверки отдельных значений flag.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или flag имеют значение NULL.
  WEBP_MUX_BAD_DATA - , если фрагмент VP8X/VP8/VP8L  или размер холста недействителен.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c

  WebPMuxError err = WebPMuxGetCanvasSize(mux, &width, &height);
  assert(err == WEBP_MUX_OK);  // As WebPMuxCreate() was successful earlier.
  printf("Canvas size: %d x %d\n", width, height);

  err = WebPMuxGetFeatures(mux, &flag);
  RETURN_IF_ERROR("Failed to retrieve features\n");

  if (flag == 0) {
    printf("No features present.\n");
    return err;
  }

  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L67798):**

  ```lm2
  image.libwebp\WebPMuxGetFeatures(input_mux input_flags)
  ```

  **Реализация C:** [muxread.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-381)

  Источник: [mux.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-359) · [LMX adapter: image.lm2:67784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67784) · [mux.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-372) · [LMX adapter: image.lm2:67784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67784)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_8f8c59b620975263).

  <a id="reading-method-capi_8f8c59b620975263"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L67819)

  Получает n-й frame из object мультиплексирования. Содержимое «frame->bitstream» выделяется с помощью WebPMalloc() и не принадлежит object 'mux'. Он должен быть освобожден вызывающей стороной путем вызова WebPDataClear(). nth=0 имеет особое значение — последняя позиция. parameter: mux — object (in), из которого должна быть получена информация nth — index (in) frame в frame object мультиплексирования — (out) данные возвращенного frame

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или frame равен NULL.
  WEBP_MUX_NOT_FOUND - , если в object мультиплексирования меньше n-ных frame.
  WEBP_MUX_BAD_DATA — если n-й фрагмент frame в мультиплексоре недействителен.
  WEBP_MUX_MEMORY_ERROR - ошибка memory allocation.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c
  printf("No.: width height alpha x_offset y_offset ");
  printf("duration   dispose blend ");
  printf("image_size  compression\n");
  for (i = 1; i <= nFrames; i++) {
    WebPMuxFrameInfo frame;
    err = WebPMuxGetFrame(mux, i, &frame);
    if (err == WEBP_MUX_OK) {
      WebPBitstreamFeatures features;
      const VP8StatusCode status = WebPGetFeatures(
          frame.bitstream.bytes, frame.bitstream.size, &features);
      assert(status == VP8_STATUS_OK);  // Checked by WebPMuxCreate().
      (void)status;
      printf("%3d: %5d %5d %5s %8d %8d ", i, features.width,
  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L67819):**

  ```lm2
  image.libwebp\WebPMuxGetFrame(input_mux input_nth input_frame)
  ```

  **Реализация C:** [muxread.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-494)

  Источник: [mux.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-257) · [LMX adapter: image.lm2:67803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67803) · [mux.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-272) · [LMX adapter: image.lm2:67803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67803)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_546caf516e3a1cb7).

  <a id="reading-method-capi_546caf516e3a1cb7"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L67982)

  Создает пустой object мультиплексирования.

  **Результат:** pointer на вновь созданный пустой object мультиплексора.
  Или NULL в случае ошибки memory.

  **Фрагмент исходного примера:**

  ```c
    WebPDataClear(&webp_data);
    return ok;
  }

  static WebPMux* DuplicateMuxHeader(const WebPMux* const mux) {
    WebPMux* new_mux = WebPMuxNew();
    WebPMuxAnimParams p;
    WebPMuxError err;
    int i;
    int ok = 1;

    if (new_mux == NULL) return NULL;

  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L67982):**

  ```lm2
  image.libwebp\WebPMuxNew()
  ```

  **Реализация в заголовке:** [mux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-114) · [LMX adapter: image.lm2:67975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67975)

  Источник: [mux.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-110) · [LMX adapter: image.lm2:67975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67975) · [mux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-114) · [LMX adapter: image.lm2:67975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67975)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_98e2050dd796478f).

  <a id="reading-method-capi_98e2050dd796478f"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L67724)

  Получает количество фрагментов с заданным 'id' в object мультиплексирования. parameter: mux - object (in), из которого должна быть получена информация. id - идентификатор чанка (in), указывающий type чанка. num_elements - (out) Количество чанков с заданным идентификатором чанка.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор, или num_elements — NULL.
  WEBP_MUX_OK - on успешно.

  **Фрагмент исходного примера:**

  ```c
  err = WebPMuxGetAnimationParams(mux, &params);
  assert(err == WEBP_MUX_OK);
  printf("Background color : 0x%.8X  Loop Count : %d\n",
         params.bgcolor, params.loop_count);

  err = WebPMuxNumChunks(mux, id, &nFrames);
  assert(err == WEBP_MUX_OK);

  printf("Number of %ss: %d\n", type_str, nFrames);
  if (nFrames > 0) {
    int i;
    printf("No.: width height alpha x_offset y_offset ");
    printf("duration   dispose blend ");
  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L67724):**

  ```lm2
  image.libwebp\WebPMuxNumChunks(input_mux input_id input_num_elements)
  ```

  **Реализация C:** [muxread.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-553)

  Источник: [mux.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-375) · [LMX adapter: image.lm2:67711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67711) · [mux.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-383) · [LMX adapter: image.lm2:67711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67711)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_553417cff9b70485).

  <a id="reading-method-capi_553417cff9b70485"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L67164)

  Добавляет frame в конец object мультиплексирования. Примечания: (1)frame.id должен быть WEBP_CHUNK_ANMF (2) . Для установки неанимированного изображения вместо этого используйте WebPMuxSetImage(). (3) type отправляемого frame должен совпадать с type frame в мультиплексоре. (4) Поскольку WebP поддерживает только четные offset, любое нечетное offset будет привязано к четному местоположению с помощью: offset &= ~1 parameter: mux - object (входной/выходной), к которому должен быть добавлен frame frame - данные frame (in).

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или frame имеет значение NULL или если содержимое 'frame' недействительно.
  WEBP_MUX_MEMORY_ERROR - ошибка memory allocation.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c
    if (!ok) {
      WebPDataClear(&frame.bitstream);
      ERROR_GOTO1("ERROR: Could not parse frame properties.\n",
                  Err2);
    }
    err = WebPMuxPushFrame(mux, &frame, 1);
    WebPDataClear(&frame.bitstream);
    if (err != WEBP_MUX_OK) {
      ERROR_GOTO3("ERROR (%s): Could not add a frame at index %d."
                  "\n", ErrorString(err), i, Err2);
    }
    break;
  }
  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L67164):**

  ```lm2
  image.libwebp\WebPMuxPushFrame(input_mux input_frame input_copy_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавляет frame в конец object мультиплексирования. Примечания: (1)frame.id должен быть WEBP_CHUNK_ANMF (2) . Для установки неанимированного изображения вместо этого используйте WebPMuxSetImage(). (3) type отправляемого frame должен совпадать с type frame в мультиплексоре. (4) Поскольку WebP поддерживает только четные offset, любое нечетное offset будет привязано к четному местоположению с помощью: offset &= ~1 parameter: mux - object (входной/выходной), к которому должен быть добавлен frame frame - данные frame (in).

  Значение copy_data - (in)  1 указывает, что данные WILL будут скопированы в object мультиплексора, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

  </details>

  **Реализация C:** [muxedit.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-275)

  Источник: [mux.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-236) · [LMX adapter: image.lm2:67148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67148) · [mux.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-254) · [LMX adapter: image.lm2:67148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67148)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b86c576fa2d14c62).

  <a id="reading-method-capi_b86c576fa2d14c62"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L67143)

  Устанавливает parameter анимации в object мультиплексирования. Все существующие фрагменты ANIM будут удалены. parameter: mux - object (вход/выход), в котором должен быть установлен/добавлен чанк ANIM params - parameter анимации (in).

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор или параметры имеют значение NULL.
  WEBP_MUX_MEMORY_ERROR - on, ошибка memory allocation.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c

  if (new_mux == NULL) return NULL;

  err = WebPMuxGetAnimationParams(mux, &p);
  if (err == WEBP_MUX_OK) {
    err = WebPMuxSetAnimationParams(new_mux, &p);
    if (err != WEBP_MUX_OK) {
      ERROR_GOTO2("Error (%s) handling animation params.\n",
                  ErrorString(err), End);
    }
  } else {
    /* it might not be an animation. Just keep moving. */
  }
  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L67143):**

  ```lm2
  image.libwebp\WebPMuxSetAnimationParams(input_mux input_params)
  ```

  **Реализация C:** [muxedit.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-336)

  Источник: [mux.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-300) · [LMX adapter: image.lm2:67132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67132) · [mux.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-309) · [LMX adapter: image.lm2:67132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67132)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_e2f8107d9aa69ed5).

  <a id="reading-method-capi_e2f8107d9aa69ed5"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L67088)

  ------------------------------------------------------------------------------ Разные утилиты.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор NULL; или ширина или высота недействительны или выходят за пределы WEBP_MUX_OK — в случае успеха.

  **Форма вызова [`WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L67088):**

  ```lm2
  image.libwebp\WebPMuxSetCanvasSize(input_mux input_width input_height)
  ```

  <a id="worked-capi_71108fe4dc023c97"></a>
  **Пример на LMX · `WebPMuxSetCanvasSize`**

  Соберём входные данные для `WebPMuxSetCanvasSize` в одном описании метода.

  ```lm2
  ReadWebPMuxSetCanvasSize:
      mux :@image.libwebp\WebPMux
      int: width height
      return: image.libwebp\WebPMuxError
      run:
          return: image.libwebp\WebPMuxSetCanvasSize(mux width height)
  ```

  При вызове `run` получим значение типа `WebPMuxError`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Устанавливает размер холста для object мультиплексирования. Ширину и высоту можно указать явно или оставить равными нулю (0, 0).
  * . Когда ширина и высота указаны явно, эта граница frame применяется во время последующих вызовов WebPMuxAssemble(), и выдается сообщение об ошибке, если какой-либо анимированный frame не полностью помещается в холст.
  * Если не указано (0, 0), ), построенный холст получит границы frame из ограничительной рамки для всех frame после вызова WebPMuxAssemble().
  parameter:
  Mux - object (in), для которого должен быть установлен размер холста width - ширина холста (in) высота - высота холста (in)

  </details>

  **Реализация C:** [muxedit.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-357)

  Источник: [mux.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-323) · [LMX adapter: image.lm2:67077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67077) · [mux.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-341) · [LMX adapter: image.lm2:67077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67077)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_71108fe4dc023c97).

  <a id="reading-method-capi_71108fe4dc023c97"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L67072)

  ------------------------------------------------------------------------------ Фрагменты, не являющиеся изображениями.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если mux, fourcc или chunk_data — это NULL или если fourcc соответствует фрагменту изображения.
  WEBP_MUX_MEMORY_ERROR - ошибка memory allocation.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c

  for (i = 1; i <= 3; ++i) {
    WebPData metadata;
    err = WebPMuxGetChunk(mux, kFourccList[i], &metadata);
    if (err == WEBP_MUX_OK && metadata.size > 0) {
      err = WebPMuxSetChunk(new_mux, kFourccList[i], &metadata, 1);
      if (err != WEBP_MUX_OK) {
        ERROR_GOTO1("Error transferring metadata in DuplicateMuxHeader().",
                    End);
      }
    }
  }

  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L67072):**

  ```lm2
  image.libwebp\WebPMuxSetChunk(input_mux input_fourcc input_chunk_data input_copy_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Через API фрагментов следует управлять только фрагментами, не связанными с изображениями.
  (Часки, связанные с изображением: "ANMF", "VP8 ", "VP8L"  и "ALPH").
  Чтобы добавлять, получать и удалять изображения, используйте WebPMuxSetImage(), WebPMuxPushFrame(), WebPMuxGetFrame() и WebPMuxDeleteFrame().

  Добавляет чанк с идентификатором 'fourcc' и данными 'chunk_data' в object мультиплексирования.
  Любой существующий фрагмент(ы) с таким же идентификатором будет удален.
  parameter:
  mux - object (вход/выход), к которому должен быть добавлен фрагмент
  fourcc - (in) array символов, содержащий fourcc данного фрагмента; например, "ICCP", "XMP ", "EXIF" и т. д.
  chunk_data - (in)  — данные фрагмента, которые необходимо добавить. copy_data - (in) Значение 1 указывает, что данные WILL будут скопированы в object мультиплексирования, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

  ------------------------------------------------------------------------------ Установите API(s).

  </details>

  **Реализация C:** [muxedit.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-189)

  Источник: [muxedit.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-186) · [mux.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-145) · [LMX adapter: image.lm2:67056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67056)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_55e09cd02e043d3a).

  <a id="reading-method-capi_55e09cd02e043d3a"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L67127)

  Задаёт изображение без анимации в mux object.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор — NULL или битовый поток — NULL.
  WEBP_MUX_MEMORY_ERROR - on, ошибка memory allocation.
  WEBP_MUX_OK - об успехе.

  **Фрагмент исходного примера:**

  ```c
  if (mux_single == NULL) {
    err = WEBP_MUX_MEMORY_ERROR;
    ERROR_GOTO2("ERROR (%s): Could not allocate a mux object.\n",
                ErrorString(err), ErrGet);
  }
  err = WebPMuxSetImage(mux_single, &info.bitstream, 1);
  if (err != WEBP_MUX_OK) {
    ERROR_GOTO2("ERROR (%s): Could not create single image mux object.\n",
                ErrorString(err), ErrGet);
  }

  ok = WriteWebP(mux_single, config->output);

  ```

  Укажите изображения WebP и имена выходных файлов в аргументах команды. Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L67127):**

  ```lm2
  image.libwebp\WebPMuxSetImage(input_mux input_bitstream input_copy_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Задаёт изображение без анимации в mux object.

  Примечание: все существующие изображения, включая frames, будут удалены. Parameters: mux - (in/out) object, в котором нужно задать изображение; bitstream - (in) может быть raw VP8/VP8L bitstream либо WebP-файлом с одним изображением без анимации; copy_data - (in) значение 1 означает обязательное копирование данных (WILL) в mux object, а значение 0 — отсутствие копирования. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

  </details>

  **Реализация C:** [muxedit.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-244)

  Источник: [mux.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-219) · [LMX adapter: image.lm2:67111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67111) · [mux.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-233) · [LMX adapter: image.lm2:67111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67111)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7d7fc335f32bad84).

  <a id="reading-method-capi_7d7fc335f32bad84"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

- [`image.WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L66217)

  **Форма вызова [`WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L66217):**

  ```lm2
  image.libwebp\WebPNewInternal(input_arg1)
  ```

  **Реализация C:** [muxedit.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-37)

  Источник: [mux.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-108) · [LMX adapter: image.lm2:66212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66212) · [muxedit.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_5e113a2544a5e9d5).

  <a id="reading-method-capi_5e113a2544a5e9d5"></a>

  [По теме: Как pixels, цвет и image formats образуют цифровое изображение](../read.html?doc=html/reading/pixels.ru.md&lang=ru)

<a id="family-animation-frame"></a>
### Рисование прямоугольной рамки

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `oc` | Холст назначения. |
| `x`, `y`, `w`, `h` | Левый верхний угол рамки, её ширина и высота в пикселях. |
| `color` | Упакованный цвет рамки. |
| `thiccness` | Толщина рамки в пикселях. |

- [`image.olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L70365)

  **Форма вызова [`olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L70365):**

  ```lm2
  image.olive\olivec_frame(input_oc input_x input_y input_w input_h input_thiccness input_color)
  ```

  <a id="worked-capi_e48062f17698344a"></a>
  **Пример на LMX · `olivec_frame`**

  Посчитаем вызовы `olivec_frame` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image.olive\olivec_frame(oc x y w h thiccness color)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [olive.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-574)

  Источник: [olive.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-421) · [olive.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-421)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_e48062f17698344a).

  <a id="reading-method-capi_e48062f17698344a"></a>

  [По теме: Как rasterization превращает линии и фигуры в pixels](../read.html?doc=html/reading/raster-vector.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
