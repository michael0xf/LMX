# Кадры и анимация

Кадры и анимация — библиотеки gifdec, jo_gif, LibNSGIF, libwebp, msf_gif и Olive.c.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| gifdec | [Справка](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2627) | Декодирование кадров GIF и композиция RGB-изображений с использованием действующего декодера и его текущей палитры. |
| msf_gif | [Справка](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73035) | Кодирование кадров анимированного GIF в буферы с явным освобождением кодера и результата. |
| Olive.c | [Справка](../../docs/core_catalog/bindings/graphics_olive.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73281) | Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки. |
| jo_gif | [Справка](../../docs/core_catalog/bindings/media_jo_gif.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67016) | Запись изображений и анимации в GIF. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L68633) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSGIF | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67260) | Сканирование и декодирование анимированного GIF с различением общей палитры и палитр отдельных кадров. |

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

- [`image\WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L71458)

  Анализирует полный файл WebP, заданный 'data'. Для отдельных изображений может отсутствовать только заголовок файла WebP или заголовок файла и заголовок фрагмента. Возвращает object WebPDemuxer при успешном анализе, в противном случае — NULL.

  **Форма вызова [`WebPDemux`](../../docs/core_catalog/bindings/image.lm2#L71458):**

  ```lm2
  image\libwebp\WebPDemux(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [demux.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-97)

  Источник: [demux.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L94) · [demux.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3204c87f4198c840).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L71283)

  Освобождает memory, связанную с 'dmux'.

  **Форма вызова [`WebPDemuxDelete`](../../docs/core_catalog/bindings/image.lm2#L71283):**

  ```lm2
  image\libwebp\WebPDemuxDelete(input_dmux)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-767)

  Источник: [demux.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L114) · [demux.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_fdd599e080b05f82).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L70694)

  Извлекает instance 'chunk_number' чанка с идентификатором 'fourcc' из 'dmux'. 'fourcc'  — array символов, содержащего Fourcc возвращаемого чанка, например "ICCP", "XMP ", "EXIF", etc. Установка 'chunk_number' равным 0 вернет последний фрагмент в наборе. Возвращает true, если чанк найден, и false в противном случае. Доступ к payload фрагмента изображения осуществляется через WebPDemuxGetFrame() и связанные function. Вызовите WebPDemuxReleaseChunkIterator(), когда использование iterator будет завершено. примечание: 'dmux' должен сохраняться на протяжении всего lifetime iterator.

  **Форма вызова [`WebPDemuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L70694):**

  ```lm2
  image\libwebp\WebPDemuxGetChunk(input_dmux input_fourcc input_chunk_number input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-947)

  Источник: [demux.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L199) · [demux.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b6c544d4c0221619).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L70712)

  Извлекает frame 'frame_number' из 'dmux'. 'iter->fragment' указывает на frame при возврате из этой function. Установка 'frame_number' равным 0 вернет последний frame изображения. Возвращает false, если 'dmux' равен NULL или frame 'frame_number' отсутствует. Вызовите WebPDemuxReleaseIterator() после завершения использования iterator. примечание: 'dmux' должен сохраняться в течение всего срока службы 'iter'.

  **Форма вызова [`WebPDemuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L70712):**

  ```lm2
  image\libwebp\WebPDemuxGetFrame(input_dmux input_frame_number input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-875)

  Источник: [demux.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L164) · [demux.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_91749a3286fe859c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L70674)

  Получите значение 'feature' из 'dmux'. примечание: значения действительны только в том случае, если использовался WebPDemux() или WebPDemuxPartial() вернул состояние > WEBP_DEMUX_PARSING_HEADER. Если 'feature' — WEBP_FF_FORMAT_FLAGS, возвращаемое значение представляет собой побитовую комбинацию значений WebPFeatureFlags. Если 'feature' — WEBP_FF_LOOP_COUNT, WEBP_FF_BACKGROUND_COLOR, , возвращаемое значение имеет смысл только в том случае, если битовый поток анимирован.

  **Форма вызова [`WebPDemuxGetI`](../../docs/core_catalog/bindings/image.lm2#L70674):**

  ```lm2
  image\libwebp\WebPDemuxGetI(input_dmux input_feature)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-787)

  Источник: [demux.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L133) · [demux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_299a4f1be02a42b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L70595)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPDemuxInternal`](../../docs/core_catalog/bindings/image.lm2#L70595):**

  ```lm2
  image\libwebp\WebPDemuxInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-708)

  Источник: [demux.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L90) · [demux.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7d7641b573db065d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L71182)

  Устанавливает 'iter->chunk' так, чтобы он указывал на следующий ('iter->chunk_num' + 1) или предыдущий ('iter->chunk_num' - 1) чанк. Эти function не зацикливаются. Возвращает true в случае успеха и false в противном случае.

  **Форма вызова [`WebPDemuxNextChunk`](../../docs/core_catalog/bindings/image.lm2#L71182):**

  ```lm2
  image\libwebp\WebPDemuxNextChunk(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-957)

  Источник: [demux.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L213) · [demux.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_10a1fda2e3ec0ba4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L71306)

  Устанавливает 'iter->fragment' так, чтобы он указывал на следующий ('iter->frame_num' + 1) или предыдущий ('iter->frame_num' - 1) frame. Эти function не зацикливаются. Возвращает true в случае успеха и false в противном случае.

  **Форма вызова [`WebPDemuxNextFrame`](../../docs/core_catalog/bindings/image.lm2#L71306):**

  ```lm2
  image\libwebp\WebPDemuxNextFrame(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-883)

  Источник: [demux.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L173) · [demux.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_5524db8ae23c92ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L70624)

  Анализирует возможно неполный файл WebP, заданный 'data'. Если 'state' не NULL, он будет установлен для указания состояния демультиплексора. Возвращает NULL в случае ошибки или если данных недостаточно для начала анализа; и object WebPDemuxer при успешном анализе. Обратите внимание, что WebPDemuxer сохраняет внутренние pointer на сегмент memory 'data'. Если эти данные нестабильны, object демультиплексора следует удалить (путем вызова WebPDemuxDelete()) и повторного вызова WebPDemuxPartial() для новых данных. Обычно это недорогая операция.

  **Форма вызова [`WebPDemuxPartial`](../../docs/core_catalog/bindings/image.lm2#L70624):**

  ```lm2
  image\libwebp\WebPDemuxPartial(input_data input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [demux.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fdemux.h&lang=ru#line-109)

  Источник: [demux.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L101) · [demux.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_8fd0075f38566ecf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L71187)

  **Форма вызова [`WebPDemuxPrevChunk`](../../docs/core_catalog/bindings/image.lm2#L71187):**

  ```lm2
  image\libwebp\WebPDemuxPrevChunk(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-966)

  Источник: [demux.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_698356ffdf68dc4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L71311)

  **Форма вызова [`WebPDemuxPrevFrame`](../../docs/core_catalog/bindings/image.lm2#L71311):**

  ```lm2
  image\libwebp\WebPDemuxPrevFrame(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-888)

  Источник: [demux.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_76f0738567f8ad79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L71197)

  Освобождает всю memory, связанную с 'iter'. Должен быть вызван перед уничтожением связанного WebPDemuxer с помощью WebPDemuxDelete().

  **Форма вызова [`WebPDemuxReleaseChunkIterator`](../../docs/core_catalog/bindings/image.lm2#L71197):**

  ```lm2
  image\libwebp\WebPDemuxReleaseChunkIterator(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-975)

  Источник: [demux.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L219) · [demux.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_20a1b105fc736cfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L71321)

  Освобождает всю memory, связанную с 'iter'. Должен вызываться перед любыми последующими вызовами WebPDemuxGetChunk() на том же итере. Кроме того, его необходимо вызывать перед уничтожением связанного WebPDemuxer с помощью WebPDemuxDelete().

  **Форма вызова [`WebPDemuxReleaseIterator`](../../docs/core_catalog/bindings/image.lm2#L71321):**

  ```lm2
  image\libwebp\WebPDemuxReleaseIterator(input_iter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [demux.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-894)

  Источник: [demux.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L179) · [demux.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_ad8121c5f1924fc7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L71069)

  ------------------------------------------------------------------------------

  **Форма вызова [`WebPGetDemuxVersion`](../../docs/core_catalog/bindings/image.lm2#L71069):**

  ```lm2
  image\libwebp\WebPGetDemuxVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [demux.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fdemux%2Fdemux.c&lang=ru#line-105)

  Источник: [demux.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L73) · [demux.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/demux.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_63dd141c89e87558).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L2687)

  **Форма вызова [`gd_close_gif`](../../docs/core_catalog/bindings/image.lm2#L2687):**

  ```lm2
  image\gifdec\gd_close_gif(input_gif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gifdec.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-525)

  Источник: [gifdec.h:50](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L50) · [gifdec.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_4de055fe79192dc9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_close_gif](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L50)

- [`image\gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L2679)

  Вернуть 1, если получен frame; 0, если есть прицеп GIF; -1 в случае ошибки.

  **Форма вызова [`gd_get_frame`](../../docs/core_catalog/bindings/image.lm2#L2679):**

  ```lm2
  image\gifdec\gd_get_frame(input_gif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gifdec.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-486)

  Источник: [gifdec.c:484](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.c#L484) · [gifdec.h:46](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_d4936fc32c91ea9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_get_frame](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L46)

- [`image\gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L2668)

  **Форма вызова [`gd_is_bgcolor`](../../docs/core_catalog/bindings/image.lm2#L2668):**

  ```lm2
  image\gifdec\gd_is_bgcolor(input_gif input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gifdec.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-513)

  Источник: [gifdec.h:48](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L48) · [gifdec.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_f3edcc8f2606fd75).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_is_bgcolor](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L48)

- [`image\gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L2656)

  **Форма вызова [`gd_render_frame`](../../docs/core_catalog/bindings/image.lm2#L2656):**

  ```lm2
  image\gifdec\gd_render_frame(input_gif input_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gifdec.c:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-506)

  Источник: [gifdec.h:47](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L47) · [gifdec.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_7201a249ce2ea2f3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_render_frame](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L47)

- [`image\gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L2692)

  **Форма вызова [`gd_rewind`](../../docs/core_catalog/bindings/image.lm2#L2692):**

  ```lm2
  image\gifdec\gd_rewind(input_gif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gifdec.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgifdec%2Fgifdec.c&lang=ru#line-519)

  Источник: [gifdec.h:49](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L49) · [gifdec.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/gifdec/gifdec.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_gifdec.ru.md#method-capi_873df9178571cf2c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: gifdec: gd_rewind](https://github.com/lecram/gifdec/blob/1dcbae19363597314f6623010cc80abad4e47f7c/gifdec.h#L49)

- [`image\nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L67336)

  Создайте object NSGIF.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_create`](../../docs/core_catalog/bindings/image.lm2#L67336):**

  ```lm2
  image\libnsgif\nsgif_create(input_bitmap_vt input_bitmap_fmt input_gif_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1492)

  Источник: [gif.c:1491](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1491) · [nsgif.h:251](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_98e336c155c20086).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_create](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L260)

- [`image\nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L67542)

  Сообщите libnsgif, что все данные gif предоставлены.

  **Форма вызова [`nsgif_data_complete`](../../docs/core_catalog/bindings/image.lm2#L67542):**

  ```lm2
  image\libnsgif\nsgif_data_complete(input_gif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:1767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1767)

  Источник: [gif.c:1766](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1766) · [nsgif.h:306](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L306)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_246cd58d9ad18755).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_data_complete](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L321)

- [`image\nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L67416)

  Сканируйте данные исходного изображения.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_data_scan`](../../docs/core_catalog/bindings/image.lm2#L67416):**

  ```lm2
  image\libnsgif\nsgif_data_scan(input_gif input_size input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1612)

  Источник: [gif.c:1611](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1611) · [nsgif.h:272](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_2c56dfa10ef8b568).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_data_scan](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L301)

- [`image\nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L67548)

  Освободите object NSGIF.

  **Форма вызова [`nsgif_destroy`](../../docs/core_catalog/bindings/image.lm2#L67548):**

  ```lm2
  image\libnsgif\nsgif_destroy(input_gif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1387)

  Источник: [gif.c:1386](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1386) · [nsgif.h:265](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L265)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_f91738f806f53732).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_destroy](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L270)

- [`image\nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L67400)

  Приготовьтесь показать frame.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_frame_prepare`](../../docs/core_catalog/bindings/image.lm2#L67400):**

  ```lm2
  image\libnsgif\nsgif_frame_prepare(input_gif input_area input_delay_cs input_frame_new)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1877)

  Источник: [gif.c:1876](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1876) · [nsgif.h:324](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L324)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_f79d51bb6df6f93e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_frame_prepare](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L342)

- [`image\nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L67350)

  Получите информацию о GIF из object `nsgif_t`.

  **Результат:** Информация о frame gif или NULL в случае ошибки.

  **Форма вызова [`nsgif_get_frame_info`](../../docs/core_catalog/bindings/image.lm2#L67350):**

  ```lm2
  image\libnsgif\nsgif_get_frame_info(input_gif input_frame)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1994)

  Источник: [gif.c:1993](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1993) · [nsgif.h:452](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_033b2f8e2b6ab4f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_get_frame_info](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L460)

- [`image\nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L67521)

  Получите информацию о GIF из object `nsgif_t`.

  **Результат:** Информация о gif или NULL в случае ошибки.

  **Форма вызова [`nsgif_get_info`](../../docs/core_catalog/bindings/image.lm2#L67521):**

  ```lm2
  image\libnsgif\nsgif_get_info(input_gif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1988)

  Источник: [gif.c:1987](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1987) · [nsgif.h:443](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_ee651b4a8b37800a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_get_info](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L450)

- [`image\nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L67364)

  Получите глобальную цветовую палитру.

  **Форма вызова [`nsgif_global_palette`](../../docs/core_catalog/bindings/image.lm2#L67364):**

  ```lm2
  image\libnsgif\nsgif_global_palette(input_gif input_table input_entries)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2006)

  Источник: [gif.c:2005](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2005) · [nsgif.h:464](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L464)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_7ced7007f6340456).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_global_palette](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L476)

- [`image\nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L67382)

  Получите локальную цветовую палитру для frame.

  **Результат:** true, если возвращается палитра, в противном случае — false.

  **Форма вызова [`nsgif_local_palette`](../../docs/core_catalog/bindings/image.lm2#L67382):**

  ```lm2
  image\libnsgif\nsgif_local_palette(input_gif input_frame input_table input_entries)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2018)

  Источник: [gif.c:2017](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2017) · [nsgif.h:481](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_7824027916fd19fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_local_palette](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L495)

- [`image\nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L67533)

  Сбросьте анимацию GIF.

  **Результат:** NSGIF_OK в случае успеха или соответствующая ошибка в противном случае.

  **Форма вызова [`nsgif_reset`](../../docs/core_catalog/bindings/image.lm2#L67533):**

  ```lm2
  image\libnsgif\nsgif_reset(input_gif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1867)

  Источник: [nsgif.h:363](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L363) · [nsgif.h:375](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_5acdbee38771f57c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_reset](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L375)

- [`image\nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L67430)

  Настройте обработку небольших задержек frame.

  **Форма вызова [`nsgif_set_frame_delay_behaviour`](../../docs/core_catalog/bindings/image.lm2#L67430):**

  ```lm2
  image\libnsgif\nsgif_set_frame_delay_behaviour(input_gif input_delay_min input_delay_default)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-1518)

  Источник: [gif.c:1517](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1517) · [nsgif.h:501](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_d009b30a7b436657).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_set_frame_delay_behaviour](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L527)

- [`image\nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L67320)

  Преобразуйте method удаления в string.

  **Результат:** Строковое представление данного method утилизации.

  **Форма вызова [`nsgif_str_disposal`](../../docs/core_catalog/bindings/image.lm2#L67320):**

  ```lm2
  image\libnsgif\nsgif_str_disposal(input_disposal)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2065)

  Источник: [gif.c:2064](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2064) · [nsgif.h:414](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_2c8edb29c9478e34).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_str_disposal](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L420)

- [`image\nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L67489)

  Преобразуйте error code в string.

  **Результат:** Строковое представление данного error code.

  **Форма вызова [`nsgif_strerror`](../../docs/core_catalog/bindings/image.lm2#L67489):**

  ```lm2
  image\libnsgif\nsgif_strerror(input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gif.c:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=ru#line-2043)

  Источник: [gif.c:2042](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2042) · [nsgif.h:243](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsgif.ru.md#method-capi_8e35f8b1b5e35732).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: libnsgif: nsgif_strerror](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L249)

<a id="example-capi_f3edcc8f2606fd75"></a>
#### Шаблон вызова: `image\gd_is_bgcolor`

Распознавание фонового цвета палитры [10, 20, 30].

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @image\gifdec\gd_GIF: gif
        uint8_t_array_3_parameter: color
        return: int
        run:
            return: image\gd_is_bgcolor(gif color)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `gif` | Live gd_GIF whose active palette entry at bgindex contains RGB bytes [10,20,30]. |
| `color` | Three readable uint8_t bytes [10,20,30]. |

Условия этого примера:

- Keep the decoder and active palette alive; do not substitute a color from a different palette.

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2#L51) · [Проверка LMX](../../docs/core_catalog/bindings/graphics_gifdec.help.lm2#L65)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_7824027916fd19fc"></a>
#### Шаблон вызова: `image\nsgif_local_palette`

Корректный кадр с одной общей палитрой сообщает об отсутствии локальной.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @image\libnsgif\const_nsgif_t: gif
        uint32_t: frame
        image\libnsgif\uint32_t_array_NSGIF_MAX_COLOURS: table
        @size_t: entries
        return: native_bool
        run:
            return: image\nsgif_local_palette(gif frame table entries)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `gif` | Live nsgif_t after successful scanning of a complete one-frame GIF with a global color table and no local color table. |
| `frame` | `0` — Existing first frame. |
| `table` | Writable array of NSGIF_MAX_COLOURS native uint32_t entries, despite the expected no-palette result. |
| `entries` | Writable native size_t initialized to sentinel 123. |

Условия этого примера:

- Keep the scanned GIF input bytes live through palette access; select an actual frame rather than using the out-of-range guard as the example.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Observe that the entries sentinel is unchanged when no local palette exists. | `123` |

[Пример LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2#L65) · [Проверка LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsgif.help.lm2#L87)

Статус исполнения проверок: `NOT_RUN`.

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

- [`image\jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L67072)

  гиф | состояние (возвращено из jo_gif_start)

  **Форма вызова [`jo_gif_end`](../../docs/core_catalog/bindings/image.lm2#L67072):**

  ```lm2
  image\jo_gif\jo_gif_end(input_gif)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jo_gif.cpp:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L46) · [jo_gif.cpp:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_b51b879aeb0dccae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)

- [`image\jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L67062)

  гиф | состояние (возвращено из jo_gif_start) rgba | пиксели delayCsec | промежуток времени между frame (в сантисекундах) localPalette | true, если вы хотите, чтобы для этого frame была создана уникальная палитра (не влияет на будущие frame)

  **Форма вызова [`jo_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L67062):**

  ```lm2
  image\jo_gif\jo_gif_frame(input_gif input_rgba input_delayCsec input_localPalette)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jo_gif.cpp:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L40) · [jo_gif.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_d0152a072505d0ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)

- [`image\jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L67044)

  ширина/высота | то же самое для каждого повтора frame | 0 = повторяться вечно, 1 = повторяться один раз и т. д. palSize | должна быть степенью 2 - 1. so, 255, а не 256.

  **Форма вызова [`jo_gif_start`](../../docs/core_catalog/bindings/image.lm2#L67044):**

  ```lm2
  image\jo_gif\jo_gif_start(input_filename input_width input_height input_repeat input_palSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [jo_gif.cpp:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L35) · [jo_gif.cpp:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_gif.ru.md#method-capi_004a3b6330597532).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)

- [`image\msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L73087)

  **Результат:** Ненулевое значение в случае успеха, 0 в случае ошибки.

  **Форма вызова [`msf_gif_begin`](../../docs/core_catalog/bindings/image.lm2#L73087):**

  ```lm2
  image\msf_gif\msf_gif_begin(input_handle input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [msf_gif.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-560)

  Источник: [msf_gif.h:114](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L114) · [msf_gif.h:119](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_a98b7ab22c3a203c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_begin](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L119)

- [`image\msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L73109)

  TO-FILE FUNCTIONS Эти function эквивалентны приведенным выше, но они записывают результаты в файл постепенно, вместо создания buffer в memory. Это может привести к снижению использования memory при сохранении больших изображений GIF, поскольку использование memory ограничено только размером одного frame и не зависит от количества frame. В настоящее время нет причин использовать их, если только вы не находитесь на платформе с ограниченным объемом memory. Если вы сомневаетесь в том, какой API использовать, сейчас вам следует использовать обычные (не файловые) function, описанные выше. Для удобства подпись MsfGifFileWriteFunc соответствует fwrite, поэтому вы можете использовать файл C API следующим образом: FILE * fp = fopen("MyGif.gif", "wb"); msf_gif_begin_to_file(&handle, width, height, (MsfGifFileWriteFunc) fwrite, (void *) fp); msf_gif_frame_to_file(...) msf_gif_end_to_file(&ручка); fзакрыть (фп); Если вы используете собственную function записи файла, вы должны позаботиться о том, чтобы возвращать те же значения, которые возвращает fwrite(). Обратите внимание, что все три function потенциально будут записывать данные в файл.

  **Форма вызова [`msf_gif_begin_to_file`](../../docs/core_catalog/bindings/image.lm2#L73109):**

  ```lm2
  image\msf_gif\msf_gif_begin_to_file(input_handle input_width input_height input_func input_filePointer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [msf_gif.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-667)

  Источник: [msf_gif.h:162](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L162) · [msf_gif.h:176](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_e2465970a924a42c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_begin_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L176)

- [`image\msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L73158)

  **Результат:** Блок memory, содержащий данные файла gif или NULL в случае ошибки.
  Вы несете ответственность за его освобождение через `msf_gif_free()`.

  **Форма вызова [`msf_gif_end`](../../docs/core_catalog/bindings/image.lm2#L73158):**

  ```lm2
  image\msf_gif\msf_gif_end(input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [msf_gif.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-634)

  Источник: [msf_gif.h:140](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L140) · [msf_gif.h:144](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_e362bf5394bf3291).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_end](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L144)

- [`image\msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L73167)

  **Форма вызова [`msf_gif_end_to_file`](../../docs/core_catalog/bindings/image.lm2#L73167):**

  ```lm2
  image\msf_gif\msf_gif_end_to_file(input_handle)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [msf_gif.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-684)

  Источник: [msf_gif.h:178](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L178) · [msf_gif.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_bfd93ef75c1c7915).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_end_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L178)

- [`image\msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L73137)

  **Результат:** Ненулевое значение в случае успеха, 0 в случае ошибки.

  **Форма вызова [`msf_gif_frame`](../../docs/core_catalog/bindings/image.lm2#L73137):**

  ```lm2
  image\msf_gif\msf_gif_frame(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [msf_gif.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-607)

  Источник: [msf_gif.h:121](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L121) · [msf_gif.h:138](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_3ceab790ef2a7849).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_frame](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L138)

- [`image\msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L73146)

  **Форма вызова [`msf_gif_frame_to_file`](../../docs/core_catalog/bindings/image.lm2#L73146):**

  ```lm2
  image\msf_gif\msf_gif_frame_to_file(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [msf_gif.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-673)

  Источник: [msf_gif.h:177](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L177) · [msf_gif.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_9736a133ad7c4c13).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_frame_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L177)

- [`image\msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L73062)

  **Форма вызова [`msf_gif_free`](../../docs/core_catalog/bindings/image.lm2#L73062):**

  ```lm2
  image\msf_gif\msf_gif_free(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [msf_gif.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=ru#line-659)

  Источник: [msf_gif.h:146](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L146) · [msf_gif.h:149](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_msf_gif.ru.md#method-capi_5cc2ad6823eafb44).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Репозиторий: msf_gif: msf_gif_free](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L149)

<a id="example-capi_004a3b6330597532"></a>
#### Шаблон вызова: `image\jo_gif_start`

Создание GIF 16 × 16, добавление кадра, завершение и проверка размеров заголовка GIF89a и конечного маркера.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_char_ptr: filename
        short: width
        short: height
        short: repeat
        int: palSize
        return: image\jo_gif\jo_gif_t
        run:
            return: image\jo_gif_start(filename width height repeat palSize)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `filename` | NUL-terminated path to a fresh isolated test output file, never an existing user document. |
| `width` | `16` — Frame width. |
| `height` | `16` — Frame height. |
| `repeat` | `0` — Loop forever according to the retained GIF API. |
| `palSize` | `32` — The declaration names this palSize, but the implementation consumes number of colors; use 32 colors. |

Условия этого примера:

- Use the by-value jo_gif_t result under the selected C header/build profile.
- The fixture observer must check fp is non-null, append one live 16x16 RGBA frame, finalize exactly once with jo_gif_end and then inspect the closed output file.
- The retained encoder writes native short dimension bytes directly, so this fixture uses the supported little-endian profile.
- The fixture owns and removes only its own temporary output file after checks.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Project returned jo_gif_t.width as int while retaining the same mutable struct instance for frame/end calls. | `16` |
| Read exactly the first six bytes of the completed GIF file. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[71, 73, 70, 56, 57, 97]` |
| Decode file header bytes 8..9 as little-endian height. | `16` |
| The last output byte after jo_gif_end is GIF trailer 0x3b. | `59` |

[Пример LMX](../../docs/core_catalog/bindings/media_jo_gif.help.lm2#L78) · [Проверка LMX](../../docs/core_catalog/bindings/media_jo_gif.help.lm2#L119)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_a98b7ab22c3a203c"></a>
#### Шаблон вызова: `image\msf_gif_begin`

Начало GIF 16 × 16 и проверка сформированного заголовка логического экрана GIF89a.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @image\msf_gif\MsfGifState: handle
        int: width
        int: height
        return: int
        run:
            return: image\msf_gif_begin(handle width height)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `handle` | Writable zero-initialized MsfGifState not already owning an active encoding. |
| `width` | `16` — Logical-screen width. |
| `height` | `16` — Logical-screen height. |

Условия этого примера:

- The fixture owns and finalizes the encoder with msf_gif_end, then releases any returned buffer with msf_gif_free.
- The retained header writes width/height bytes from native integers, so this concrete byte oracle requires the supported little-endian native profile.

Проверка ожидает нативный результат: `1`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read exactly the first six bytes of the completed GIF file. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[71, 73, 70, 56, 57, 97]` |
| Decode header bytes 6..7 as little-endian unsigned width. | `16` |
| Decode header bytes 8..9 as little-endian unsigned height. | `16` |

[Пример LMX](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2#L65) · [Проверка LMX](../../docs/core_catalog/bindings/graphics_msf_gif.help.lm2#L98)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-animation-data"></a>
### Память анимационных данных

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `webp_data`, `src`, `dst` | Описание массива байтов WebP; src читается при копировании, dst получает собственную копию. Clear освобождает данные выбранного описания. |

- [`image\WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L71220)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN).

  **Форма вызова [`WebPDataClear`](../../docs/core_catalog/bindings/image.lm2#L71220):**

  ```lm2
  image\libwebp\WebPDataClear(input_webp_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mux_types.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-74)

  Источник: [mux_types.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L72) · [mux_types.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_33279b1754e93e04).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L70608)

  Выделяет необходимое пространство для 'dst' и копирует содержимое 'src'. Возвращает true в случае успеха.

  **Форма вызова [`WebPDataCopy`](../../docs/core_catalog/bindings/image.lm2#L70608):**

  ```lm2
  image\libwebp\WebPDataCopy(input_src input_dst)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mux_types.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-83)

  Источник: [mux_types.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L81) · [mux_types.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7144bfcf73b1bf73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L71226)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN).

  **Форма вызова [`WebPDataInit`](../../docs/core_catalog/bindings/image.lm2#L71226):**

  ```lm2
  image\libwebp\WebPDataInit(input_webp_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mux_types.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux_types.h&lang=ru#line-66)

  Источник: [mux_types.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L65) · [mux_types.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux_types.h#L66)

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

- [`image\WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L71082)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPGetMuxVersion`](../../docs/core_catalog/bindings/image.lm2#L71082):**

  ```lm2
  image\libwebp\WebPGetMuxVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [muxinternal.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxinternal.c&lang=ru#line-45)

  Источник: [mux.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L98) · [mux.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_876e6ad063c417b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L70198)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxAssemble`](../../docs/core_catalog/bindings/image.lm2#L70198):**

  ```lm2
  image\libwebp\WebPMuxAssemble(input_mux input_assembled_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxedit.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-610)

  Источник: [mux.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L386) · [mux.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_92cd8b0256c94397).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L70562)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxCreate`](../../docs/core_catalog/bindings/image.lm2#L70562):**

  ```lm2
  image\libwebp\WebPMuxCreate(input_bitstream input_copy_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [mux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-140)

  Источник: [mux.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L130) · [mux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_4e495e7a65bdb14b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L70578)

  ------------------------------------------------------------------------------ Создайте мультиплексный object из данных WebP-RIFF.

  **Форма вызова [`WebPMuxCreateInternal`](../../docs/core_catalog/bindings/image.lm2#L70578):**

  ```lm2
  image\libwebp\WebPMuxCreateInternal(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxread.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-187)

  Источник: [muxread.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxread.c#L184) · [mux.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c67f2c99f5ae8dc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L71347)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxDelete`](../../docs/core_catalog/bindings/image.lm2#L71347):**

  ```lm2
  image\libwebp\WebPMuxDelete(input_mux)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxedit.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-65)

  Источник: [mux.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L118) · [mux.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_4ae08005508cae8b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L70142)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L70142):**

  ```lm2
  image\libwebp\WebPMuxDeleteChunk(input_mux input_fourcc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxedit.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-386)

  Источник: [muxedit.c:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L383) · [mux.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7b617a39a3d0712a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L70272)

  Удаляет frame из object мультиплексирования. nth=0 имеет особое значение — последняя позиция. parameter: mux - object (входной/выходной), из которого должен быть удален frame nth - (in) Позиция, из которой должен быть удален frame

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор равен NULL.
  WEBP_MUX_NOT_FOUND - . Если перед удалением в object мультиплексирования меньше n-ных frame.
  WEBP_MUX_OK - об успехе.

  **Форма вызова [`WebPMuxDeleteFrame`](../../docs/core_catalog/bindings/image.lm2#L70272):**

  ```lm2
  image\libwebp\WebPMuxDeleteFrame(input_mux input_nth)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxedit.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-391)

  Источник: [mux.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L275) · [mux.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b1f340c9d7d08b34).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L70866)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxGetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L70866):**

  ```lm2
  image\libwebp\WebPMuxGetAnimationParams(input_mux input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxread.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-515)

  Источник: [mux.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L312) · [mux.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_0d295b5817b0c8a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L70885)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxGetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L70885):**

  ```lm2
  image\libwebp\WebPMuxGetCanvasSize(input_mux input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxread.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-374)

  Источник: [mux.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L344) · [mux.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L356)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_2e8cb8d63b3f2d90).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L70850)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxGetChunk`](../../docs/core_catalog/bindings/image.lm2#L70850):**

  ```lm2
  image\libwebp\WebPMuxGetChunk(input_mux input_fourcc input_chunk_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxread.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-437)

  Источник: [mux.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L173) · [mux.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_52e3cd93051553c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L70904)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxGetFeatures`](../../docs/core_catalog/bindings/image.lm2#L70904):**

  ```lm2
  image\libwebp\WebPMuxGetFeatures(input_mux input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxread.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-381)

  Источник: [mux.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L359) · [mux.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_8f8c59b620975263).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L70925)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxGetFrame`](../../docs/core_catalog/bindings/image.lm2#L70925):**

  ```lm2
  image\libwebp\WebPMuxGetFrame(input_mux input_nth input_frame)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxread.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-494)

  Источник: [mux.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L257) · [mux.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_546caf516e3a1cb7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L71092)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxNew`](../../docs/core_catalog/bindings/image.lm2#L71092):**

  ```lm2
  image\libwebp\WebPMuxNew()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [mux.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-114)

  Источник: [mux.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L110) · [mux.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_98e2050dd796478f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L70829)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxNumChunks`](../../docs/core_catalog/bindings/image.lm2#L70829):**

  ```lm2
  image\libwebp\WebPMuxNumChunks(input_mux input_id input_num_elements)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxread.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxread.c&lang=ru#line-553)

  Источник: [mux.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L375) · [mux.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_553417cff9b70485).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L70256)

  Добавляет frame в конец object мультиплексирования. Примечания: (1)frame.id должен быть WEBP_CHUNK_ANMF (2) . Для установки неанимированного изображения вместо этого используйте WebPMuxSetImage(). (3) type отправляемого frame должен совпадать с type frame в мультиплексоре. (4) Поскольку WebP поддерживает только четные offset, любое нечетное offset будет привязано к четному местоположению с помощью: offset &= ~1 parameter: mux - object (входной/выходной), к которому должен быть добавлен frame frame - данные frame (in). Значение copy_data - (in)  1 указывает, что данные WILL будут скопированы в object мультиплексора, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxPushFrame`](../../docs/core_catalog/bindings/image.lm2#L70256):**

  ```lm2
  image\libwebp\WebPMuxPushFrame(input_mux input_frame input_copy_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxedit.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-275)

  Источник: [mux.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L236) · [mux.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b86c576fa2d14c62).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L70235)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxSetAnimationParams`](../../docs/core_catalog/bindings/image.lm2#L70235):**

  ```lm2
  image\libwebp\WebPMuxSetAnimationParams(input_mux input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxedit.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-336)

  Источник: [mux.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L300) · [mux.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L309)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_e2f8107d9aa69ed5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L70180)

  ------------------------------------------------------------------------------ Разные утилиты.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если мультиплексор NULL; или ширина или высота недействительны или выходят за пределы WEBP_MUX_OK — в случае успеха.

  **Форма вызова [`WebPMuxSetCanvasSize`](../../docs/core_catalog/bindings/image.lm2#L70180):**

  ```lm2
  image\libwebp\WebPMuxSetCanvasSize(input_mux input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxedit.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-357)

  Источник: [mux.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L323) · [mux.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_71108fe4dc023c97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L70163)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxSetChunk`](../../docs/core_catalog/bindings/image.lm2#L70163):**

  ```lm2
  image\libwebp\WebPMuxSetChunk(input_mux input_fourcc input_chunk_data input_copy_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxedit.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-189)

  Источник: [muxedit.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L186) · [mux.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_55e09cd02e043d3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L70219)

  Задаёт изображение без анимации в mux object. Примечание: все существующие изображения, включая frames, будут удалены. Parameters: mux - (in/out) object, в котором нужно задать изображение; bitstream - (in) может быть raw VP8/VP8L bitstream либо WebP-файлом с одним изображением без анимации; copy_data - (in) значение 1 означает обязательное копирование данных (WILL) в mux object, а значение 0 — отсутствие копирования. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPMuxAssemble().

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN). Условия запуска: WebP-файлы пользователя и параметры командной строки; выходные файлы задаются явными аргументами.

  **Форма вызова [`WebPMuxSetImage`](../../docs/core_catalog/bindings/image.lm2#L70219):**

  ```lm2
  image\libwebp\WebPMuxSetImage(input_mux input_bitstream input_copy_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxedit.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-244)

  Источник: [mux.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L219) · [mux.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7d7fc335f32bad84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L69283)

  **Форма вызова [`WebPNewInternal`](../../docs/core_catalog/bindings/image.lm2#L69283):**

  ```lm2
  image\libwebp\WebPNewInternal(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [muxedit.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fmuxedit.c&lang=ru#line-37)

  Источник: [mux.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/mux.h#L108) · [muxedit.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/mux/muxedit.c#L37)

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

- [`image\olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L73581)

  **Форма вызова [`olivec_frame`](../../docs/core_catalog/bindings/image.lm2#L73581):**

  ```lm2
  image\olive\olivec_frame(input_oc input_x input_y input_w input_h input_thiccness input_color)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [olive.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Folive%2Folive.c&lang=ru#line-574)

  Источник: [olive.c:421](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L421) · [olive.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/olive/olive.c#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_olive.ru.md#method-capi_e48062f17698344a).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Растеризация](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F) · [Репозиторий: olive: olivec_frame](https://github.com/tsoding/olive.c/blob/e2a3edb585ea643717f4f0d7f927ee83c9ec472c/olive.c#L421)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
