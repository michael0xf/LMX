# Кадры и анимация

Кадры и анимация — библиотеки gifdec, jo_gif, LibNSGIF, libwebp, msf_gif и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gifdec | [Справка](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2579) | Декодирование кадров GIF и композиция RGB-изображений с использованием действующего декодера и его текущей палитры. |
| msf_gif | [Справка](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L71723) | Кодирование кадров анимированного GIF в буферы с явным освобождением кодера и результата. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L71975) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| jo_gif | [Справка](../../docs/core_catalog/bindings/media_jo_gif.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L65800) | Запись изображений и анимации в GIF. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67461) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSGIF | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L66053) | Сканирование и декодирование анимированного GIF с различением общей палитры и палитр отдельных кадров. |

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

- [`image\WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L70176)

  Анализирует полный файл WebP, заданный 'data'. Для отдельных изображений может отсутствовать только заголовок файла WebP или заголовок файла и заголовок фрагмента. Возвращает object WebPDemuxer при успешном анализе, в противном случае — NULL.

  **Форма вызова [`WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L70176):**

  ```lm2
  image\libwebp\WebPDemux(input_data)
  ```

  **Реализация в заголовке:** [demux.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-97) · [Адаптер LMX: image.lm2:70169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70169)

  Источник: [demux.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-94) · [Адаптер LMX: image.lm2:70169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70169) · [demux.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-97) · [Адаптер LMX: image.lm2:70169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70169)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3204c87f4198c840).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L69999)

  Освобождает memory, связанную с 'dmux'.

  **Форма вызова [`WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L69999):**

  ```lm2
  image\libwebp\WebPDemuxDelete(input_dmux)
  ```

  **Реализация C:** [demux.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-767)

  Источник: [demux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:69994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69994) · [demux.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-115) · [Адаптер LMX: image.lm2:69994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69994)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_fdd599e080b05f82).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L69429)

  Извлекает instance 'chunk_number' чанка с идентификатором 'fourcc' из 'dmux'. 'fourcc'  — array символов, содержащего Fourcc возвращаемого чанка, например "ICCP", "XMP ", "EXIF", etc. Установка 'chunk_number' равным 0 вернет последний фрагмент в наборе. Возвращает true, если чанк найден, и false в противном случае. Доступ к payload фрагмента изображения осуществляется через WebPDemuxGetFrame() и связанные function. Вызовите WebPDemuxReleaseChunkIterator(), когда использование iterator будет завершено. примечание: 'dmux' должен сохраняться на протяжении всего lifetime iterator.

  **Форма вызова [`WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L69429):**

  ```lm2
  image\libwebp\WebPDemuxGetChunk(input_dmux input_fourcc input_chunk_number input_iter)
  ```

  **Реализация C:** [demux.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-947)

  Источник: [demux.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-199) · [Адаптер LMX: image.lm2:69414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69414) · [demux.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-208) · [Адаптер LMX: image.lm2:69414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69414)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b6c544d4c0221619).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L69447)

  Извлекает frame 'frame_number' из 'dmux'. 'iter->fragment' указывает на frame при возврате из этой function. Установка 'frame_number' равным 0 вернет последний frame изображения. Возвращает false, если 'dmux' равен NULL или frame 'frame_number' отсутствует. Вызовите WebPDemuxReleaseIterator() после завершения использования iterator. примечание: 'dmux' должен сохраняться в течение всего срока службы 'iter'.

  **Форма вызова [`WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L69447):**

  ```lm2
  image\libwebp\WebPDemuxGetFrame(input_dmux input_frame_number input_iter)
  ```

  **Реализация C:** [demux.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-875)

  Источник: [demux.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:69434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69434) · [demux.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-170) · [Адаптер LMX: image.lm2:69434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69434)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_91749a3286fe859c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L69409)

  Получите значение 'feature' из 'dmux'. примечание: значения действительны только в том случае, если использовался WebPDemux() или WebPDemuxPartial() вернул состояние > WEBP_DEMUX_PARSING_HEADER. Если 'feature' — WEBP_FF_FORMAT_FLAGS, возвращаемое значение представляет собой побитовую комбинацию значений WebPFeatureFlags. Если 'feature' — WEBP_FF_LOOP_COUNT, WEBP_FF_BACKGROUND_COLOR, , возвращаемое значение имеет смысл только в том случае, если битовый поток анимирован.

  **Форма вызова [`WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L69409):**

  ```lm2
  image\libwebp\WebPDemuxGetI(input_dmux input_feature)
  ```

  **Реализация C:** [demux.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-787)

  Источник: [demux.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:69397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69397) · [demux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-140) · [Адаптер LMX: image.lm2:69397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69397)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_299a4f1be02a42b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L69327)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L69327):**

  ```lm2
  image\libwebp\WebPDemuxInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [demux.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-708)

  Источник: [demux.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-90) · [Адаптер LMX: image.lm2:69315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69315) · [demux.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-91) · [Адаптер LMX: image.lm2:69315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69315)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7d7641b573db065d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L69898)

  Устанавливает 'iter->chunk' так, чтобы он указывал на следующий ('iter->chunk_num' + 1) или предыдущий ('iter->chunk_num' - 1) чанк. Эти function не зацикливаются. Возвращает true в случае успеха и false в противном случае.

  **Форма вызова [`WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L69898):**

  ```lm2
  image\libwebp\WebPDemuxNextChunk(input_iter)
  ```

  **Реализация C:** [demux.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-957)

  Источник: [demux.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-213) · [Адаптер LMX: image.lm2:69891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69891) · [demux.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-216) · [Адаптер LMX: image.lm2:69891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69891)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_10a1fda2e3ec0ba4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L70022)

  Устанавливает 'iter->fragment' так, чтобы он указывал на следующий ('iter->frame_num' + 1) или предыдущий ('iter->frame_num' - 1) frame. Эти function не зацикливаются. Возвращает true в случае успеха и false в противном случае.

  **Форма вызова [`WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L70022):**

  ```lm2
  image\libwebp\WebPDemuxNextFrame(input_iter)
  ```

  **Реализация C:** [demux.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-883)

  Источник: [demux.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-173) · [Адаптер LMX: image.lm2:70015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70015) · [demux.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:70015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70015)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_5524db8ae23c92ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L69357)

  Анализирует возможно неполный файл WebP, заданный 'data'. Если 'state' не NULL, он будет установлен для указания состояния демультиплексора. Возвращает NULL в случае ошибки или если данных недостаточно для начала анализа; и object WebPDemuxer при успешном анализе. Обратите внимание, что WebPDemuxer сохраняет внутренние pointer на сегмент memory 'data'. Если эти данные нестабильны, object демультиплексора следует удалить (путем вызова WebPDemuxDelete()) и повторного вызова WebPDemuxPartial() для новых данных. Обычно это недорогая операция.

  **Форма вызова [`WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L69357):**

  ```lm2
  image\libwebp\WebPDemuxPartial(input_data input_state)
  ```

  **Реализация в заголовке:** [demux.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-109) · [Адаптер LMX: image.lm2:69345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69345)

  Источник: [demux.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-101) · [Адаптер LMX: image.lm2:69345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69345) · [demux.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-109) · [Адаптер LMX: image.lm2:69345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69345)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_8fd0075f38566ecf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L69903)

  **Форма вызова [`WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L69903):**

  ```lm2
  image\libwebp\WebPDemuxPrevChunk(input_iter)
  ```

  **Реализация C:** [demux.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-966)

  Источник: [demux.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-217) · [Адаптер LMX: image.lm2:69891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69891)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_698356ffdf68dc4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L70027)

  **Форма вызова [`WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L70027):**

  ```lm2
  image\libwebp\WebPDemuxPrevFrame(input_iter)
  ```

  **Реализация C:** [demux.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-888)

  Источник: [demux.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:70015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70015)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_76f0738567f8ad79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L69913)

  Освобождает всю memory, связанную с 'iter'. Должен быть вызван перед уничтожением связанного WebPDemuxer с помощью WebPDemuxDelete().

  **Форма вызова [`WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L69913):**

  ```lm2
  image\libwebp\WebPDemuxReleaseChunkIterator(input_iter)
  ```

  **Реализация C:** [demux.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-975)

  Источник: [demux.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-219) · [Адаптер LMX: image.lm2:69907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69907) · [demux.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-222) · [Адаптер LMX: image.lm2:69907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69907)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_20a1b105fc736cfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L70037)

  Освобождает всю memory, связанную с 'iter'. Должен вызываться перед любыми последующими вызовами WebPDemuxGetChunk() на том же итере. Кроме того, его необходимо вызывать перед уничтожением связанного WebPDemuxer с помощью WebPDemuxDelete().

  **Форма вызова [`WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L70037):**

  ```lm2
  image\libwebp\WebPDemuxReleaseIterator(input_iter)
  ```

  **Реализация C:** [demux.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-894)

  Источник: [demux.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-179) · [Адаптер LMX: image.lm2:70031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70031) · [demux.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-183) · [Адаптер LMX: image.lm2:70031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70031)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_ad8121c5f1924fc7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L69783)

  ------------------------------------------------------------------------------

  **Форма вызова [`WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L69783):**

  ```lm2
  image\libwebp\WebPGetDemuxVersion()
  ```

  <a id="worked-capi_63dd141c89e87558"></a>
  **Пример на LMX · `WebPGetDemuxVersion`**

  Проверим, совпадает ли числовая версия с сохранённой в `expectedVersion`.

  ```lm2
  int:
      versionCode := image\libwebp\WebPGetDemuxVersion()
      sameVersion := versionCode = expectedVersion
  ```

  При несовпадении у нас есть оба номера версии, их можно вывести вместе.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает номер версии демультиплексной библиотеки, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной/версии. Например: v2.5.7 — 0x020507.

  </details>

  **Реализация C:** [demux.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-105)

  Источник: [demux.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-73) · [Адаптер LMX: image.lm2:69764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764) · [demux.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-77) · [Адаптер LMX: image.lm2:69764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_63dd141c89e87558).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L2641)

  **Форма вызова [`gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L2641):**

  ```lm2
  image\gifdec\gd_close_gif(input_gif)
  ```

  **Реализация C:** [gifdec.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-525)

  Источник: [gifdec.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-50) · [Адаптер LMX: image.lm2:2637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2637) · [gifdec.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-50) · [Адаптер LMX: image.lm2:2637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2637)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_4de055fe79192dc9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: gifdec.h:50 (gifdec: gd_close_gif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-50) · [Адаптер LMX: image.lm2:2637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2637)

- [`image\gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L2633)

  Вернуть 1, если получен frame; 0, если есть прицеп GIF; -1 в случае ошибки.

  **Форма вызова [`gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L2633):**

  ```lm2
  image\gifdec\gd_get_frame(input_gif)
  ```

  **Реализация C:** [gifdec.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-486)

  Источник: [gifdec.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-484) · [gifdec.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-46) · [Адаптер LMX: image.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2627)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_d4936fc32c91ea9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: gifdec.h:46 (gifdec: gd_get_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-46) · [Адаптер LMX: image.lm2:2627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2627)

- [`image\gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L2622)

  **Форма вызова [`gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L2622):**

  ```lm2
  image\gifdec\gd_is_bgcolor(input_gif input_color)
  ```

  **Реализация C:** [gifdec.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-513)

  Источник: [gifdec.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-48) · [Адаптер LMX: image.lm2:2615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2615) · [gifdec.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-48) · [Адаптер LMX: image.lm2:2615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2615)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_f3edcc8f2606fd75).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: gifdec.h:48 (gifdec: gd_is_bgcolor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-48) · [Адаптер LMX: image.lm2:2615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2615)

- [`image\gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L2610)

  **Форма вызова [`gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L2610):**

  ```lm2
  image\gifdec\gd_render_frame(input_gif input_buffer)
  ```

  **Реализация C:** [gifdec.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-506)

  Источник: [gifdec.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-47) · [Адаптер LMX: image.lm2:2604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2604) · [gifdec.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-47) · [Адаптер LMX: image.lm2:2604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2604)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_7201a249ce2ea2f3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: gifdec.h:47 (gifdec: gd_render_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-47) · [Адаптер LMX: image.lm2:2604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2604)

- [`image\gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L2646)

  **Форма вызова [`gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L2646):**

  ```lm2
  image\gifdec\gd_rewind(input_gif)
  ```

  **Реализация C:** [gifdec.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-519)

  Источник: [gifdec.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-49) · [Адаптер LMX: image.lm2:2637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2637) · [gifdec.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-49) · [Адаптер LMX: image.lm2:2637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2637)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_873df9178571cf2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: gifdec.h:49 (gifdec: gd_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.h&lang=ru#line-49) · [Адаптер LMX: image.lm2:2637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2637)

- [`image\nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L66091)

  Создайте object NSGIF.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L66091):**

  ```lm2
  image\libnsgif\nsgif_create(input_bitmap_vt input_bitmap_fmt input_gif_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1492)

  Источник: [gif.c:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1491) · [nsgif.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-251) · [Адаптер LMX: image.lm2:66080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66080)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_98e336c155c20086).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:260 (libnsgif: nsgif_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-260) · [Адаптер LMX: image.lm2:66080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66080)

- [`image\nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L66341)

  Сообщите libnsgif, что все данные gif предоставлены.

  **Форма вызова [`nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L66341):**

  ```lm2
  image\libnsgif\nsgif_data_complete(input_gif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите это после вызова `nsgif_data_scan` со всеми исходными данными GIF. Вы можете вызывать `nsgif_data_scan` несколько раз, пока это не будет вызвано, и после этого `nsgif_data_scan` вернет ошибку.

  Вы можете декодировать GIF до его вызова, однако он не сможет декодировать какие-либо усеченные данные конечного frame и не будет выполнять циклы при управлении через `nsgif_frame_prepare` (поскольку он не знает, будут ли в будущих данных предоставлены еще frame).

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1767)

  Источник: [gif.c:1766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1766) · [nsgif.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-306) · [Адаптер LMX: image.lm2:66336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66336)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_246cd58d9ad18755).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:321 (libnsgif: nsgif_data_complete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-321) · [Адаптер LMX: image.lm2:66336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66336)

- [`image\nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L66170)

  Сканируйте данные исходного изображения.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L66170):**

  ```lm2
  image\libnsgif\nsgif_data_scan(input_gif input_size input_data)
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

  Источник: [gif.c:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1611) · [nsgif.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-272) · [Адаптер LMX: image.lm2:66159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66159)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_2c56dfa10ef8b568).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:301 (libnsgif: nsgif_data_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-301) · [Адаптер LMX: image.lm2:66159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66159)

- [`image\nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L66347)

  Освободите object NSGIF.

  **Форма вызова [`nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L66347):**

  ```lm2
  image\libnsgif\nsgif_destroy(input_gif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1387)

  Источник: [gif.c:1386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1386) · [nsgif.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-265) · [Адаптер LMX: image.lm2:66336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66336)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_f91738f806f53732).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:270 (libnsgif: nsgif_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-270) · [Адаптер LMX: image.lm2:66336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66336)

- [`image\nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L66154)

  Приготовьтесь показать frame.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L66154):**

  ```lm2
  image\libnsgif\nsgif_frame_prepare(input_gif input_area input_delay_cs input_frame_new)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если это последний frame анимации с конечным количеством циклов, возвращаемый `delay_cs` будет `NSGIF_INFINITE`, что указывает на то, что frame должен отображаться вечно.

  Обратите внимание: если для этого gif-файла не был вызван `nsgif_data_complete`, анимированные GIF-файлы не будут возвращаться к началу. Вместо этого он вернет NSGIF_ERR_END_OF_DATA.

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1877)

  Источник: [gif.c:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1876) · [nsgif.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-324) · [Адаптер LMX: image.lm2:66142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66142)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_f79d51bb6df6f93e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:342 (libnsgif: nsgif_frame_prepare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:66142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66142)

- [`image\nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L66105)

  Получите информацию о GIF из object `nsgif_t`.

  **Результат:** Информация о frame gif или NULL в случае ошибки.

  **Форма вызова [`nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L66105):**

  ```lm2
  image\libnsgif\nsgif_get_frame_info(input_gif input_frame)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1994)

  Источник: [gif.c:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1993) · [nsgif.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:66096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66096)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_033b2f8e2b6ab4f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:460 (libnsgif: nsgif_get_frame_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:66096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66096)

- [`image\nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L66320)

  Получите информацию о GIF из object `nsgif_t`.

  **Результат:** Информация о gif или NULL в случае ошибки.

  **Форма вызова [`nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L66320):**

  ```lm2
  image\libnsgif\nsgif_get_info(input_gif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1988)

  Источник: [gif.c:1987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1987) · [nsgif.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:66313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66313)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_ee651b4a8b37800a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:450 (libnsgif: nsgif_get_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-450) · [Адаптер LMX: image.lm2:66313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66313)

- [`image\nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L66119)

  Получите глобальную цветовую палитру.

  **Форма вызова [`nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L66119):**

  ```lm2
  image\libnsgif\nsgif_global_palette(input_gif input_table input_entries)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если у GIF нет глобальной таблицы цветов, будет возвращена цветовая палитра по умолчанию.

  Цвета в том же format пикселей, что и `nsgif_bitmap_t`.

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2006)

  Источник: [gif.c:2005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2005) · [nsgif.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-464) · [Адаптер LMX: image.lm2:66110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66110)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_7ced7007f6340456).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:476 (libnsgif: nsgif_global_palette)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-476) · [Адаптер LMX: image.lm2:66110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66110)

- [`image\nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L66137)

  Получите локальную цветовую палитру для frame.

  **Результат:** true, если возвращается палитра, в противном случае — false.

  **Форма вызова [`nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L66137):**

  ```lm2
  image\libnsgif\nsgif_local_palette(input_gif input_frame input_table input_entries)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Фреймы могут не иметь локальной палитры. В этом случае они используют глобальную палитру.
  Эта function возвращает false, если у фрейма нет локальной палитры.

  Цвета в том же format пикселей, что и `nsgif_bitmap_t`.

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2018)

  Источник: [gif.c:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2017) · [nsgif.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:66124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66124)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_7824027916fd19fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:495 (libnsgif: nsgif_local_palette)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-495) · [Адаптер LMX: image.lm2:66124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66124)

- [`image\nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L66332)

  Сбросьте анимацию GIF.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L66332):**

  ```lm2
  image\libnsgif\nsgif_reset(input_gif)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Некоторые анимации предназначены для повторения только N раз, а затем навсегда показывают последний frame. Эта function сбрасывает счетчики циклов и frame, чтобы анимацию можно было воспроизвести без затрат на воссоздание object `nsgif_t` и повторное сканирование необработанных данных.

  </details>

  **Реализация C:** [gif.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1867)

  Источник: [nsgif.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-363) · [Адаптер LMX: image.lm2:66325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66325) · [nsgif.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:66325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66325)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_5acdbee38771f57c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:375 (libnsgif: nsgif_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:66325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66325)

- [`image\nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L66183)

  Настройте обработку небольших задержек frame.

  **Форма вызова [`nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L66183):**

  ```lm2
  image\libnsgif\nsgif_set_frame_delay_behaviour(input_gif input_delay_min input_delay_default)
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

  Источник: [gif.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1517) · [nsgif.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-501) · [Адаптер LMX: image.lm2:66175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66175)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_d009b30a7b436657).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:527 (libnsgif: nsgif_set_frame_delay_behaviour)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-527) · [Адаптер LMX: image.lm2:66175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66175)

- [`image\nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L66075)

  Преобразуйте method удаления в string.

  **Результат:** Строковое представление данного method утилизации.

  **Форма вызова [`nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L66075):**

  ```lm2
  image\libnsgif\nsgif_str_disposal(input_disposal)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2065)

  Источник: [gif.c:2064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2064) · [nsgif.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-414) · [Адаптер LMX: image.lm2:66068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66068)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_2c8edb29c9478e34).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:420 (libnsgif: nsgif_str_disposal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-420) · [Адаптер LMX: image.lm2:66068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66068)

- [`image\nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L66260)

  Преобразуйте error code в string.

  **Результат:** Строковое представление данного error code.

  **Форма вызова [`nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L66260):**

  ```lm2
  image\libnsgif\nsgif_strerror(input_err)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированная function, описанная в nsgif.h

  </details>

  **Реализация C:** [gif.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2043)

  Источник: [gif.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2042) · [nsgif.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-243) · [Адаптер LMX: image.lm2:66253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66253)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_8e35f8b1b5e35732).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: nsgif.h:249 (libnsgif: nsgif_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=ru#line-249) · [Адаптер LMX: image.lm2:66253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66253)

<a id="example-capi_f3edcc8f2606fd75"></a>
#### Пример на LMX · `gd_is_bgcolor`

В активной палитре GIF фону соответствует цвет с компонентами 10, 20 и 30. Передадим их тремя байтами в порядке красный, зелёный, синий.

```lm2
IsBackground:
    @image\gifdec\gd_GIF: gif
    @[]uint8_t: rgb
    return: int
    run:
        return: image\gifdec\gd_is_bgcolor(gif rgb)
```

Результат 1 означает совпадение с фоном текущей палитры.

[`gd_is_bgcolor`](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_f3edcc8f2606fd75) · [Исходные данные](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2#L58) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2#L73)

**Практические примеры**

- [Прочитать кадр GIF и вернуться к началу](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#scenario-more_systems_gif_single_frame)

<a id="example-capi_7824027916fd19fc"></a>
#### Пример на LMX · `nsgif_local_palette`

В разобранном GIF первый кадр использует общую палитру. Запросим палитру кадра 0, предоставив массив на `NSGIF_MAX_COLOURS` цветов и поле количества.

```lm2
HasLocalPalette:
    const: @image\libnsgif\nsgif_t: gif
    @[]uint32_t: palette
    @size_t: entries
    return: native_bool
    run:
        uint32_t: frame := 0
        return: image\libnsgif\nsgif_local_palette(gif frame palette entries)
```

Метод вернёт ложь. Отдельной палитры у кадра нет, поэтому нужно взять общую палитру файла.

[`nsgif_local_palette`](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_7824027916fd19fc) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2#L74) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2#L98)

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

- [`image\jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L65857)

  гиф | состояние (возвращено из jo_gif_start)

  **Форма вызова [`jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L65857):**

  ```lm2
  image\jo_gif\jo_gif_end(input_gif)
  ```

  Источник: [jo_gif.cpp:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-46) · [jo_gif.cpp:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_b51b879aeb0dccae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)

- [`image\jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L65847)

  гиф | состояние (возвращено из jo_gif_start) rgba | пиксели delayCsec | промежуток времени между frame (в сантисекундах) localPalette | true, если вы хотите, чтобы для этого frame была создана уникальная палитра (не влияет на будущие frame)

  **Форма вызова [`jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L65847):**

  ```lm2
  image\jo_gif\jo_gif_frame(input_gif input_rgba input_delayCsec input_localPalette)
  ```

  Источник: [jo_gif.cpp:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-40) · [jo_gif.cpp:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_d0152a072505d0ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)

- [`image\jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L65828)

  ширина/высота | то же самое для каждого повтора frame | 0 = повторяться вечно, 1 = повторяться один раз и т. д. palSize | должна быть степенью 2 - 1. so, 255, а не 256.

  **Форма вызова [`jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L65828):**

  ```lm2
  image\jo_gif\jo_gif_start(input_filename input_width input_height input_repeat input_palSize)
  ```

  Источник: [jo_gif.cpp:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-35) · [jo_gif.cpp:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_gif%2Fjo_gif.cpp&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_004a3b6330597532).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)

  <a id="scenario-more_systems_jo_gif_file"></a>
  **Записать кадр GIF с локальной палитрой**

  Создадим красный кадр 4 × 4 и передадим его jo_gif. Палитра — таблица цветов, к которой обращаются пиксели GIF.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsJoGifFile:
      return: int
      run:
          [64]uchar: pixels
          int: i := 0
          while: i < 16
              pixels[4 * i] := 255
              pixels[4 * i + 1] := 0
              pixels[4 * i + 2] := 0
              pixels[4 * i + 3] := 255
              i += 1
          image\jo_gif\jo_gif_t: writer := image\jo_gif\jo_gif_start("palette.gif" 4 4 0 255)
          Standard\assert(writer\fp != 0)
          image\jo_gif\jo_gif_frame(@writer @pixels[0] 5 0)
          image\jo_gif\jo_gif_end(@writer)
          @image\gifdec\gd_GIF: reader := image\gifdec\gd_open_gif("palette.gif")
          Standard\assert(reader != 0 && reader\width = 4 && reader\height = 4)
          Standard\assert(image\gifdec\gd_get_frame(reader) = 1 && reader\gce\delay = 5)
          [48]uchar: rgb
          image\gifdec\gd_render_frame(reader @rgb[0])
          i := 0
          while: i < 16
              Standard\assert(rgb[3 * i] >= 240 && rgb[3 * i + 1] <= 16 && rgb[3 * i + 2] <= 16)
              i += 1
          Standard\assert(image\gifdec\gd_get_frame(reader) = 0)
          image\gifdec\gd_close_gif(reader)
          Standard\assert(Standard\remove("palette.gif") = 0)
          Standard\puts("jo_gif: red 4x4 frame, delay = 5 cs")
          return: 0
  ```

  После закрытия файла gifdec читает красный кадр 4 × 4 с задержкой 5 сотых секунды. Цвет проверяется с учётом округления при подборе палитры.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jo_gif_file.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jo_gif_file.lm3&lang=ru&ref=main#line-1)

- [`image\msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L71780)

  **Результат:** Ненулевое значение в случае успеха, 0 в случае ошибки.

  **Форма вызова [`msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L71780):**

  ```lm2
  image\msf_gif\msf_gif_begin(input_handle input_width input_height)
  ```

  **Реализация в заголовке:** [msf_gif.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:71771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71771)

  Источник: [msf_gif.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:71771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71771) · [msf_gif.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-119) · [Адаптер LMX: image.lm2:71771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71771)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_a98b7ab22c3a203c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:119 (msf_gif: msf_gif_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-119) · [Адаптер LMX: image.lm2:71771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71771)

  <a id="scenario-more_systems_msf_gif_memory"></a>
  **Собрать GIF в памяти и прочитать его кадр**

  Закодируем красное изображение 2 × 2 в GIF с задержкой 10 сотых секунды. Готовый буфер прочитаем через stb_image, который поддерживает локальную палитру GIF.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMsfGifMemory:
      return: int
      run:
          []uchar: pixels := [255 0 0 255 255 0 0 255 255 0 0 255 255 0 0 255]
          image\msf_gif\MsfGifState: state
          Standard\memset(@state 0 sizeof(state))
          Standard\assert(image\msf_gif\msf_gif_begin(@state 2 2))
          Standard\assert(image\msf_gif\msf_gif_frame(@state @pixels[0] 10 16 8))
          image\msf_gif\MsfGifResult: result := image\msf_gif\msf_gif_end(@state)
          Standard\assert(result\data != 0 && result\dataSize > 0)
          int:
              width := 0
              height := 0
              channels := 0
          @uchar: rgb := image\stb\stbi_load_from_memory(result\data result\dataSize @width @height @channels 3)
          Standard\assert(rgb != 0 && width = 2 && height = 2)
          int: i := 0
          while: i < 4
              Standard\assert(rgb[3 * i] >= 248 && rgb[3 * i + 1] <= 7 && rgb[3 * i + 2] <= 7)
              i += 1
          image\stb\stbi_image_free(rgb)
          image\msf_gif\msf_gif_free(result)
          Standard\puts("GIF memory encode: 2x2 red, delay = 10 cs")
          return: 0
  ```

  Читатель восстанавливает красный кадр нужного размера. Освободим GIF-буфер специальной функцией msf_gif_free.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_msf_gif_memory.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_msf_gif_memory.lm3&lang=ru&ref=main#line-1)

- [`image\msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L71801)

  TO-FILE FUNCTIONS Эти function эквивалентны приведенным выше, но они записывают результаты в файл постепенно, вместо создания buffer в memory. Это может привести к снижению использования memory при сохранении больших изображений GIF, поскольку использование memory ограничено только размером одного frame и не зависит от количества frame. В настоящее время нет причин использовать их, если только вы не находитесь на платформе с ограниченным объемом memory.

  **Форма вызова [`msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L71801):**

  ```lm2
  image\msf_gif\msf_gif_begin_to_file(input_handle input_width input_height input_func input_filePointer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  TO-FILE FUNCTIONS Эти function эквивалентны приведенным выше, но они записывают результаты в файл постепенно, вместо создания buffer в memory. Это может привести к снижению использования memory при сохранении больших изображений GIF, поскольку использование memory ограничено только размером одного frame и не зависит от количества frame. В настоящее время нет причин использовать их, если только вы не находитесь на платформе с ограниченным объемом memory.

  Если вы сомневаетесь в том, какой API использовать, сейчас вам следует использовать обычные (не файловые) function, описанные выше.

  Для удобства подпись MsfGifFileWriteFunc соответствует fwrite, поэтому вы можете использовать файл C API следующим образом: FILE * fp = fopen("MyGif.gif", "wb"); msf_gif_begin_to_file(&handle, width, height, (MsfGifFileWriteFunc) fwrite, (void *) fp); msf_gif_frame_to_file(...) msf_gif_end_to_file(&ручка); fзакрыть (фп); Если вы используете собственную function записи файла, вы должны позаботиться о том, чтобы возвращать те же значения, которые возвращает fwrite(). Обратите внимание, что все три function потенциально будут записывать данные в файл.

  </details>

  **Реализация в заголовке:** [msf_gif.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-667) · [Адаптер LMX: image.lm2:71785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71785)

  Источник: [msf_gif.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-162) · [Адаптер LMX: image.lm2:71785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71785) · [msf_gif.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:71785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71785)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_e2465970a924a42c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:176 (msf_gif: msf_gif_begin_to_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:71785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71785)

- [`image\msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L71848)

  **Результат:** Блок memory, содержащий данные файла gif или NULL в случае ошибки.
  Вы несете ответственность за его освобождение через `msf_gif_free()`.

  **Форма вызова [`msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L71848):**

  ```lm2
  image\msf_gif\msf_gif_end(input_handle)
  ```

  <a id="worked-capi_e362bf5394bf3291"></a>
  **Пример на LMX · `msf_gif_end`**

  Соберём входные данные для `msf_gif_end` в одном описании метода.

  ```lm2
  ReadMsfGifEnd:
      @image\msf_gif\MsfGifState: handle
      return: image\msf_gif\MsfGifResult
      run:
          return: image\msf_gif\msf_gif_end(handle)
  ```

  При вызове `run` получим значение типа `MsfGifResult`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [msf_gif.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-634) · [Адаптер LMX: image.lm2:71841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71841)

  Источник: [msf_gif.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-140) · [Адаптер LMX: image.lm2:71841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71841) · [msf_gif.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-144) · [Адаптер LMX: image.lm2:71841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71841)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_e362bf5394bf3291).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:144 (msf_gif: msf_gif_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-144) · [Адаптер LMX: image.lm2:71841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71841)

- [`image\msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L71857)

  **Форма вызова [`msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L71857):**

  ```lm2
  image\msf_gif\msf_gif_end_to_file(input_handle)
  ```

  **Реализация в заголовке:** [msf_gif.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-684) · [Адаптер LMX: image.lm2:71852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71852)

  Источник: [msf_gif.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:71852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71852) · [msf_gif.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:71852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71852)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_bfd93ef75c1c7915).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:178 (msf_gif: msf_gif_end_to_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-178) · [Адаптер LMX: image.lm2:71852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71852)

- [`image\msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L71827)

  **Результат:** Ненулевое значение в случае успеха, 0 в случае ошибки.

  **Форма вызова [`msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L71827):**

  ```lm2
  image\msf_gif\msf_gif_frame(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
  ```

  **Реализация в заголовке:** [msf_gif.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-607) · [Адаптер LMX: image.lm2:71806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71806)

  Источник: [msf_gif.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-121) · [Адаптер LMX: image.lm2:71806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71806) · [msf_gif.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-138) · [Адаптер LMX: image.lm2:71806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71806)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_3ceab790ef2a7849).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:138 (msf_gif: msf_gif_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-138) · [Адаптер LMX: image.lm2:71806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71806)

- [`image\msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L71836)

  **Форма вызова [`msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L71836):**

  ```lm2
  image\msf_gif\msf_gif_frame_to_file(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
  ```

  **Реализация в заголовке:** [msf_gif.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-673) · [Адаптер LMX: image.lm2:71806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71806)

  Источник: [msf_gif.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:71806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71806) · [msf_gif.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:71806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71806)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_9736a133ad7c4c13).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:177 (msf_gif: msf_gif_frame_to_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:71806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71806)

- [`image\msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L71754)

  **Форма вызова [`msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L71754):**

  ```lm2
  image\msf_gif\msf_gif_free(input_result)
  ```

  **Реализация в заголовке:** [msf_gif.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-659) · [Адаптер LMX: image.lm2:71750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71750)

  Источник: [msf_gif.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-146) · [Адаптер LMX: image.lm2:71750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71750) · [msf_gif.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-149) · [Адаптер LMX: image.lm2:71750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71750)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_5cc2ad6823eafb44).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходник C: msf_gif.h:149 (msf_gif: msf_gif_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-149) · [Адаптер LMX: image.lm2:71750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71750)

<a id="example-capi_004a3b6330597532"></a>
#### Пример на LMX · `jo_gif_start`

Передадим имя нового файла GIF строкой C. Создадим изображение 16 × 16 с палитрой из 32 цветов. Нуль в поле повторения задаёт бесконечный цикл.

```lm2
CreateSmallGif:
    const: @char: filename
    return: image\jo_gif\jo_gif_t
    run:
        short:
            width := 16
            height := 16
            repeat := 0
        int: colors := 32
        return: image\jo_gif\jo_gif_start(filename width height repeat colors)
```

Результат хранит состояние записи. Проверьте поле `fp`, затем добавьте кадр через `jo_gif_frame` и завершите файл вызовом `jo_gif_end`.

[`jo_gif_start`](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_004a3b6330597532) · [Исходные данные](../../docs/core_catalog/bindings/media_jo_gif.help.lm2#L86) · [Проверка вызова](../../docs/core_catalog/bindings/media_jo_gif.help.lm2#L130)

**Практические примеры**

- [Записать кадр GIF с локальной палитрой](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#scenario-more_systems_jo_gif_file)

<a id="example-capi_a98b7ab22c3a203c"></a>
#### Пример на LMX · `msf_gif_begin`

Начнём запись анимации GIF размером 16 × 16. Подготовим новую структуру кодировщика, заполнив её нулями.

```lm2
StartAnimation:
    @image\msf_gif\MsfGifState: encoder
    return: int
    run:
        int: width := 16, height := 16
        return: image\msf_gif\msf_gif_begin(encoder width height)
```

Результат 1 разрешает добавлять кадры. Завершите запись через `msf_gif_end`, а после использования освободите полученный буфер через `msf_gif_free`.

[`msf_gif_begin`](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_a98b7ab22c3a203c) · [Исходные данные](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2#L72) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2#L108)

**Практические примеры**

- [Собрать GIF в памяти и прочитать его кадр](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#scenario-more_systems_msf_gif_memory)

<a id="family-animation-data"></a>
### Память анимационных данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `webp_data`, `src`, `dst` | Описание массива байтов WebP; src читается при копировании, dst получает собственную копию. Clear освобождает данные выбранного описания. |

- [`image\WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L69936)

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

  **Форма вызова [`WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L69936):**

  ```lm2
  image\libwebp\WebPDataClear(input_webp_data)
  ```

  **Реализация в заголовке:** [mux_types.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:69931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931)

  Источник: [mux_types.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-72) · [Адаптер LMX: image.lm2:69931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931) · [mux_types.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:69931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_33279b1754e93e04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L69340)

  Выделяет необходимое пространство для 'dst' и копирует содержимое 'src'. Возвращает true в случае успеха.

  **Форма вызова [`WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L69340):**

  ```lm2
  image\libwebp\WebPDataCopy(input_src input_dst)
  ```

  **Реализация в заголовке:** [mux_types.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-83) · [Адаптер LMX: image.lm2:69332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69332)

  Источник: [mux_types.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:69332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69332) · [mux_types.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-83) · [Адаптер LMX: image.lm2:69332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69332)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7144bfcf73b1bf73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L69942)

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

  **Форма вызова [`WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L69942):**

  ```lm2
  image\libwebp\WebPDataInit(input_webp_data)
  ```

  <a id="worked-capi_ed404817c844e0d8"></a>
  **Пример на LMX · `WebPDataInit`**

  Вызовем `WebPDataInit` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\libwebp\WebPDataInit(webp_data)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [mux_types.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-66) · [Адаптер LMX: image.lm2:69931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931)

  Источник: [mux_types.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-65) · [Адаптер LMX: image.lm2:69931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931) · [mux_types.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-66) · [Адаптер LMX: image.lm2:69931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_ed404817c844e0d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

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

- [`image\WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L69796)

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

  **Форма вызова [`WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L69796):**

  ```lm2
  image\libwebp\WebPGetMuxVersion()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает номер версии библиотеки мультиплексирования, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной версии/версии. Например: v2.5.7 — 0x020507.

  </details>

  **Реализация C:** [muxinternal.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxinternal.c&lang=ru#line-45)

  Источник: [mux.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-98) · [Адаптер LMX: image.lm2:69764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764) · [mux.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-102) · [Адаптер LMX: image.lm2:69764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69764)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_876e6ad063c417b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L68930)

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

  **Форма вызова [`WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L68930):**

  ```lm2
  image\libwebp\WebPMuxAssemble(input_mux input_assembled_data)
  ```

  **Реализация C:** [muxedit.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-610)

  Источник: [mux.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-386) · [Адаптер LMX: image.lm2:68917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68917) · [mux.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-401) · [Адаптер LMX: image.lm2:68917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68917)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_92cd8b0256c94397).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L69295)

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

  **Форма вызова [`WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L69295):**

  ```lm2
  image\libwebp\WebPMuxCreate(input_bitstream input_copy_data)
  ```

  **Реализация в заголовке:** [mux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-140) · [Адаптер LMX: image.lm2:69282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69282)

  Источник: [mux.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-130) · [Адаптер LMX: image.lm2:69282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69282) · [mux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-140) · [Адаптер LMX: image.lm2:69282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69282)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_4e495e7a65bdb14b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L69310)

  ------------------------------------------------------------------------------ Создайте мультиплексный object из данных WebP-RIFF.

  **Форма вызова [`WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L69310):**

  ```lm2
  image\libwebp\WebPMuxCreateInternal(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [muxread.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-187)

  Источник: [muxread.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-184) · [mux.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-127) · [Адаптер LMX: image.lm2:69300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69300)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c67f2c99f5ae8dc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L70065)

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

  **Форма вызова [`WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L70065):**

  ```lm2
  image\libwebp\WebPMuxDelete(input_mux)
  ```

  **Реализация C:** [muxedit.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-65)

  Источник: [mux.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-118) · [Адаптер LMX: image.lm2:70060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70060) · [mux.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-121) · [Адаптер LMX: image.lm2:70060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70060)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_4ae08005508cae8b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L68875)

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

  **Форма вызова [`WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L68875):**

  ```lm2
  image\libwebp\WebPMuxDeleteChunk(input_mux input_fourcc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------------ Удалить API(s).

  </details>

  **Реализация C:** [muxedit.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-386)

  Источник: [muxedit.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-383) · [mux.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-188) · [Адаптер LMX: image.lm2:68862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68862)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7b617a39a3d0712a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L69004)

  Удаляет frame из object мультиплексирования. nth=0 имеет особое значение — последняя позиция. parameter: mux - object (входной/выходной), из которого должен быть удален frame nth - (in) Позиция, из которой должен быть удален frame

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор равен NULL.
  WEBP_MUX_NOT_FOUND - . Если перед удалением в object мультиплексирования меньше n-ных frame.
  WEBP_MUX_OK - об успехе.

  **Форма вызова [`WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L69004):**

  ```lm2
  image\libwebp\WebPMuxDeleteFrame(input_mux input_nth)
  ```

  **Реализация C:** [muxedit.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-391)

  Источник: [mux.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-275) · [Адаптер LMX: image.lm2:68993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68993) · [mux.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-285) · [Адаптер LMX: image.lm2:68993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68993)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b1f340c9d7d08b34).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L69585)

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

  **Форма вызова [`WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L69585):**

  ```lm2
  image\libwebp\WebPMuxGetAnimationParams(input_mux input_params)
  ```

  **Реализация C:** [muxread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-515)

  Источник: [mux.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-312) · [Адаптер LMX: image.lm2:69574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69574) · [mux.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-320) · [Адаптер LMX: image.lm2:69574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69574)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_0d295b5817b0c8a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L69603)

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

  **Форма вызова [`WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L69603):**

  ```lm2
  image\libwebp\WebPMuxGetCanvasSize(input_mux input_width input_height)
  ```

  **Реализация C:** [muxread.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-374)

  Источник: [mux.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-344) · [Адаптер LMX: image.lm2:69590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69590) · [mux.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-356) · [Адаптер LMX: image.lm2:69590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69590)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_2e8cb8d63b3f2d90).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L69569)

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

  **Форма вызова [`WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L69569):**

  ```lm2
  image\libwebp\WebPMuxGetChunk(input_mux input_fourcc input_chunk_data)
  ```

  **Реализация C:** [muxread.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-437)

  Источник: [mux.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-173) · [Адаптер LMX: image.lm2:69553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69553) · [mux.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:69553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69553)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_52e3cd93051553c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L69622)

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

  **Форма вызова [`WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L69622):**

  ```lm2
  image\libwebp\WebPMuxGetFeatures(input_mux input_flags)
  ```

  **Реализация C:** [muxread.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-381)

  Источник: [mux.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-359) · [Адаптер LMX: image.lm2:69608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69608) · [mux.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-372) · [Адаптер LMX: image.lm2:69608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69608)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_8f8c59b620975263).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L69643)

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

  **Форма вызова [`WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L69643):**

  ```lm2
  image\libwebp\WebPMuxGetFrame(input_mux input_nth input_frame)
  ```

  **Реализация C:** [muxread.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-494)

  Источник: [mux.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-257) · [Адаптер LMX: image.lm2:69627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69627) · [mux.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-272) · [Адаптер LMX: image.lm2:69627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69627)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_546caf516e3a1cb7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L69806)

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

  **Форма вызова [`WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L69806):**

  ```lm2
  image\libwebp\WebPMuxNew()
  ```

  **Реализация в заголовке:** [mux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:69799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69799)

  Источник: [mux.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-110) · [Адаптер LMX: image.lm2:69799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69799) · [mux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:69799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69799)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_98e2050dd796478f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L69548)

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

  **Форма вызова [`WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L69548):**

  ```lm2
  image\libwebp\WebPMuxNumChunks(input_mux input_id input_num_elements)
  ```

  **Реализация C:** [muxread.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-553)

  Источник: [mux.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:69535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69535) · [mux.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-383) · [Адаптер LMX: image.lm2:69535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69535)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_553417cff9b70485).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L68988)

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

  **Форма вызова [`WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L68988):**

  ```lm2
  image\libwebp\WebPMuxPushFrame(input_mux input_frame input_copy_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавляет frame в конец object мультиплексирования. Примечания: (1)frame.id должен быть WEBP_CHUNK_ANMF (2) . Для установки неанимированного изображения вместо этого используйте WebPMuxSetImage(). (3) type отправляемого frame должен совпадать с type frame в мультиплексоре. (4) Поскольку WebP поддерживает только четные offset, любое нечетное offset будет привязано к четному местоположению с помощью: offset &= ~1 parameter: mux - object (входной/выходной), к которому должен быть добавлен frame frame - данные frame (in).

  Значение copy_data - (in)  1 указывает, что данные WILL будут скопированы в object мультиплексора, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

  </details>

  **Реализация C:** [muxedit.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-275)

  Источник: [mux.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-236) · [Адаптер LMX: image.lm2:68972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68972) · [mux.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-254) · [Адаптер LMX: image.lm2:68972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68972)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b86c576fa2d14c62).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L68967)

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

  **Форма вызова [`WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L68967):**

  ```lm2
  image\libwebp\WebPMuxSetAnimationParams(input_mux input_params)
  ```

  **Реализация C:** [muxedit.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-336)

  Источник: [mux.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-300) · [Адаптер LMX: image.lm2:68956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68956) · [mux.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-309) · [Адаптер LMX: image.lm2:68956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68956)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_e2f8107d9aa69ed5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L68912)

  ------------------------------------------------------------------------------ Разные утилиты.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор NULL; или ширина или высота недействительны или выходят за пределы WEBP_MUX_OK — в случае успеха.

  **Форма вызова [`WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L68912):**

  ```lm2
  image\libwebp\WebPMuxSetCanvasSize(input_mux input_width input_height)
  ```

  <a id="worked-capi_71108fe4dc023c97"></a>
  **Пример на LMX · `WebPMuxSetCanvasSize`**

  Соберём входные данные для `WebPMuxSetCanvasSize` в одном описании метода.

  ```lm2
  ReadWebPMuxSetCanvasSize:
      @image\libwebp\WebPMux: mux
      int: width height
      return: image\libwebp\WebPMuxError
      run:
          return: image\libwebp\WebPMuxSetCanvasSize(mux width height)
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

  Источник: [mux.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-323) · [Адаптер LMX: image.lm2:68901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68901) · [mux.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-341) · [Адаптер LMX: image.lm2:68901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68901)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_71108fe4dc023c97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L68896)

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

  **Форма вызова [`WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L68896):**

  ```lm2
  image\libwebp\WebPMuxSetChunk(input_mux input_fourcc input_chunk_data input_copy_data)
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

  Источник: [muxedit.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-186) · [mux.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-145) · [Адаптер LMX: image.lm2:68880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68880)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_55e09cd02e043d3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L68951)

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

  **Форма вызова [`WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L68951):**

  ```lm2
  image\libwebp\WebPMuxSetImage(input_mux input_bitstream input_copy_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Задаёт изображение без анимации в mux object.

  Примечание: все существующие изображения, включая frames, будут удалены. Parameters: mux - (in/out) object, в котором нужно задать изображение; bitstream - (in) может быть raw VP8/VP8L bitstream либо WebP-файлом с одним изображением без анимации; copy_data - (in) значение 1 означает обязательное копирование данных (WILL) в mux object, а значение 0 — отсутствие копирования. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

  </details>

  **Реализация C:** [muxedit.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-244)

  Источник: [mux.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-219) · [Адаптер LMX: image.lm2:68935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68935) · [mux.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-233) · [Адаптер LMX: image.lm2:68935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68935)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7d7fc335f32bad84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L68041)

  **Форма вызова [`WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L68041):**

  ```lm2
  image\libwebp\WebPNewInternal(input_arg1)
  ```

  **Реализация C:** [muxedit.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-37)

  Источник: [mux.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-108) · [Адаптер LMX: image.lm2:68036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68036) · [muxedit.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_5e113a2544a5e9d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

<a id="family-animation-frame"></a>
### Рисование прямоугольной рамки

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `oc` | Холст назначения. |
| `x`, `y`, `w`, `h` | Левый верхний угол рамки, её ширина и высота в пикселях. |
| `color` | Упакованный цвет рамки. |
| `thiccness` | Толщина рамки в пикселях. |

- [`image\olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L72235)

  **Форма вызова [`olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L72235):**

  ```lm2
  image\olive\olivec_frame(input_oc input_x input_y input_w input_h input_thiccness input_color)
  ```

  <a id="worked-capi_e48062f17698344a"></a>
  **Пример на LMX · `olivec_frame`**

  Посчитаем вызовы `olivec_frame` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\olive\olivec_frame(oc x y w h thiccness color)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [olive.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-574)

  Источник: [olive.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-421) · [olive.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-421)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_e48062f17698344a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Исходник C: olive.c:421 (olive: olivec_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-421)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
