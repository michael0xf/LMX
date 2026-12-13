# Видео

Видео — библиотеки h264bsd, jo_mpeg, minih264, nestegg и pl_mpeg.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `video`.

Контейнер сначала разбирается на потоки и пакеты, после чего декодер получает сжатые данные и выдаёт кадры. Кодировщик выполняет обратную задачу: принимает кадры заданного формата и записывает сжатый поток.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| h264bsd | [Справка](../../docs/core_catalog/bindings/media_h264bsd.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L8) | Декодирование H.264 и скалярные операции кодовых слов в профиле без NEON. |
| jo_mpeg | [Справка](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_jo_mpeg.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2263) | Запись видеокадров в поток MPEG. |
| minih264 | [Справка](../../docs/core_catalog/bindings/media_minih264.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_minih264.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2284) | Кодирование H.264 с постоянной и временной памятью вызывающего после проверки параметров кадра. |
| nestegg | [Справка](../../docs/core_catalog/bindings/media_nestegg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2422) | Демультиплексирование WebM/Matroska и проверка заголовков контейнера без сетевого соединения. |
| pl_mpeg | [Справка](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L3116) | Демультиплексирование и декодирование потоков MPEG через явно заданные буферы и обработчики. |

## Содержание

- [Декодирование и кадры](#purpose-decoding)
- [Кодирование](#purpose-encoding)
- [Потоки и контейнеры](#purpose-demux)
- [Чтение и позиционирование](#purpose-input)
- [Контексты и параметры](#purpose-configuration)

<a id="purpose-decoding"></a>
## Декодирование и кадры

| Аргументы | Назначение и использование |
| --- | --- |
| `pStorage`, `self`, `context` | Состояние декодера и его текущая позиция/буферы кадров. |
| `pStrmData`, `data`, `pNalUnit`, `pSeqParamSet` | Входной поток или разобранные NAL/sequence-параметры H.264. |
| `frame`, `image`, `pOutput` | Декодированный кадр либо место для указателя на него; время жизни определяется состоянием декодера. |
| `dest`, `stride`, `width`, `height` | Буфер пикселей, шаг строки в байтах и размеры изображения в пикселях в функциях преобразования pl_mpeg. |
| `picId`, `isIdrPic`, `numErrMbs` | Идентификатор картинки, признак IDR и число macroblock с ошибками. |

- [`video\h264bsdAlloc`](../../docs/core_catalog/bindings/help/media_h264bsd.md#method-capi_5951aef988d939ad)

  **Форма вызова `h264bsdAlloc`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C:** [h264bsd_decoder.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1110)

  Источник: [h264bsd_decoder.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-88) · [Описание LMX: media_h264bsd.lmx:77](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_h264bsd.lmx&lang=ru#line-77)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_5951aef988d939ad).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:88 (h264bsd: h264bsdAlloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-88) · [Описание LMX: media_h264bsd.lmx:77](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fmedia_h264bsd.lmx&lang=ru#line-77)

- [`video\h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L1655)

  ------------------------------------------------------------------------------

  **Результат:** pointer на область memory для изображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L1655):**

  ```lm2
  video\h264bsd\h264bsdAllocateDpbImage(input_dpb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdAllocateDpbImage

  Функциональное описание:
  function выделения memory для изображения. Эта function на самом деле не выделяет никакой memory, но резервирует одну из позиций buffer для декодирования текущего изображения.

  </details>

  **Реализация C:** [h264bsd_dpb.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-878)

  Источник: [h264bsd_dpb.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-863) · [h264bsd_dpb.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-120) · [Адаптер LMX: video.lm2:1647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1647)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c493a317820c48d2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:120 (h264bsd: h264bsdAllocateDpbImage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-120) · [Адаптер LMX: video.lm2:1647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1647)

- [`video\h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L1186)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L1186):**

  ```lm2
  video\h264bsd\h264bsdCheckFrameNum(input_pStrmData input_maxFrameNum input_frameNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdCheckFrameNum

  Функциональное описание:
  Взгляните на значение frame_num из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

  Входы:
  pStrmData pointer на structure данных stream maxFrameNum

  Выходы:
  Здесь хранится значение frameNum.

  </details>

  **Реализация C:** [h264bsd_slice_header.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-791)

  Источник: [h264bsd_slice_header.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-768) · [h264bsd_slice_header.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-143) · [Адаптер LMX: video.lm2:1174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1174)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_81591d8beefe24c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L241)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка в маркировке эталонного изображения скользящего окна или frameNum, равное предыдущему опорному frame, использованному для эталонного изображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L241):**

  ```lm2
  video\h264bsd\h264bsdCheckGapsInFrameNum(input_dpb input_frameNum input_isRefPic input_gapsAllowed)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdCheckGapsInFrameNum

  Функциональное описание:
  function для проверки пробелов в frame_num и создания несуществующих (краткосрочных) эталонных изображений при необходимости. Эту function следует вызывать только для изображений, отличных от IDR.

  Входы:
  pointer dpb на structure данных dpb frameNum Номер frame текущего изображения isRefPic flag, указывающий, является ли текущее изображение опорным или неэталонным изображением gapsAllowed flag, указывающий активную позицию SPS о том, разрешать ли пропуски

  Выходы:
  dpb 'buffer', возможно, изменен путем вставки несуществующих изображений с процессом маркировки скользящего окна.

  </details>

  **Реализация C:** [h264bsd_dpb.c:1245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1245)

  Источник: [h264bsd_dpb.c:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1216) · [h264bsd_dpb.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-140) · [Адаптер LMX: video.lm2:228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-228)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_854002bebf34e96e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:140 (h264bsd: h264bsdCheckGapsInFrameNum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-140) · [Адаптер LMX: video.lm2:228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-228)

- [`video\h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1716)

  ------------------------------------------------------------------------------

  **Результат:** 1 найдена хотя бы одна допустимая комбинация SPS/PPS  0 не найдено допустимых комбинаций наборов параметров

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1716):**

  ```lm2
  video\h264bsd\h264bsdCheckValidParamSets(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdCheckValidParamSets

  Функциональное описание:
  Проверьте, есть ли какие-либо допустимые комбинации наборов parameter (SPS/PPS) exists.

  Входы:
  pStorage pointer на structure хранения

  </details>

  **Реализация C:** [h264bsd_decoder.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-864)

  Источник: [h264bsd_decoder.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-847) · [h264bsd_decoder.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-82) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_90e7a9011b0c9f94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:82 (h264bsd: h264bsdCheckValidParamSets)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-82) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

- [`video\h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L1514)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L1514):**

  ```lm2
  video\h264bsd\h264bsdConvertToBGRA(input_width input_height input_data input_pOutput)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdConvertToBGRA

  Функциональное описание:
  Преобразование декодированных данных изображения в format BGRA.
  BGRA — это цветовой format, наиболее часто используемый в Windows.
  В format BGRA используются пиксели u32, где MSB — альфа.
  Примечание* Хотя эта function доступна, она не сильно оптимизирована.
  Если возможно, вам следует использовать декодированные данные изображения напрямую.
  Эту function следует использовать только в том случае, если нет другого способа получить данные BGRA.

  Входы:
  ширина ширина изображения в пикселях высота высота изображения в пикселях данные pointer на декодированные данные изображения

  Выходы:
  pOutput pointer на buffer, куда будут записаны данные BGRA.

  </details>

  **Реализация C:** [h264bsd_decoder.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1244)

  Источник: [h264bsd_decoder.c:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1219) · [h264bsd_decoder.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-92) · [Адаптер LMX: video.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_98a5337727438e35).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:92 (h264bsd: h264bsdConvertToBGRA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-92) · [Адаптер LMX: video.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)

- [`video\h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L1524)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L1524):**

  ```lm2
  video\h264bsd\h264bsdConvertToRGBA(input_width input_height input_data input_pOutput)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdConvertToRGBA

  Функциональное описание:
  Преобразование декодированных данных изображения в format RGBA.
  RGBA — это цветовой format, наиболее часто используемый OpenGL.
  В format RGBA используются пиксели u32, где MSB — альфа.
  Примечание* Хотя эта function доступна, она не сильно оптимизирована.
  Если возможно, вам следует использовать непосредственно декодированные данные изображения.
  Эту function следует использовать только в том случае, если нет другого способа получить данные RGBA.

  Входы:
  ширина ширина изображения в пикселях высота высота изображения в пикселях данные pointer на декодированные данные изображения

  Выходы:
  pOutput pointer на buffer, куда будут записаны данные RGBA.

  </details>

  **Реализация C:** [h264bsd_decoder.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1163)

  Источник: [h264bsd_decoder.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1138) · [h264bsd_decoder.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-91) · [Адаптер LMX: video.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_264231cb63c00539).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:91 (h264bsd: h264bsdConvertToRGBA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-91) · [Адаптер LMX: video.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)

- [`video\h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L1534)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L1534):**

  ```lm2
  video\h264bsd\h264bsdConvertToYCbCrA(input_width input_height input_data input_pOutput)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdConvertToYCbCrA

  Функциональное описание:
  Преобразование декодированных данных изображения в format YCbCrA.
  YCbCrA — это format 4:4:4 , в котором используются пиксели u32, где MSB — альфа.
  Примечание* Хотя эта function доступна, она не сильно оптимизирована.
  Если возможно, вам следует использовать декодированные данные изображения напрямую.
  Эту function следует использовать только в том случае, если нет другого способа получить данные YCbCrA.

  Входы:
  ширина ширина изображения в пикселях высота высота изображения в пикселях данные pointer на декодированные данные изображения

  Выходы:
  pOutput pointer на buffer, куда будут записаны данные YCbCrA

  </details>

  **Реализация C:** [h264bsd_decoder.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1324)

  Источник: [h264bsd_decoder.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1300) · [h264bsd_decoder.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-93) · [Адаптер LMX: video.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_29584b41e7b9e2a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:93 (h264bsd: h264bsdConvertToYCbCrA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-93) · [Адаптер LMX: video.lm2:1503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1503)

- [`video\h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L709)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L709):**

  ```lm2
  video\h264bsd\h264bsdCroppingParams(input_pStorage input_croppingFlag input_left input_width input_top input_height)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: hh264bsdCroppingParams

  Функциональное описание:
  Получить parameter обрезки активного SPS

  Входы:
  pStorage pointer на structure хранения

  Выходы:
  croppingFlag flag, указывающий, присутствуют ли здесь parameter обрезки. leftOffset Здесь хранится offset обрезки влево в пикселях. Здесь хранится ширина изображения после обрезки. topOffset Здесь хранится верхнее offset обрезки в пикселях. Высота. Здесь хранится высота изображения после обрезки.

  </details>

  **Реализация C:** [h264bsd_decoder.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-970)

  Источник: [h264bsd_decoder.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-947) · [h264bsd_decoder.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-78) · [Адаптер LMX: video.lm2:697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-697)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_439d7a02394763d4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:78 (h264bsd: h264bsdCroppingParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-78) · [Адаптер LMX: video.lm2:697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-697)

- [`video\h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L731)

  ------------------------------------------------------------------------------

  **Результат:** H264BSD_RDY декодирование завершено, ничего особенного H264BSD_PIC_RDY декодирование изображения завершено H264BSD_HDRS_RDY активированы наборы параметров, можно прочитать такую информацию, как размеры изображения и т. д. H264BSD_ERROR ошибка при декодировании H264BSD_PARAM_SET_ERROR серьезная ошибка при декодировании, не удалось активировать наборы параметров

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L731):**

  ```lm2
  video\h264bsd\h264bsdDecode(input_pStorage input_byteStrm input_len input_picId input_readBytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdDecode

  Функциональное описание:
  Раскодируйте модуль NAL. Эта function вызывает другие модули для выполнения таких задач, как извлечение и декодирование блока NAL из наборов parameter декодирования stream byte, декодирование заголовка среза и данных слайса, скрытие ошибок в изображении, выполнение фильтрации деблокирования.

  Эта function содержит логику управления декодером верхнего уровня.

  Входы:
  pStorage pointer на structure данных storage byteStrm pointer на buffer stream, заданный приложением len длина buffer в byte picId идентификатор изображения, назначенный приложением

  Выходы:
  readBytes Здесь хранится количество byte, прочитанных из stream.

  </details>

  **Реализация C:** [h264bsd_decoder.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-152)

  Источник: [h264bsd_decoder.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-115) · [h264bsd_decoder.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-65) · [Адаптер LMX: video.lm2:714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-714)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c1b625c2f0adf553).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:65 (h264bsd: h264bsdDecode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-65) · [Адаптер LMX: video.lm2:714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-714)

- [`video\h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L1110)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L1110):**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombMapped(input_pStrmData input_value input_isIntra)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.3 function: h264bsdDecodeExpGolombMapped

  Функциональное описание:
  Декодируйте отображенный код Экспа-Голомба. Номер кода определяется h264bsdDecodeExpGolombUnsigned, а затем сопоставляется с codedBlockPattern либо для внутреннего, либо для внешнего макроблока. Сопоставление реализуется с помощью справочных таблиц, определенных в начале файла.

  Входы:
  pStrmData pointer на structure данных stream. isIntra flag, указывающий, должно ли использоваться внутреннее или внешнее сопоставление.

  Выходы:
  здесь хранится значение декодированного кодового слова

  </details>

  **Реализация C:** [h264bsd_vlc.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-302)

  Источник: [h264bsd_vlc.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-278) · [h264bsd_vlc.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=ru#line-57) · [Адаптер LMX: video.lm2:1098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1098)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_178837f759e78f26).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L802)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L802):**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombSigned(input_pStrmData input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.2 function: h264bsdDecodeExpGolombSigned

  Функциональное описание:
  Расшифруйте подписанный код Экспо-Голомба. Номер кода определяется h264bsdDecodeExpGolombUnsigned, а затем сопоставляется со signed представлением как

  символ = (-1)^(codeNum+1) * (codeNum+1)/2

  signed символы должны находиться в диапазоне [-2^31, 2^31 - 1]. Symbol -2^31 получается, когда codeNum 2^32, который не может быть выражен значением unsigned bit 32. Об этом сообщается как особый случай из h264bsdDecodeExpGolombUnsigned путем установки codeNum в BIG_CODE_NUM и возврата статуса HANTRO_NOK.

  Входы:
  pStrmData pointer на structure данных stream

  Выходы:
  здесь хранится значение декодированного кодового слова

  </details>

  **Реализация C:** [h264bsd_vlc.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-232)

  Источник: [h264bsd_vlc.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-203) · [h264bsd_vlc.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=ru#line-55) · [Адаптер LMX: video.lm2:792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-792)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_a0d615548b14b32e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L1094)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L1094):**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombTruncated(input_pStrmData input_value input_greaterThanOne)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.4 function: h264bsdDecodeExpGolombTruncated

  Функциональное описание:
  Декодируйте усеченный код Экспа-Голомба. flag greaterThanOne указывает диапазон декодируемого символа следующим образом:
  FALSE   ->  [0,1]
  TRUE    ->  [0,2^32-1]

  Если flag имеет значение false, декодирование выполняется путем чтения одного bit из stream с помощью h264bsdGetBits и сопоставления его с декодированным символом как символ = bit ? 0 : 1

  В противном случае, т. е. когда flag равен TRUE, номер кода определяется h264bsdDecodeExpGolombUnsigned и используется в качестве декодированного символа.

  Входы:
  pStrmData pointer на structure потоковых данных. flag greaterThanOne, указывающий, шире ли диапазон, чем [0,1]

  Outputs:
  здесь хранится значение декодированного кодового слова

  </details>

  **Реализация C:** [h264bsd_vlc.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-365)

  Источник: [h264bsd_vlc.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-333) · [h264bsd_vlc.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=ru#line-60) · [Адаптер LMX: video.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1081)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_79617c18407b9545).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L1076)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово, обратите внимание на исключение с BIG_CODE_NUM

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L1076):**

  ```lm2
  video\h264bsd\h264bsdDecodeExpGolombUnsigned(input_pStrmData input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.1 function: h264bsdDecodeExpGolombUnsigned

  Функциональное описание:
  Декодируйте unsigned код Экспа-Голомба. Это то же самое, что codeNum, используемый в других сопоставлениях кода Exp-Golomb. Номер кода (т.е. декодированный символ) определяется как

  codeNum = 2^leadingZeros - 1 + GetBits(leadingZeros)

  Обычные декодированные символы находятся в диапазоне [0, 2^32 - 2]. Symbol 2^32-1 , указанный BIG_CODE_NUM с return value HANTRO_OK.
  в то время как символ 2^32 обозначается BIG_CODE_NUM с return value HANTRO_NOK.  Эти два символа представляют собой особые случаи с длиной кода 65, т. е. 32 '0' bits, bit '1' и либо 0, либо 1, представленные bit 32.

  Символ 2^32 находится вне диапазона unsigned bit 32, но необходим для DecodeExpGolombSigned для выражения значения -2^31.

  Входы:
  pStrmData pointer на structure данных stream

  Выходы:
  Здесь хранится декодированное кодовое слово codeNum.

  </details>

  **Реализация C:** [h264bsd_vlc.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-105)

  Источник: [h264bsd_vlc.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.c&lang=ru#line-71) · [h264bsd_vlc.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vlc.h&lang=ru#line-53) · [Адаптер LMX: video.lm2:1066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1066)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_a886825cfffaf152).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

  <a id="scenario-more_systems_h264_golomb"></a>
  **Прочитать три числа из битового потока H.264**

  Код Экспоненциального Голомба записывает малые целые короткими цепочками битов. Поместим коды 1, 010 и 011 в один байт 0xA6.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_h264bsd.lm2"

  MoreSystemsH264Golomb:
      return: int
      run:
          []uchar: bytes := [0xa6]
          video\h264bsd\strmData_t: stream
          stream\pStrmBuffStart := @bytes[0]
          stream\pStrmCurrPos := @bytes[0]
          stream\bitPosInWord := 0
          stream\strmBuffSize := 1
          stream\strmBuffReadBits := 0
          uint:
              value := 99
              expected := 0
          while: expected < 3
              Standard\assert(video\h264bsd\h264bsdDecodeExpGolombUnsigned(@stream @value) = H264bsdNative\HANTRO_OK())
              Standard\assert(value = expected)
              expected += 1
          Standard\assert(stream\strmBuffReadBits = 7)
          Standard\assert(video\h264bsd\h264bsdGetBits(@stream 1) = 0)
          Standard\assert(stream\strmBuffReadBits = 8)
          Standard\puts("Exp-Golomb values = 0, 1, 2; bits = 7")
          return: 0
  ```

  Декодер последовательно получает 0, 1 и 2 и расходует семь битов. Последний нулевой бит остаётся непрочитанным.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_golomb.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_golomb.lm3&lang=ru&ref=main#line-1)

- [`video\h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L457)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка при декодировании макроблока

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L457):**

  ```lm2
  video\h264bsd\h264bsdDecodeMacroblock(input_pMb input_pMbLayer input_currImage input_dpb input_qpY input_mbNum input_constrainedIntraPredFlag input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdDecodeMacroblock

  Функциональное описание:
  Декодируйте один макроблок и запишите его в выходное изображение.

  Входы:
  pMb pointer на информацию, специфичную для макроблока mbLayer pointer на текущие данные макроблока из stream currImage pointer на выходное изображение dpb pointer на buffer декодированного изображения qpY pointer на срез QP
  mbNum         текущий номер макроблока constrainedIntraPred flag, указывающий, используются ли соседние промежуточные макроблоки во внутреннем прогнозировании

  Выходы:
  structure pMb обновляется текущим макроблоком. Декодированный макроблок currImage записывается в выходное изображение.

  </details>

  **Реализация C:** [h264bsd_macroblock_layer.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-965)

  Источник: [h264bsd_macroblock_layer.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-938) · [h264bsd_macroblock_layer.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-200) · [Адаптер LMX: video.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-434)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f127c7289ff61b3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L843)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK конец stream или ошибка в stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L843):**

  ```lm2
  video\h264bsd\h264bsdDecodeMacroblockLayer(input_pStrmData input_pMbLayer input_pMb input_sliceType input_numRefIdxActive)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdDecodeMacroblockLayer

  Функциональное описание:
  Анализировать информацию, специфичную для макроблока, из битового stream.

  Входы:
  pStrmData pointer на structure данных stream pMb pointer на structure хранения макроблоков sliceType type текущего слайса numRefIdxActive максимальный опорный index

  Выходы:
  pMbLayer хранит данные макроблока, проанализированные из stream.

  </details>

  **Реализация C:** [h264bsd_macroblock_layer.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-134)

  Источник: [h264bsd_macroblock_layer.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-112) · [h264bsd_macroblock_layer.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-191) · [Адаптер LMX: video.lm2:827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-827)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_1d8d36d391e6dd1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L858)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверная информация заголовка модуля NAL

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L858):**

  ```lm2
  video\h264bsd\h264bsdDecodeNalUnit(input_pStrmData input_pNalUnit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdDecodeNalUnit

  Функциональное описание:
  Декодирование информации заголовка модуля NAL

  Входы:
  pStrmData pointer на structure данных stream

  Выходы:
  Здесь хранится информация заголовка pNalUnit        NAL unit.

  </details>

  **Реализация C:** [h264bsd_nal_unit.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.c&lang=ru#line-69)

  Источник: [h264bsd_nal_unit.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.c&lang=ru#line-50) · [h264bsd_nal_unit.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_nal_unit.h&lang=ru#line-74) · [Адаптер LMX: video.lm2:848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-848)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6f60c16618fc31a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L578)

  ------------------------------------------------------------------------------

  **Результат:** количество заказов фотографий

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L578):**

  ```lm2
  video\h264bsd\h264bsdDecodePicOrderCnt(input_poc input_sps input_sliceHeader input_pNalUnit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdDecodePicOrderCnt

  Функциональное описание:
  Вычислить количество порядков изображений для изображения. function реализует вычисление всех type POC (0, 1  и 2), type получается из sps. См. стандарт для описания type POC и того, как вычисляется POC для каждого type.

  function возвращает минимальное количество порядков изображений в верхнем и нижнем field.

  Входы:
  pointer poc на предыдущие результаты pointer sps на набор parameter последовательности slicHeader pointer на заголовок текущего фрагмента, номер frame и другие parameter, необходимые для вычисления POC pNalUnit pointer на текущую структуру модуля NAL, function должна знать, является ли это изображением IDR, а также является ли это опорным изображением

  Выходы:
  Здесь хранятся результаты poc для расчета следующего POC.

  </details>

  **Реализация C:** [h264bsd_pic_order_cnt.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.c&lang=ru#line-80)

  Источник: [h264bsd_pic_order_cnt.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.c&lang=ru#line-50) · [h264bsd_pic_order_cnt.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_order_cnt.h&lang=ru#line-65) · [Адаптер LMX: video.lm2:565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-565)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f39c65f309ebcf44).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L892)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK сбой, неверная информация или конец stream MEMORY_ALLOCATION_ERROR для сбоя memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L892):**

  ```lm2
  video\h264bsd\h264bsdDecodePicParamSet(input_pStrmData input_pPicParamSet)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdDecodePicParamSet

  Функциональное описание:
  Декодируйте информацию о наборе parameter изображения из stream.

  function выделяет memory для
  - длины серий, если type карты группы срезов — 0
  - верхний левый и нижний правый array, если type карты 2
  - для идентификаторов групп срезов, если type карты 6

  Достоверность некоторой информации о сопоставлении группы срезов зависит от размеров изображения, которые здесь не известны. Поэтому достоверность необходимо проверить позже, в настоящее время на этапе активации набора parameter.

  Входы:
  pStrmData pointer на structure данных stream

  Выходы:
  Здесь хранится декодированная информация pPicParamSet.

  </details>

  **Реализация C:** [h264bsd_pic_param_set.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.c&lang=ru#line-90)

  Источник: [h264bsd_pic_param_set.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.c&lang=ru#line-59) · [h264bsd_pic_param_set.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_pic_param_set.h&lang=ru#line-74) · [Адаптер LMX: video.lm2:882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-882)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_be94eaeff1db64dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L822)

  ------------------------------------------------------------------------------

  **Результат:** numCoeffs по bit [4,11]  в случае успеха coeffMap по bit [16,31]  в случае успеха, это битовая карта, где каждый bit указывает, был ли соответствующий коэффициент нулевым (0) или ненулевым (1)
  HANTRO_NOK            end stream или ошибкой в stream)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L822):**

  ```lm2
  video\h264bsd\h264bsdDecodeResidualBlockCavlc(input_pStrmData input_coeffLevel input_nc input_maxNumCoeff)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: DecodeResidualBlockCavlc

  Функциональное описание:
  function для декодирования одного закодированного блока CAVLC. Это соответствует элементам синтаксиса residual_block_cavlc() в стандарте.

  Входы:
  pStrmData pointer на structure данных stream nc значение nC maxNumCoeff максимальное количество остаточных коэффициентов

  Выходы:
  coeffLevel хранит уровни декодированных коэффициентов.

  </details>

  **Реализация C:** [h264bsd_cavlc.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.c&lang=ru#line-749)

  Источник: [h264bsd_cavlc.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.c&lang=ru#line-724) · [h264bsd_cavlc.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_cavlc.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-807)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_020e9d6074e0b5d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L1006)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L1006):**

  ```lm2
  video\h264bsd\h264bsdDecodeSeiMessage(input_pStrmData input_pSeqParamSet input_pSeiMessage input_numSliceGroups)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdDecodeSeiMessage

  Функциональное описание:
  <++>
  Входы:
  <++>
  Выходы:
  <++>

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_sei.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.c&lang=ru#line-179)

  Источник: [h264bsd_sei.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.c&lang=ru#line-166) · [h264bsd_sei.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_sei.h&lang=ru#line-246) · [Адаптер LMX: video.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-993)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_797ef26fa893361f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L907)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK сбой, неверная информация или конец stream MEMORY_ALLOCATION_ERROR для сбоя memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L907):**

  ```lm2
  video\h264bsd\h264bsdDecodeSeqParamSet(input_pStrmData input_pSeqParamSet)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdDecodeSeqParamSet

  Функциональное описание:
  Декодировать информацию о наборе parameter последовательности из stream.

  function выделяет memory для array offsetForRefFrame, если type счетчика порядка изображений 1 и numRefFramesInPicOrderCntCycle больше нуля.

  Входы:
  pStrmData pointer на structure данных stream

  Выходы:
  Здесь хранится декодированная информация pSeqParamSet.

  </details>

  **Реализация C:** [h264bsd_seq_param_set.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=ru#line-84)

  Источник: [h264bsd_seq_param_set.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=ru#line-60) · [h264bsd_seq_param_set.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.h&lang=ru#line-81) · [Адаптер LMX: video.lm2:897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-897)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e90b532a937a7790).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L1047)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L1047):**

  ```lm2
  video\h264bsd\h264bsdDecodeSliceData(input_pStrmData input_pStorage input_currImage input_pSliceHeader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.1 Имя function: h264bsdDecodeSliceData

  Функциональное описание:
  Расшифруйте один фрагмент. function декодирует потоковые данные, т.е. макроблоки и возможные field skip_run. function h264bsdDecodeMacroblock вызывается для обработки всей остальной обработки, связанной с макроблоками.
  Сопоставление макроблока с группой срезов учитывается, когда определен следующий макроблок для обработки (function h264bsdNextMbAddress).

  Входы:
  pStrmData pointer на structure данных stream
  pStorage pointer на structure хранения. currImage pointer на текущее обработанное изображение, необходимое для внутреннего предсказания макроблоков. pSliceHeader pointer на заголовок слайса текущего слайса.

  Выходы:
  currImage Обработанные макроблоки записываются в текущий образ pStorage        mbStorage  Здесь обновляется structure каждого обработанного макроблока

  </details>

  **Реализация C:** [h264bsd_slice_data.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=ru#line-86)

  Источник: [h264bsd_slice_data.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=ru#line-56) · [h264bsd_slice_data.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.h&lang=ru#line-54) · [Адаптер LMX: video.lm2:1032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1032)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_9ba2b212d6e708d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L1223)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L1223):**

  ```lm2
  video\h264bsd\h264bsdDecodeSliceGroupMap(input_map input_pps input_sliceGroupChangeCycle input_picWidth input_picHeight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdDecodeSliceGroupMap

  Функциональное описание:
  function для декодирования макроблока в карту группы срезов. Создание различных type карт групп срезов осуществляется отдельными function, определенными выше. Подробную информацию о том, как вычисляются карты групп срезов, см. в стандарте.

  Входы:
  pps набор parameter активного изображения sliceGroupChangeCycle   slice_group_change_cycle
  picWidth                 ширина изображения в макроблоках picHeight высота изображения в макроблоках

  Выходы:
  Здесь хранится карта группы фрагментов карты

  </details>

  **Реализация C:** [h264bsd_slice_group_map.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.c&lang=ru#line-504)

  Источник: [h264bsd_slice_group_map.c:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.c&lang=ru#line-480) · [h264bsd_slice_group_map.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_group_map.h&lang=ru#line-53) · [Адаптер LMX: video.lm2:1211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1211)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_b543ee9a4291dc61).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L1027)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream или конец stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L1027):**

  ```lm2
  video\h264bsd\h264bsdDecodeSliceHeader(input_pStrmData input_pSliceHeader input_pSeqParamSet input_pPicParamSet input_pNalUnit)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdDecodeSliceHeader

  Функциональное описание:
  Декодируйте данные заголовка среза из stream.

  Входы:
  pStrmData pointer на structure данных stream pSeqParamSet pointer на активный набор parameter последовательности pPicParamSet pointer на активный набор parameter изображения pNalUnit pointer на текущую structure блока NAL

  Выходы:
  Здесь хранятся декодированные данные pSliceHeader.

  </details>

  **Реализация C:** [h264bsd_slice_header.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-96)

  Источник: [h264bsd_slice_header.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-74) · [h264bsd_slice_header.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-135) · [Адаптер LMX: video.lm2:1011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1011)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c50b0b5fcf92f1b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L1126)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream или конец stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L1126):**

  ```lm2
  video\h264bsd\h264bsdDecodeVuiParameters(input_pStrmData input_pVuiParameters)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdDecodeVuiParameters

  Функциональное описание:
  Декодируйте parameter VUI из stream. Подробности смотрите в стандарте.

  Входы:
  pStrmData pointer на structure данных stream

  Выходы:
  Здесь хранится декодированная информация pVuiParameters.

  </details>

  **Реализация C:** [h264bsd_vui.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.c&lang=ru#line-82)

  Источник: [h264bsd_vui.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.c&lang=ru#line-63) · [h264bsd_vui.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_vui.h&lang=ru#line-127) · [Адаптер LMX: video.lm2:1115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1115)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_1617ef3ec9108f8f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L1643)

  ------------------------------------------------------------------------------

  **Результат:** pointer на structure выходного изображения, NULL, если нет изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L1643):**

  ```lm2
  video\h264bsd\h264bsdDpbOutputPicture(input_dpb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdDpbOutputPicture

  Функциональное описание:
  function получения изображения следующего порядка отображения из output buffer.

  </details>

  **Реализация C:** [h264bsd_dpb.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1473)

  Источник: [h264bsd_dpb.c:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1460) · [h264bsd_dpb.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-143) · [Адаптер LMX: video.lm2:1635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1635)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_56edf3d82b3b6999).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:143 (h264bsd: h264bsdDpbOutputPicture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-143) · [Адаптер LMX: video.lm2:1635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1635)

- [`video\h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L320)

  **Форма вызова [`h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L320):**

  ```lm2
  video\h264bsd\h264bsdFilterPicture(input_image input_mb)
  ```

  **Реализация C — варианты исходников:** [h264bsd_deblocking.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=ru#line-575) · [h264bsd_deblocking.c:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=ru#line-1775)

  Источник: [h264bsd_deblocking.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-314)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_dc57902dcaabb57f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L1783)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L1783):**

  ```lm2
  video\h264bsd\h264bsdFlushBuffer(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdFlushBuffer

  Функциональное описание:
  Очистите buffer декодированного изображения, подробности см. в dpb.c.

  Входы:
  pStorage pointer на structure данных storage

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_decoder.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-834)

  Источник: [h264bsd_decoder.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-822) · [h264bsd_decoder.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-84) · [Адаптер LMX: video.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_3f1b68bc2b3b62eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:84 (h264bsd: h264bsdFlushBuffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-84) · [Адаптер LMX: video.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

- [`video\h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L1790)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L1790):**

  ```lm2
  video\h264bsd\h264bsdFree(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdFree

  Функциональное описание:
  Бесплатное storage для декодера

  Входы:
  pStorage pointer на structure хранения

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_decoder.c:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1133)

  Источник: [h264bsd_decoder.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1115) · [h264bsd_decoder.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-89) · [Адаптер LMX: video.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c7c21b60f0282daa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:89 (h264bsd: h264bsdFree)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-89) · [Адаптер LMX: video.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

- [`video\h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L757)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L757):**

  ```lm2
  video\h264bsd\h264bsdInit(input_pStorage input_noOutputReordering)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdInit

  Функциональное описание:
  Инициализируйте декодер.

  Входы:
  flag noOutputReordering, указывающий декодеру, что ему не нужно выполнять переупорядочение отображаемых изображений.

  Выходы:
  pStorage pointer на инициализированную structure хранения

  </details>

  **Реализация C:** [h264bsd_decoder.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-90)

  Источник: [h264bsd_decoder.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-71) · [h264bsd_decoder.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-64) · [Адаптер LMX: video.lm2:748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-748)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e999410b22010c2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:64 (h264bsd: h264bsdInit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-64) · [Адаптер LMX: video.lm2:748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-748)

- [`video\h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1724)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_TRUE конец изображения HANTRO_FALSE нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1724):**

  ```lm2
  video\h264bsd\h264bsdIsEndOfPicture(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdIsEndOfPicture

  Функциональное описание:
  Определите, находится ли декодер в конце изображения. Эта информация необходима для определения того, когда следует выполнять процессы деблокирующей фильтрации и маркировки опорного изображения.

  Если декодер обрабатывает первичные фрагменты, return value определяется путем проверки значения numDecodedMbs в storage. С другой стороны, если декодер обрабатывает избыточные фрагменты, numDecodedMbs может не содержать достоверной информацииa, и каждый макроблок необходимо проверять отдельно.

  Входы:
  pStorage pointer на structure хранения

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_storage.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-528)

  Источник: [h264bsd_storage.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-501) · [h264bsd_storage.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-161) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_244dbf9ddb9f073f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1732)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_TRUE новое изображение запускается HANTRO_FALSE не запускается

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1732):**

  ```lm2
  video\h264bsd\h264bsdIsStartOfPicture(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdIsStartOfPicture

  Функциональное описание:
  Определите, находится ли декодер в начале изображения. Эта информация необходима для принятия решения о том, следует ли вызывать function h264bsdActivateParamSets и h264bsdCheckGapsInFrameNum. function считает, что новое изображение начинается, если заголовки слайсов не были успешно декодированы для текущей единицы доступа.

  Входы:
  pStorage pointer на structure хранения

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_storage.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-486)

  Источник: [h264bsd_storage.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-463) · [h264bsd_storage.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-160) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4f267c23a1fa8cd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L1738)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L1738):**

  ```lm2
  video\h264bsd\h264bsdMatrixCoefficients(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdMatrixCoefficients

  Функциональное описание:
  Получите значение matrix_coefficients, полученное в данных VUI.

  Входы:
  pStorage pointer на structure хранения

  Выходы:
  значение matrix_coefficients, если получено 2, в противном случае (это значение по умолчанию)

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_decoder.c:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-928)

  Источник: [h264bsd_decoder.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-912) · [h264bsd_decoder.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-77) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_18db15f107ca08ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:77 (h264bsd: h264bsdMatrixCoefficients)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-77) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

- [`video\h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L692)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L692):**

  ```lm2
  video\h264bsd\h264bsdNextOutputPicture(input_pStorage input_picId input_isIdrPic input_numErrMbs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdNextOutputPicture

  Функциональное описание:
  Получить следующее выходное изображение в порядке отображения.

  Входы:
  pStorage pointer на structure данных storage

  Выходы:
  picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

  </details>

  **Реализация C:** [h264bsd_decoder.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-599)

  Источник: [h264bsd_decoder.c:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-577) · [h264bsd_decoder.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-69) · [Адаптер LMX: video.lm2:680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-680)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c063a63c80af8cae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:69 (h264bsd: h264bsdNextOutputPicture)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-69) · [Адаптер LMX: video.lm2:680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-680)

- [`video\h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L654)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L654):**

  ```lm2
  video\h264bsd\h264bsdNextOutputPictureBGRA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdNextOutputPictureRGBA

  Функциональное описание:
  Получите следующее выходное изображение в порядке отображения, преобразованное в BGRA.
  BGRA  — цветовой format, наиболее часто используемый Windows.

  Входы:
  pStorage pointer на structure данных storage

  Выходы:
  picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

  </details>

  **Реализация C:** [h264bsd_decoder.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-690)

  Источник: [h264bsd_decoder.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-668) · [h264bsd_decoder.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-71) · [Адаптер LMX: video.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_bf0a65bd2bc1c67e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:71 (h264bsd: h264bsdNextOutputPictureBGRA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-71) · [Адаптер LMX: video.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)

- [`video\h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L665)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L665):**

  ```lm2
  video\h264bsd\h264bsdNextOutputPictureRGBA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdNextOutputPictureRGBA

  Функциональное описание:
  Получите следующее выходное изображение в порядке отображения, преобразованное в RGBA.
  RGBA  — цветовой format, наиболее часто используемый OpenGL.

  Входы:
  pStorage pointer на structure данных storage

  Выходы:
  picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

  </details>

  **Реализация C:** [h264bsd_decoder.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-648)

  Источник: [h264bsd_decoder.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-626) · [h264bsd_decoder.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-70) · [Адаптер LMX: video.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f7978bacba2f298c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:70 (h264bsd: h264bsdNextOutputPictureRGBA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-70) · [Адаптер LMX: video.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)

- [`video\h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L676)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L676):**

  ```lm2
  video\h264bsd\h264bsdNextOutputPictureYCbCrA(input_pStorage input_picId input_isIdrPic input_numErrMbs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdNextOutputPictureYCbCrA

  Функциональное описание:
  Получите следующее выходное изображение в порядке отображения, преобразованное в YCbCrA.
  YCbCrA — это format 4:4:4 , в котором используются пиксели u32, где MSB — альфа.

  Входы:
  pStorage pointer на structure данных storage

  Выходы:
  picId Здесь будет храниться идентификатор изображения isIdrPic    IDR Здесь будет храниться flag изображения numErrMbs Здесь будет храниться количество скрытых макроблоков в изображении

  </details>

  **Реализация C:** [h264bsd_decoder.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-732)

  Источник: [h264bsd_decoder.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-710) · [h264bsd_decoder.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-72) · [Адаптер LMX: video.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_15de9c4d105ffd52).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:72 (h264bsd: h264bsdNextOutputPictureYCbCrA)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-72) · [Адаптер LMX: video.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-642)

- [`video\h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L1746)

  ------------------------------------------------------------------------------

  **Результат:** ширина изображения 0, если наборы parameter еще не активированы

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L1746):**

  ```lm2
  video\h264bsd\h264bsdPicHeight(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdPicHeight

  Функциональное описание:
  Получить высоту изображения в макроблоках

  Входы:
  pStorage pointer на structure данных storage

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_decoder.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-806)

  Источник: [h264bsd_decoder.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-787) · [h264bsd_decoder.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-75) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_286216f5492e4d39).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:75 (h264bsd: h264bsdPicHeight)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-75) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

- [`video\h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L1754)

  ------------------------------------------------------------------------------

  **Результат:** ширина изображения 0, если наборы parameter еще не активированы

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L1754):**

  ```lm2
  video\h264bsd\h264bsdPicWidth(input_pStorage)
  ```

  <a id="worked-capi_6d5be7998ad2af01"></a>
  **Пример на LMX · `h264bsdPicWidth`**

  Соберём входные данные для `h264bsdPicWidth` в одном описании метода.

  ```lm2
  ReadH264bsdPicWidth:
      @video\h264bsd\storage_t: pStorage
      return: video\h264bsd\u32
      run:
          return: video\h264bsd\h264bsdPicWidth(pStorage)
  ```

  При вызове `run` получим значение типа `u32`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdPicWidth

  Функциональное описание:
  Получить ширину изображения в макроблоках

  Входы:
  pStorage pointer на structure данных storage

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_decoder.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-771)

  Источник: [h264bsd_decoder.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-752) · [h264bsd_decoder.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-74) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6d5be7998ad2af01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:74 (h264bsd: h264bsdPicWidth)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-74) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

- [`video\h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L1760)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L1760):**

  ```lm2
  video\h264bsd\h264bsdProfile(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdProfile

  Функциональное описание:
  Получить информацию профиля от активного SPS

  Входы:
  pStorage pointer на structure хранения

  Выходы:
  profile — текущий profile

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_decoder.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1084)

  Источник: [h264bsd_decoder.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1070) · [h264bsd_decoder.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-86) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_615725e872c3fa2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:86 (h264bsd: h264bsdProfile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-86) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

- [`video\h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L637)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L637):**

  ```lm2
  video\h264bsd\h264bsdSampleAspectRatio(input_pStorage input_sarWidth input_sarHeight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdSampleAspectRatio

  Функциональное описание:
  Получить соотношение сторон, полученное в данных VUI.

  Входы:
  pStorage pointer на structure хранения

  Выходы:
  sarWidth образец соотношения сторон, высота sarHeight образец соотношения сторон, ширина

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_decoder.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1019)

  Источник: [h264bsd_decoder.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-1003) · [h264bsd_decoder.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-80) · [Адаптер LMX: video.lm2:629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-629)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_183b82f896aae20d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:80 (h264bsd: h264bsdSampleAspectRatio)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-80) · [Адаптер LMX: video.lm2:629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-629)

- [`video\h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L361)

  ------------------------------------------------------------------------------

  **Результат:** нет
  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L361):**

  ```lm2
  video\h264bsd\h264bsdSetCurrImageMbPointers(input_image input_mbNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.5 function: h264bsdSetCurrImageMbPointers

  Функциональное описание:
  Установите pointer яркости и цветности в image_t для текущего MB.

  Входы:
  изображение Текущее изображение mbNum номер текущего изображения MB

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_util.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-265)

  Источник: [h264bsd_util.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-248) · [h264bsd_util.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-176) · [Адаптер LMX: video.lm2:353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-353)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_01bb584f85f220df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L1811)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L1811):**

  ```lm2
  video\h264bsd\h264bsdShutdown(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdShutdown

  Функциональное описание:
  Завершите работу instance декодера. function освобождает всю память, выделенную для instance декодера.

  Входы:
  pStorage pointer на structure данных storage

  </details>

  **Реализация C:** [h264bsd_decoder.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-534)

  Источник: [h264bsd_decoder.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-517) · [h264bsd_decoder.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-67) · [Адаптер LMX: video.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f9ff8ff378b7025d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:67 (h264bsd: h264bsdShutdown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-67) · [Адаптер LMX: video.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

- [`video\h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L1774)

  ------------------------------------------------------------------------------

  **Результат:** 1   video_full_range_flag получен и значение 1
  0   в противном случае

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L1774):**

  ```lm2
  video\h264bsd\h264bsdVideoRange(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdVideoRange

  Функциональное описание:
  Получите значение video_full_range_flag, полученное в данных VUI.

  Входы:
  pStorage pointer на structure хранения

  </details>

  **Реализация C:** [h264bsd_decoder.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-893)

  Источник: [h264bsd_decoder.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.c&lang=ru#line-877) · [h264bsd_decoder.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-76) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_2dfffe7cd461e528).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_decoder.h:76 (h264bsd: h264bsdVideoRange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_decoder.h&lang=ru#line-76) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

- [`video\h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L333)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L333):**

  ```lm2
  video\h264bsd\h264bsdWriteMacroblock(input_image input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdWriteMacroblock

  Функциональное описание:
  Запишите в изображение один макроблок. Компоненты яркости и цветности будут записаны одновременно.

  Входы:
  pointer данных на данные макроблока, которые необходимо записать, значения 256 для яркости, за которыми следуют значения 64 для обоих компонентов цветности

  Выходы:
  pointer изображения на изображение, куда будет записан макроблок

  </details>

  **Реализация C:** [h264bsd_image.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=ru#line-81)

  Источник: [h264bsd_image.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=ru#line-61) · [h264bsd_image.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.h&lang=ru#line-61) · [Адаптер LMX: video.lm2:325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-325)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d31a2e527fceba26).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L378)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L378):**

  ```lm2
  video\h264bsd\h264bsdWriteOutputBlocks(input_image input_mbNum input_data input_residual)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdWriteOutputBlocks

  Функциональное описание:
  Запишите в изображение один макроблок. Прогноз для макроблока и остатка даются отдельно и будут объединены при записи данных в изображение.

  Входы:
  pointer данных на данные прогнозирования макроблока, значения 256 для яркости, за которыми следуют значения 64 для обоих компонентов цветности. mbNum номер остаточного pointer макроблока на остаточные данные, array 16 16-element для яркости, за которыми следуют array 4 16-element для обоих компонентов цветности.

  Выходы:
  pointer изображения на изображение, куда будут записаны данные

  </details>

  **Реализация C:** [h264bsd_image.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=ru#line-172)

  Источник: [h264bsd_image.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.c&lang=ru#line-147) · [h264bsd_image.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_image.h&lang=ru#line-64) · [Адаптер LMX: video.lm2:366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-366)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_15865c2a605ca3ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L2731)

  Seek to `offset.` Stream будет искать прямое offset. Должен использоваться для поиска начала кластера; синтаксический анализатор не сможет понять другие offset.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L2731):**

  ```lm2
  video\nestegg\nestegg_offset_seek(input_context input_offset)
  ```

  **Реализация C:** [nestegg.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2869)

  Источник: [nestegg.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-272) · [Адаптер LMX: video.lm2:2721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2721) · [nestegg.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-279) · [Адаптер LMX: video.lm2:2721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2721)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_b8c46b23489e6e1d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:279 (nestegg: nestegg_offset_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-279) · [Адаптер LMX: video.lm2:2721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2721)

- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L3032)

  Запросить статус ключевого кадра для данного packet.

  **Результат:** #NESTEGG_PACKET_HAS_KEYFRAME_FALSE packet не содержит ключевых кадров.
  #NESTEGG_PACKET_HAS_KEYFRAME_TRUE packet содержит ключевые кадры.
  #NESTEGG_PACKET_HAS_KEYFRAME_UNKNOWN Неизвестное содержимое ключевого кадра packet.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L3032):**

  ```lm2
  video\nestegg\nestegg_packet_has_keyframe(input_packet)
  ```

  **Реализация C:** [nestegg.c:3775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3775)

  Источник: [nestegg.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-425) · [Адаптер LMX: video.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3013) · [nestegg.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-431) · [Адаптер LMX: video.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3013)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_f1fc0486dabc6791).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:431 (nestegg: nestegg_packet_has_keyframe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-431) · [Адаптер LMX: video.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3013)

- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2669)

  Считайте общее количество frame для дорожки, не затрагивая текущее состояние анализатора.\ Это необходимо вызывать перед любым вызовом nestegg_read_packet!

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2669):**

  ```lm2
  video\nestegg\nestegg_read_total_frames_count(input_context input_frames_out)
  ```

  **Реализация C:** [nestegg.c:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-4235)

  Источник: [nestegg.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-413) · [Адаптер LMX: video.lm2:2659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2659) · [nestegg.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-419) · [Адаптер LMX: video.lm2:2659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2659)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_2aefd2c70e0dc63b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:419 (nestegg: nestegg_read_total_frames_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-419) · [Адаптер LMX: video.lm2:2659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2659)

- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2870)

  Поиск от `track` до `tstamp.` Поиск в stream завершится в самой ранней ключевой точке stream, в момент `tstamp.` или раньше. Другие дорожки в stream будут выводить packet с неуказанными, но близкими timestamp.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2870):**

  ```lm2
  video\nestegg\nestegg_track_seek(input_context input_track input_tstamp)
  ```

  **Реализация C:** [nestegg.c:2888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2888)

  Источник: [nestegg.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-281) · [Адаптер LMX: video.lm2:2858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2858) · [nestegg.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-289) · [Адаптер LMX: video.lm2:2858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2858)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_3e7869317e00aff3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:289 (nestegg: nestegg_track_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-289) · [Адаптер LMX: video.lm2:2858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2858)

- [`video\plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L3794)

  Декодируйте и верните один "frame" аудио и увеличьте внутреннее время на (PLM_AUDIO_SAMPLES_PER_FRAME/частота выборки) секунд. Возвращенный samples_t действителен до следующего вызова plm_audio_decode() или до уничтожения аудиодекодера.

  **Форма вызова [`plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L3794):**

  ```lm2
  video\pl_mpeg\plm_audio_decode(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3954) · [Адаптер LMX: video.lm2:3786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3786)

  Источник: [pl_mpeg.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-803) · [Адаптер LMX: video.lm2:3786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3786) · [pl_mpeg.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-808) · [Адаптер LMX: video.lm2:3786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3786)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_95a5e52f740a3bf3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:808 (pl_mpeg: plm_audio_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-808) · [Адаптер LMX: video.lm2:3786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3786)

- [`video\plm_decode`](../../docs/core_catalog/bindings/video.lm2#L3419)

  Переведите внутренний таймер на несколько секунд и декодируйте видео/аудио до этого времени. Это вызовет video_decode_callback и audio_decode_callback любое количество раз. Пропуск frame не реализован, т.е. будет декодировано все до текущего момента.

  **Форма вызова [`plm_decode`](../../docs/core_catalog/bindings/video.lm2#L3419):**

  ```lm2
  video\pl_mpeg\plm_decode(input_self input_seconds)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1132) · [Адаптер LMX: video.lm2:3410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3410)

  Источник: [pl_mpeg.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-417) · [Адаптер LMX: video.lm2:3410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3410) · [pl_mpeg.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-422) · [Адаптер LMX: video.lm2:3410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3410)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_aa7d79717a64849e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:422 (pl_mpeg: plm_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-422) · [Адаптер LMX: video.lm2:3410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3410)

- [`video\plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L4051)

  Декодируйте и возвращайте один аудиокадр. Возвращает NULL, если ни один frame не может быть декодирован (либо из-за того, что источник закончился, либо из-за повреждения данных). Если вы хотите декодировать только аудио, вам следует отключить видео с помощью plm_set_video_enabled(). Возвращенный plm_samples_t действителен до следующего вызова plm_decode_audio() или до вызова plm_destroy().

  **Форма вызова [`plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L4051):**

  ```lm2
  video\pl_mpeg\plm_decode_audio(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1210) · [Адаптер LMX: video.lm2:4043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4043)

  Источник: [pl_mpeg.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-434) · [Адаптер LMX: video.lm2:4043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4043) · [pl_mpeg.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-440) · [Адаптер LMX: video.lm2:4043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4043)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1c6c3518f9407bc7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:440 (pl_mpeg: plm_decode_audio)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-440) · [Адаптер LMX: video.lm2:4043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4043)

- [`video\plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L4039)

  Декодируйте и возвращайте один видеокадр. Возвращает NULL, если ни один frame не может быть декодирован (либо из-за того, что источник закончился, либо из-за повреждения данных). Если вы хотите декодировать только видео, вам следует отключить звук с помощью plm_set_audio_enabled(). Возвращенный plm_frame_t действителен до следующего вызова plm_decode_video() или до вызова plm_destroy().

  **Форма вызова [`plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L4039):**

  ```lm2
  video\pl_mpeg\plm_decode_video(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1191) · [Адаптер LMX: video.lm2:4031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4031)

  Источник: [pl_mpeg.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-425) · [Адаптер LMX: video.lm2:4031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4031) · [pl_mpeg.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-431) · [Адаптер LMX: video.lm2:4031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4031)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f4c6954f369e424b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:431 (pl_mpeg: plm_decode_video)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-431) · [Адаптер LMX: video.lm2:4031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4031)

- [`video\plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L3909)

  Декодируйте и верните следующий packet. Возвращенный packet_t действителен до следующего вызова plm_demux_decode() или до уничтожения демультиплексора.

  **Форма вызова [`plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L3909):**

  ```lm2
  video\pl_mpeg\plm_demux_decode(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2175) · [Адаптер LMX: video.lm2:3901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3901)

  Источник: [pl_mpeg.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-664) · [Адаптер LMX: video.lm2:3901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3901) · [pl_mpeg.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-667) · [Адаптер LMX: video.lm2:3901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3901)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_220995e7c0276685).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:667 (pl_mpeg: plm_demux_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-667) · [Адаптер LMX: video.lm2:3901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3901)

- [`video\plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L3305)

  Найдите packet указанного type с номером PTS незадолго до указанного времени. Если force_intra — это TRUE, будут учитываться только packet, содержащие внутренний frame — это имеет смысл только в том случае, если type PLM_DEMUX_PACKET_VIDEO_1. Обратите внимание, что указанное время считается основанным на 0, независимо от первого PTS в источнике данных.

  **Форма вызова [`plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L3305):**

  ```lm2
  video\pl_mpeg\plm_demux_seek(input_self input_time input_type input_force_intra)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2032) · [Адаптер LMX: video.lm2:3289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3289)

  Источник: [pl_mpeg.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-642) · [Адаптер LMX: video.lm2:3289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3289) · [pl_mpeg.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-648) · [Адаптер LMX: video.lm2:3289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3289)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_90e1f437cf511582).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:648 (pl_mpeg: plm_demux_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-648) · [Адаптер LMX: video.lm2:3289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3289)

- [`video\plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L3356)

  **Форма вызова [`plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L3356):**

  ```lm2
  video\pl_mpeg\plm_frame_to_abgr(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3646 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3646) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  Источник: [pl_mpeg.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-752) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_b1002f651a6d421f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:752 (pl_mpeg: plm_frame_to_abgr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-752) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

- [`video\plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L3363)

  **Форма вызова [`plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L3363):**

  ```lm2
  video\pl_mpeg\plm_frame_to_argb(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3645 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3645) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  Источник: [pl_mpeg.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-751) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2855ef61a6a164ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:751 (pl_mpeg: plm_frame_to_argb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-751) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

- [`video\plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L3370)

  **Форма вызова [`plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L3370):**

  ```lm2
  video\pl_mpeg\plm_frame_to_bgr(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3642 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3642) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  Источник: [pl_mpeg.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-748) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_69a55a427504b5d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:748 (pl_mpeg: plm_frame_to_bgr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-748) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

- [`video\plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L3377)

  **Форма вызова [`plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L3377):**

  ```lm2
  video\pl_mpeg\plm_frame_to_bgra(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3644 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3644) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  Источник: [pl_mpeg.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-750) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_5008a17da6722f8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:750 (pl_mpeg: plm_frame_to_bgra)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-750) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

- [`video\plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L3388)

  Преобразуйте данные YCrCb frame в чередующиеся данные RGB. stride определяет ширину buffer назначения в byte. Т.е. количество byte от одной строки к другой. stride должен быть не менее (frame->width * bytes_per_pixel). buffer, на который указывает *dest, должен иметь размер не менее (stride * frame->высота). Обратите внимание, что альфа-компонент buffer назначения всегда остается нетронутым.

  **Форма вызова [`plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L3388):**

  ```lm2
  video\pl_mpeg\plm_frame_to_rgb(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3641 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3641) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  Источник: [pl_mpeg.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-740) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348) · [pl_mpeg.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-747) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_28c98a79871b5fe4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:747 (pl_mpeg: plm_frame_to_rgb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-747) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  <a id="scenario-more_systems_plmpeg_yuv_rgb"></a>
  **Преобразовать плоскости яркости и цвета в RGB**

  Кадр YCbCr хранит яркость отдельно от цветовых разностей. Создадим четыре серых пикселя: две крайние яркости 16 и 235, цветовые компоненты по 128.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsPlmpegYuvRgb:
      return: int
      run:
          []uchar:
              luma := [16 235 16 235]
              cb := [128]
              cr := [128]
          [12]uchar: rgb
          video\pl_mpeg\plm_frame_t: frame
          Standard\memset(@frame 0 sizeof(frame))
          frame\width := 2
          frame\height := 2
          frame\y\width := 2
          frame\y\height := 2
          frame\y\data := @luma[0]
          frame\cb\width := 1
          frame\cb\height := 1
          frame\cb\data := @cb[0]
          frame\cr\width := 1
          frame\cr\height := 1
          frame\cr\data := @cr[0]
          video\pl_mpeg\plm_frame_to_rgb(@frame @rgb[0] 6)
          int: i := 0
          while: i < 4
              int: expected := 0
              if: i % 2 != 0
                  expected := 254
              int: channel := 0
              while: channel < 3
                  Standard\assert(rgb[3 * i + channel] = expected)
                  channel += 1
              i += 1
          Standard\puts("YCbCr -> RGB: black 0, white 254")
          return: 0
  ```

  Преобразование даёт чёрные пиксели (0, 0, 0) и белые (254, 254, 254). Значение 254 возникает при целочисленном округлении преобразования.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.lm3&lang=ru&ref=main#line-1)

- [`video\plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L3395)

  **Форма вызова [`plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L3395):**

  ```lm2
  video\pl_mpeg\plm_frame_to_rgba(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3643 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3643) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  Источник: [pl_mpeg.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-749) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1da46370362eaf4c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:749 (pl_mpeg: plm_frame_to_rgba)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-749) · [Адаптер LMX: video.lm2:3348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3348)

- [`video\plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3951)

  Получите частоту frame видеопотока в frame в секунду.

  **Форма вызова [`plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3951):**

  ```lm2
  video\pl_mpeg\plm_get_framerate(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1058) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

  Источник: [pl_mpeg.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-341) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931) · [pl_mpeg.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-343) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_e102b3d5fc5245b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:343 (pl_mpeg: plm_get_framerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-343) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

- [`video\plm_seek`](../../docs/core_catalog/bindings/video.lm2#L3437)

  Ищите указанное время, зажатое между 0 -- длительность. Это можно использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending. Если seek_exact равен TRUE, будет выполнен поиск точного времени, в противном случае будет выполнен поиск последнего внутреннего frame непосредственно перед желаемым временем.

  **Форма вызова [`plm_seek`](../../docs/core_catalog/bindings/video.lm2#L3437):**

  ```lm2
  video\pl_mpeg\plm_seek(input_self input_time input_seek_exact)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ищите указанное время, зажатое между 0 -- длительность. Это можно использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending. Если seek_exact равен TRUE, будет выполнен поиск точного времени, в противном случае будет выполнен поиск последнего внутреннего frame непосредственно перед желаемым временем.

  Точный поиск может быть медленным, поскольку все frame до искомого должны быть декодированы поверх предыдущего внутреннего frame. Если поиск увенчается успехом, эта function вызовет video_decode_callback ровно один раз с целевым frame. Если звук включен, он также будет вызывать audio_decode_callback любое количество раз, пока audio_lead_time не будет удовлетворен.

  Возвращает TRUE, если поиск удался, или FALSE, если frame не найден.

  </details>

  **Реализация в заголовке:** [pl_mpeg.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1330) · [Адаптер LMX: video.lm2:3424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3424)

  Источник: [pl_mpeg.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-443) · [Адаптер LMX: video.lm2:3424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3424) · [pl_mpeg.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-456) · [Адаптер LMX: video.lm2:3424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3424)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f2ba0036b618aae1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:456 (pl_mpeg: plm_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-456) · [Адаптер LMX: video.lm2:3424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3424)

- [`video\plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L3452)

  Аналогично plm_seek(), но не вызывает video_decode_callback, audio_decode_callback  и не предпринимает никаких попыток синхронизации звука. Возвращает найденный frame или NULL, если frame не найден.

  **Форма вызова [`plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L3452):**

  ```lm2
  video\pl_mpeg\plm_seek_frame(input_self input_time input_seek_exact)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1275) · [Адаптер LMX: video.lm2:3441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3441)

  Источник: [pl_mpeg.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-459) · [Адаптер LMX: video.lm2:3441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3441) · [pl_mpeg.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-463) · [Адаптер LMX: video.lm2:3441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3441)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_14d9f1531c40c96c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:463 (pl_mpeg: plm_seek_frame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-463) · [Адаптер LMX: video.lm2:3441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3441)

- [`video\plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3505)

  Установите callback для декодированных аудиосэмплов, используемых с plm_decode(). Если callback не установлен, аудиоданные будут игнорироваться и не декодироваться. parameter *user будет передан в ваш callback.

  **Форма вызова [`plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3505):**

  ```lm2
  video\pl_mpeg\plm_set_audio_decode_callback(input_self input_fp input_user)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1127) · [Адаптер LMX: video.lm2:3495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3495)

  Источник: [pl_mpeg.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-410) · [Адаптер LMX: video.lm2:3495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3495) · [pl_mpeg.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-414) · [Адаптер LMX: video.lm2:3495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3495)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_977bdad319c83b6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:414 (pl_mpeg: plm_set_audio_decode_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-414) · [Адаптер LMX: video.lm2:3495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3495)

- [`video\plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3520)

  Установите callback для декодированных видеокадров, используемых с помощью plm_decode(). Если callback не установлен, видеоданные будут игнорироваться и не декодироваться. parameter *user будет передан в ваш callback.

  **Форма вызова [`plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3520):**

  ```lm2
  video\pl_mpeg\plm_set_video_decode_callback(input_self input_fp input_user)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1122) · [Адаптер LMX: video.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3510)

  Источник: [pl_mpeg.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-403) · [Адаптер LMX: video.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3510) · [pl_mpeg.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-407) · [Адаптер LMX: video.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3510)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f3f3fd7d4a3f17e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:407 (pl_mpeg: plm_set_video_decode_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-407) · [Адаптер LMX: video.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3510)

- [`video\plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L4126)

  Декодируйте и верните один frame видео и увеличьте внутреннее время на 1/частоту frame в секундах. Возвращенный frame_t действителен до следующего вызова plm_video_decode() или до уничтожения видеодекодера.

  **Форма вызова [`plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L4126):**

  ```lm2
  video\pl_mpeg\plm_video_decode(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2855) · [Адаптер LMX: video.lm2:4119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4119)

  Источник: [pl_mpeg.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-733) · [Адаптер LMX: video.lm2:4119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4119) · [pl_mpeg.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-737) · [Адаптер LMX: video.lm2:4119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4119)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_290974573333634c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:737 (pl_mpeg: plm_video_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-737) · [Адаптер LMX: video.lm2:4119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4119)

- [`video\plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L4077)

  Получите частоту frame в frame в секунду.

  **Форма вызова [`plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L4077):**

  ```lm2
  video\pl_mpeg\plm_video_get_framerate(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2806) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071)

  Источник: [pl_mpeg.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-692) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071) · [pl_mpeg.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-694) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_750e93cb9e6d0a73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:694 (pl_mpeg: plm_video_get_framerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-694) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071)

<a id="purpose-encoding"></a>
## Кодирование

До кодирования задайте размеры и формат кадра и подготовьте память кодировщика. Для minih264 отдельно вычисляются размеры постоянного состояния и временной рабочей памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `enc`, `scratch`, `run_param` | Состояние H.264 encoder, его рабочая память и параметры кодирования текущего кадра. |
| `frame` | Входной кадр с указателями на YUV-плоскости и их шагами строк. |
| `coded_data`, `sizeof_coded_data` | Место для адреса закодированных данных и их размера в байтах. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2379)

  Кодирование одного видеокадра

  **Результат:** -ноль в случае успеха
  -error code (H264E_STATUS_*), в случае неудачи

  **Форма вызова [`H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2379):**

  ```lm2
  video\minih264\H264E_encode(input_enc input_scratch input_run_param input_frame input_coded_data input_sizeof_coded_data)
  ```

  <a id="worked-capi_dc0749b163baf200"></a>
  **Пример на LMX · `H264E_encode`**

  Сверим ответ `H264E_encode` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := video\minih264\H264E_encode(enc scratch run_param frame coded_data sizeof_coded_data)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  output buffer находится в рабочей области RAM.

  </details>

  **Реализация в заголовке:** [minih264e.h:11464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11464) · [Адаптер LMX: video.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362)

  Источник: [minih264e.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-282) · [Адаптер LMX: video.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362) · [minih264e.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-291) · [Адаптер LMX: video.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_dc0749b163baf200).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: minih264e.h:291 (minih264: H264E_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-291) · [Адаптер LMX: video.lm2:2362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2362)

<a id="purpose-demux"></a>
## Потоки и контейнеры

| Аргументы | Назначение и использование |
| --- | --- |
| `self`, `context` | Состояние потока pl_mpeg либо контейнера nestegg. |
| `data`, `buffer`, `bytes`, `length` | Буфер закодированных данных и размер в байтах. |
| `packet`, `track` | Пакет контейнера и индекс его дорожки. |
| `time`, `duration` | В pl_mpeg время задаётся в секундах; timestamp/duration nestegg — в наносекундах. |
| `fp`, `fh`, `close_when_done`, `destroy_when_done` | Открытый файл/буфер и флаги передачи его освобождения объекту потока. |
| `numBits`, `pStrmData` | Битовый поток H.264 и число читаемых/пропускаемых битов. |

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L1498)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка в stream byte

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L1498):**

  ```lm2
  video\h264bsd\h264bsdExtractNalUnit(input_pByteStream input_len input_pStrmData input_readBytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: ExtractNalUnit

  Функциональное описание:
  Извлекает одну единицу NAL из buffer stream byte. Удаляет byte предотвращения эмуляции, если они присутствуют. Исходный buffer stream используется напрямую и поэтому модифицируется, если в stream присутствуют byte предотвращения эмуляции.

  Предполагается, что buffer stream содержит либо ровно один блок NAL и ничего больше, либо один или несколько блоков NAL, встроенных в format stream byte, описанный в Приложении B стандарта. function определяет, какой из них используется, на основе первых byte в buffer.

  Входы:
  pByteStream pointer на buffer stream byte. Длина buffer stream (в byte).

  Выходы:
  Здесь хранится информация о stream pStrmData. readBytes количество byte "consumed" из buffer stream.

  </details>

  **Реализация C:** [h264bsd_byte_stream.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.c&lang=ru#line-81)

  Источник: [h264bsd_byte_stream.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.c&lang=ru#line-52) · [h264bsd_byte_stream.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_byte_stream.h&lang=ru#line-51) · [Адаптер LMX: video.lm2:1484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1484)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_425f413b59555bf9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L1141)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех END_OF_STREAM осталось недостаточно bit

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L1141):**

  ```lm2
  video\h264bsd\h264bsdFlushBits(input_pStrmData input_numBits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdFlushBits

  Функциональное описание:
  Удалить bit из buffer stream

  Ввод:
  pStrmData pointer на structure данных stream numBits количество bit, которые нужно удалить

  Выход:
  нет

  </details>

  **Реализация C:** [h264bsd_stream.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-189)

  Источник: [h264bsd_stream.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-169) · [h264bsd_stream.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=ru#line-63) · [Адаптер LMX: video.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1131)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8868a3288054e45a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L1150)

  ------------------------------------------------------------------------------

  **Результат:** bit читаются из stream END_OF_STREAM, если осталось недостаточно bit

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L1150):**

  ```lm2
  video\h264bsd\h264bsdGetBits(input_pStrmData input_numBits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdGetBits

  Функциональное описание:
  Чтение и удаление bit из buffer stream.

  Ввод:
  pStrmData pointer на structure потоковых данных numBits количество bit для чтения

  Выход:
  нет

  </details>

  **Реализация C:** [h264bsd_stream.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-73)

  Источник: [h264bsd_stream.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-53) · [h264bsd_stream.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=ru#line-59) · [Адаптер LMX: video.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1131)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d9def4e63af4b46b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L1824)

  ------------------------------------------------------------------------------

  **Результат:** stream TRUE выровнен по byte. stream FALSE не выровнен по byte.

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L1824):**

  ```lm2
  video\h264bsd\h264bsdIsByteAligned(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdIsByteAligned

  Функциональное описание:
  Проверьте, выровнена ли текущая позиция stream по byte.

  Входы:
  pStrmData pointer на structure данных stream

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_stream.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-230)

  Источник: [h264bsd_stream.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-211) · [h264bsd_stream.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=ru#line-65) · [Адаптер LMX: video.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1816)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_9d64f73680fc2cfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L1260)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L1260):**

  ```lm2
  video\h264bsd\h264bsdPredictSamples(input_data input_mv input_refPic input_xA input_yA input_partX input_partY input_partWidth input_partHeight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdPredictSamples

  Функциональное описание:
  Эта function восстанавливает прогноз для раздела макроблока. Прогноз либо копируется, либо интерполируется с использованием опорного frame и вектора движения. Прогнозируются как яркость, так и цветность.

  Прогноз сохраняется в заданном array макроблоков (данных). Входы:
  pointer данных на array макроблоков (byte 384) для вывода mv pointer на вектор движения, используемый для прогнозирования refPic pointer на structure опорного изображения xA координата x для текущего макроблока yA координата y для текущего макроблока partX offset x для раздела в макроблоке partY offset по оси Y для раздела в макроблоке partWidth Ширина раздела partHeight Высота раздела
  Выходы:
  array макроблоков данных (16x16+8x8+8x8), где прогнозируемый раздел сохраняется в правильной позиции

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_reconstruct.c:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1818)

  Источник: [h264bsd_reconstruct.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1793) · [h264bsd_reconstruct.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1244)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e25035e4e205a74f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:52 (h264bsd: h264bsdPredictSamples)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:1244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1244)

- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1835)

  ------------------------------------------------------------------------------

  **Результат:** bit, считанные из stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1835):**

  ```lm2
  video\h264bsd\h264bsdShowBits32(input_pStrmData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdShowBits32

  Функциональное описание:
  Считайте bit 32 из buffer stream. buffer оставляется как есть, т.е.
  никакие bit не удаляются. Первый bit, считанный из stream, — это MSB return value. Если в buffer недостаточно bit -> bit за концом stream в return value устанавливаются в '0'.

  Ввод:
  pStrmData pointer на structure данных stream

  Выход:
  нет

  </details>

  **Реализация C:** [h264bsd_stream.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-116)

  Источник: [h264bsd_stream.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.c&lang=ru#line-94) · [h264bsd_stream.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_stream.h&lang=ru#line-61) · [Адаптер LMX: video.lm2:1828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1828)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8e743eec98933d86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2279)

  Чтобы получить для этого файл заголовка, либо вырежьте и вставьте заголовок, либо создайте jo_mpeg.h, #define JO_MPEG_HEADER_FILE_ONLY, а затем включите в него jo_mpeg.c.

  **Форма вызова [`jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2279):**

  ```lm2
  video\jo_mpeg\jo_write_mpeg(input_fp input_rgbx input_width input_height input_fps)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает false в случае неудачи

  </details>

  Источник: [jo_mpeg.cpp:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_mpeg%2Fjo_mpeg.cpp&lang=ru#line-39) · [jo_mpeg.cpp:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjo_mpeg%2Fjo_mpeg.cpp&lang=ru#line-44)

  [Полная справка](../../docs/core_catalog/bindings/help/media_jo_mpeg.ru.md#method-capi_4b1df25f0240a045).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходники автора: jo_mpeg](https://www.jonolick.com/code.html)

  <a id="scenario-more_systems_mpeg_gray_clip"></a>
  **Закодировать короткий серый ролик MPEG-1**

  Запишем четыре серых кадра RGBX размером 16 × 16 при 25 кадрах в секунду. Затем передадим временный файл низкоуровневому декодеру pl_mpeg.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsMpegGrayClip:
      return: int
      run:
          [1024]uchar: pixels
          [768]uchar: rgb
          int: i := 0
          while: i < 256
              pixels[4 * i] := 128
              pixels[4 * i + 1] := 128
              pixels[4 * i + 2] := 128
              pixels[4 * i + 3] := 255
              i += 1
          @Standard\File: file := Standard\tmpfile()
          Standard\assert(file != 0)
          int: n := 0
          while: n < 4
              video\jo_mpeg\jo_write_mpeg(file @pixels[0] 16 16 25)
              n += 1
          Standard\assert(Standard\fflush(file) = 0)
          Standard\rewind(file)
          @video\pl_mpeg\plm_buffer_t: buffer := video\pl_mpeg\plm_buffer_create_with_file(file 0)
          Standard\assert(buffer != 0)
          @video\pl_mpeg\plm_video_t: decoder := video\pl_mpeg\plm_video_create_with_buffer(buffer 1)
          Standard\assert(decoder != 0)
          video\pl_mpeg\plm_video_set_no_delay(decoder 1)
          n := 0
          while: n < 4
              @video\pl_mpeg\plm_frame_t: frame := video\pl_mpeg\plm_video_decode(decoder)
              Standard\assert(frame != 0 && frame\width = 16 && frame\height = 16)
              Standard\assert(video\pl_mpeg\plm_video_get_framerate(decoder) = 25.0)
              video\pl_mpeg\plm_frame_to_rgb(frame @rgb[0] 48)
              i := 0
              while: i < 768
                  Standard\assert(rgb[i] >= 126 && rgb[i] <= 130)
                  i += 1
              n += 1
          Standard\assert(video\pl_mpeg\plm_video_decode(decoder) = 0)
          video\pl_mpeg\plm_video_destroy(decoder)
          Standard\assert(Standard\fclose(file) = 0)
          Standard\puts("MPEG-1: 4 grey 16x16 frames at 25 fps")
          return: 0
  ```

  Декодер возвращает четыре кадра с теми же размерами и частотой. Все каналы восстановленных пикселей близки к 128; небольшой допуск учитывает потери сжатия.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mpeg_gray_clip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mpeg_gray_clip.lm3&lang=ru&ref=main#line-1)

- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L3041)

  Уничтожьте nestegg_packet и освободите связанную memory.

  **Форма вызова [`nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L3041):**

  ```lm2
  video\nestegg\nestegg_free_packet(input_packet)
  ```

  **Реализация C:** [nestegg.c:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3761)

  Источник: [nestegg.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-421) · [Адаптер LMX: video.lm2:3036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3036) · [nestegg.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-423) · [Адаптер LMX: video.lm2:3036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3036)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_143237ad0fb250a4).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:423 (nestegg: nestegg_free_packet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-423) · [Адаптер LMX: video.lm2:3036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3036)

- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2593)

  Получите pointer на дополнительные данные с идентификатором `id` дополнительных пакетных данных. Если `id` отсутствует в packet, возвращается -1.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2593):**

  ```lm2
  video\nestegg\nestegg_packet_additional_data(input_packet input_id input_data input_length)
  ```

  **Реализация C:** [nestegg.c:3854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3854)

  Источник: [nestegg.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-472) · [Адаптер LMX: video.lm2:2577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2577) · [nestegg.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-482) · [Адаптер LMX: video.lm2:2577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2577)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_9def6d9d2205e8dc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:482 (nestegg: nestegg_packet_additional_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-482) · [Адаптер LMX: video.lm2:2577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2577)

- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2532)

  Запрос количества фрагментов данных, содержащихся в `packet.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2532):**

  ```lm2
  video\nestegg\nestegg_packet_count(input_packet input_count)
  ```

  **Реализация C:** [nestegg.c:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3829)

  Источник: [nestegg.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-454) · [Адаптер LMX: video.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2523) · [nestegg.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-459) · [Адаптер LMX: video.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2523)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_4c74fcf8cb812ce7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:459 (nestegg: nestegg_packet_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-459) · [Адаптер LMX: video.lm2:2523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2523)

- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2611)

  Получите pointer на номер фрагмента `item` пакетных данных.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2611):**

  ```lm2
  video\nestegg\nestegg_packet_data(input_packet input_item input_data input_length)
  ```

  **Реализация C:** [nestegg.c:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3836)

  Источник: [nestegg.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-461) · [Адаптер LMX: video.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2597) · [nestegg.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-469) · [Адаптер LMX: video.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2597)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_737b85f7fb38af76).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:469 (nestegg: nestegg_packet_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-469) · [Адаптер LMX: video.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2597)

- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2490)

  Возвращает discard_padding для данного packet.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2490):**

  ```lm2
  video\nestegg\nestegg_packet_discard_padding(input_packet input_discard_padding)
  ```

  **Реализация C:** [nestegg.c:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3804)

  Источник: [nestegg.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-485) · [Адаптер LMX: video.lm2:2481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2481) · [nestegg.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-490) · [Адаптер LMX: video.lm2:2481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2481)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_d49d119ea0ff5c8e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:490 (nestegg: nestegg_packet_discard_padding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-490) · [Адаптер LMX: video.lm2:2481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2481)

- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2559)

  Запрос продолжительности в наносекундах `packet.`

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2559):**

  ```lm2
  video\nestegg\nestegg_packet_duration(input_packet input_duration)
  ```

  **Реализация C:** [nestegg.c:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3795)

  Источник: [nestegg.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-447) · [Адаптер LMX: video.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2550) · [nestegg.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-452) · [Адаптер LMX: video.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2550)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_78230c810cfe533b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:452 (nestegg: nestegg_packet_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-452) · [Адаптер LMX: video.lm2:2550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2550)

- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L3024)

  Запрос, зашифрован ли packet.

  **Результат:** #NESTEGG_PACKET_HAS_SIGNAL_BYTE_FALSE Нет byte сигнала, информация о шифровании не считывается из packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_UNENCRYPTED bit шифрования не установлен, информация о шифровании не считывается из packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_ENCRYPTED bitset шифрования, информация о шифровании считывается из packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_PARTITIONED Набор разбитых bit, информация о шифровании и разделении считывается из packet.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L3024):**

  ```lm2
  video\nestegg\nestegg_packet_encryption(input_packet)
  ```

  **Реализация C:** [nestegg.c:3875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3875)

  Источник: [nestegg.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-493) · [Адаптер LMX: video.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3013) · [nestegg.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-504) · [Адаптер LMX: video.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3013)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_fb7e74564808676f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:504 (nestegg: nestegg_packet_encryption)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-504) · [Адаптер LMX: video.lm2:3013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3013)

- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2505)

  Запросите позицию логического stream после того, как packet будет полностью прочитан. Для packet SimpleBlock это конец блока; для packet BlockGroup это конец всей группы, включая любые элементы BlockDuration, ReferenceBlock и BlockAdditions.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2505):**

  ```lm2
  video\nestegg\nestegg_packet_end_offset(input_packet input_end_offset)
  ```

  **Реализация C:** [nestegg.c:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3822)

  Источник: [nestegg.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-538) · [Адаптер LMX: video.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2494) · [nestegg.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-546) · [Адаптер LMX: video.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2494)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_2a6d5f4302b3a832).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:546 (nestegg: nestegg_packet_end_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-546) · [Адаптер LMX: video.lm2:2494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2494)

- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2459)

  Запросите IV для получения зашифрованного packet. Ожидает packet от зашифрованной дорожки и возвращает ошибку, если получен packet, не имеющий сигнала.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2459):**

  ```lm2
  video\nestegg\nestegg_packet_iv(input_packet input_iv input_length)
  ```

  **Реализация C:** [nestegg.c:3900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3900)

  Источник: [nestegg.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-506) · [Адаптер LMX: video.lm2:2447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2447) · [nestegg.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-515) · [Адаптер LMX: video.lm2:2447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2447)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_c4695af0858ffc8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:515 (nestegg: nestegg_packet_iv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-515) · [Адаптер LMX: video.lm2:2447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2447)

- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2476)

  Запросите packet на наличие offset.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2476):**

  ```lm2
  video\nestegg\nestegg_packet_offsets(input_packet input_partition_offsets input_num_offsets)
  ```

  **Реализация C:** [nestegg.c:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3924)

  Источник: [nestegg.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-518) · [Адаптер LMX: video.lm2:2464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2464) · [nestegg.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-526) · [Адаптер LMX: video.lm2:2464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2464)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_8d69ba33acb9ce16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:526 (nestegg: nestegg_packet_offsets)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-526) · [Адаптер LMX: video.lm2:2464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2464)

- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2518)

  Возвращает reference_block заданный packet.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2518):**

  ```lm2
  video\nestegg\nestegg_packet_reference_block(input_packet input_reference_block)
  ```

  **Реализация C:** [nestegg.c:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3813)

  Источник: [nestegg.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-530) · [Адаптер LMX: video.lm2:2509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2509) · [nestegg.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-535) · [Адаптер LMX: video.lm2:2509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2509)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_423ff4390deb92b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:535 (nestegg: nestegg_packet_reference_block)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-535) · [Адаптер LMX: video.lm2:2509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2509)

- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2545)

  Запросить трек-номер `packet.`

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2545):**

  ```lm2
  video\nestegg\nestegg_packet_track(input_packet input_track)
  ```

  **Реализация C:** [nestegg.c:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3781)

  Источник: [nestegg.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-433) · [Адаптер LMX: video.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2536) · [nestegg.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-438) · [Адаптер LMX: video.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2536)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e53b4d7e411647eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:438 (nestegg: nestegg_packet_track)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-438) · [Адаптер LMX: video.lm2:2536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2536)

- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2572)

  Запросите метку времени в наносекундах для `packet.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2572):**

  ```lm2
  video\nestegg\nestegg_packet_tstamp(input_packet input_tstamp)
  ```

  **Реализация C:** [nestegg.c:3788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3788)

  Источник: [nestegg.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-440) · [Адаптер LMX: video.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2563) · [nestegg.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-445) · [Адаптер LMX: video.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2563)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_7340c45ae49c9152).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:445 (nestegg: nestegg_packet_tstamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-445) · [Адаптер LMX: video.lm2:2563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2563)

- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2819)

  Прочитайте последний packet трека, не затрагивая текущее состояние parser.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2819):**

  ```lm2
  video\nestegg\nestegg_read_last_packet(input_context input_track input_packet)
  ```

  **Реализация C:** [nestegg.c:3684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3684)

  Источник: [nestegg.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-403) · [Адаптер LMX: video.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2808) · [nestegg.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-409) · [Адаптер LMX: video.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2808)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_84009f994768b882).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:409 (nestegg: nestegg_read_last_packet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-409) · [Адаптер LMX: video.lm2:2808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2808)

- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2627)

  Прочитайте packet медиаданных. packet состоит из одного или нескольких фрагментов данных, связанных с одной дорожкой. nestegg_read_packet следует вызывать в цикле, пока return value — 1, чтобы запустить анализатор stream вперед. @см. nestegg_free_packet

  **Результат:** 1 Дополнительные packet могут быть прочитаны при последующих вызовах.
  0 Конец stream.
  Ошибка -1.

  **Форма вызова [`nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2627):**

  ```lm2
  video\nestegg\nestegg_read_packet(input_context input_packet)
  ```

  **Реализация C:** [nestegg.c:3444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3444)

  Источник: [nestegg.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-392) · [Адаптер LMX: video.lm2:2616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2616) · [nestegg.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-401) · [Адаптер LMX: video.lm2:2616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2616)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_18b563ab2e1eae7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:401 (nestegg: nestegg_read_packet)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-401) · [Адаптер LMX: video.lm2:2616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2616)

- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2787)

  Запросите parameter звука, указанные в `track.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2787):**

  ```lm2
  video\nestegg\nestegg_track_audio_params(input_context input_track input_params)
  ```

  **Реализация C:** [nestegg.c:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3280)

  Источник: [nestegg.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-345) · [Адаптер LMX: video.lm2:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2776) · [nestegg.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-351) · [Адаптер LMX: video.lm2:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2776)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_0d9c77ab854a72e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:351 (nestegg: nestegg_track_audio_params)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-351) · [Адаптер LMX: video.lm2:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2776)

- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2889)

  Получите pointer на номер фрагмента `item` данных инициализации кодека для дорожки.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2889):**

  ```lm2
  video\nestegg\nestegg_track_codec_data(input_context input_track input_item input_data input_length)
  ```

  **Реализация C:** [nestegg.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3065)

  Источник: [nestegg.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-323) · [Адаптер LMX: video.lm2:2875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2875) · [nestegg.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-333) · [Адаптер LMX: video.lm2:2875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2875)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_0026c79e2638eb9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:333 (nestegg: nestegg_track_codec_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-333) · [Адаптер LMX: video.lm2:2875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2875)

- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2836)

  Запросите количество фрагментов инициализации кодека для `track.`. Каждый фрагмент данных должен быть передан function инициализации кодека в возвращенном порядке.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2836):**

  ```lm2
  video\nestegg\nestegg_track_codec_data_count(input_context input_track input_count)
  ```

  **Реализация C:** [nestegg.c:3013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3013)

  Источник: [nestegg.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-312) · [Адаптер LMX: video.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2824) · [nestegg.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-320) · [Адаптер LMX: video.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2824)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_671b2b4e6b37e393).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:320 (nestegg: nestegg_track_codec_data_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-320) · [Адаптер LMX: video.lm2:2824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2824)

- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2698)

  Запросите кодек ID, указанный в `track.`.

  **Результат:** #NESTEGG_CODEC_VP8 Кодек трека: VP8.
  #NESTEGG_CODEC_VP9 Кодек трека: VP9.
  #NESTEGG_CODEC_AV1 Кодек трека: AV1.
  #NESTEGG_CODEC_VORBIS Кодек трека — Vorbis.
  #NESTEGG_CODEC_OPUS Кодек трека — Opus.
  #NESTEGG_CODEC_UNKNOWN Кодек дорожки неизвестен.
  Ошибка -1.

  **Форма вызова [`nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2698):**

  ```lm2
  video\nestegg\nestegg_track_codec_id(input_context input_track)
  ```

  **Реализация C:** [nestegg.c:2956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2956)

  Источник: [nestegg.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-300) · [Адаптер LMX: video.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2687) · [nestegg.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-310) · [Адаптер LMX: video.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2687)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_78dc994acee1cd41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:310 (nestegg: nestegg_track_codec_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-310) · [Адаптер LMX: video.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2687)

- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2750)

  Запрос ContentEncKeyId для `track.`. Возвращает ошибку, если трек не зашифрован или не распознан.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2750):**

  ```lm2
  video\nestegg\nestegg_track_content_enc_key_id(input_context input_track input_content_enc_key_id input_content_enc_key_id_length)
  ```

  **Реализация C:** [nestegg.c:3347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3347)

  Источник: [nestegg.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-363) · [Адаптер LMX: video.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2736) · [nestegg.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-372) · [Адаптер LMX: video.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2736)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_539a23147bacaa97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:372 (nestegg: nestegg_track_content_enc_key_id)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-372) · [Адаптер LMX: video.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2736)

- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2641)

  Запросите количество дорожек в медиапотоке.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2641):**

  ```lm2
  video\nestegg\nestegg_track_count(input_context input_tracks)
  ```

  **Реализация C:** [nestegg.c:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2796)

  Источник: [nestegg.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-251) · [Адаптер LMX: video.lm2:2632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2632) · [nestegg.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-256) · [Адаптер LMX: video.lm2:2632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2632)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_733291c55bf38748).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:256 (nestegg: nestegg_track_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-256) · [Адаптер LMX: video.lm2:2632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2632)

- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2853)

  Запросите длительность frame по умолчанию для `track.`. Для видеодорожки это обычно обратная частота frame видео.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2853):**

  ```lm2
  video\nestegg\nestegg_track_default_duration(input_context input_track input_duration)
  ```

  **Реализация C:** [nestegg.c:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3419)

  Источник: [nestegg.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-376) · [Адаптер LMX: video.lm2:2841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2841) · [nestegg.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-383) · [Адаптер LMX: video.lm2:2841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2841)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_7822adac378c2a23).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:383 (nestegg: nestegg_track_default_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-383) · [Адаптер LMX: video.lm2:2841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2841)

- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2707)

  Запросить статус кодировки для `track.`. Если трек имеет несколько кодировок, будет возвращена первая.

  **Результат:** #NESTEGG_ENCODING_COMPRESSION Трек сжат, но не зашифрован.
  #NESTEGG_ENCODING_ENCRYPTION Трек зашифрован и сжат.
  Ошибка -1.

  **Форма вызова [`nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2707):**

  ```lm2
  video\nestegg\nestegg_track_encoding(input_context input_track)
  ```

  **Реализация C:** [nestegg.c:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3317)

  Источник: [nestegg.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-354) · [Адаптер LMX: video.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2687) · [nestegg.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-361) · [Адаптер LMX: video.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2687)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_2841089fd82ca616).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:361 (nestegg: nestegg_track_encoding)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-361) · [Адаптер LMX: video.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2687)

- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2716)

  Запросите type, указанный в `track.`.

  **Результат:** #NESTEGG_TRACK_VIDEO type дорожки — видео.
  #NESTEGG_TRACK_AUDIO type дорожки — аудио.
  #NESTEGG_TRACK_UNKNOWN type трека неизвестен.
  Ошибка -1.

  **Форма вызова [`nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2716):**

  ```lm2
  video\nestegg\nestegg_track_type(input_context input_track)
  ```

  **Реализация C:** [nestegg.c:2934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2934)

  Источник: [nestegg.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-291) · [Адаптер LMX: video.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2687) · [nestegg.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-298) · [Адаптер LMX: video.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2687)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_8c60cd4a03dcbfe9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:298 (nestegg: nestegg_track_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-298) · [Адаптер LMX: video.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2687)

- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2803)

  Запросите parameter видео, указанные `track.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2803):**

  ```lm2
  video\nestegg\nestegg_track_video_params(input_context input_track input_params)
  ```

  **Реализация C:** [nestegg.c:3146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3146)

  Источник: [nestegg.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-336) · [Адаптер LMX: video.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2792) · [nestegg.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-342) · [Адаптер LMX: video.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2792)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_086d87a73a2b1579).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:342 (nestegg: nestegg_track_video_params)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-342) · [Адаптер LMX: video.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2792)

- [`video\plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3211)

  ---------------------------------------------------------------------------- plm_audio public API Декодирование MPEG-1 Audio Layer II ("mp2") данных в необработанные образцы

  **Форма вызова [`plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3211):**

  ```lm2
  video\pl_mpeg\plm_audio_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте аудиодекодер с plm_buffer в качестве источника.

  </details>

  **Реализация в заголовке:** [pl_mpeg.h:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3893) · [Адаптер LMX: video.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3201)

  Источник: [pl_mpeg.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-755) · [Адаптер LMX: video.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3201) · [pl_mpeg.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-762) · [Адаптер LMX: video.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3201)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_069b75a031c88c74).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:762 (pl_mpeg: plm_audio_create_with_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-762) · [Адаптер LMX: video.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3201)

- [`video\plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L3803)

  Уничтожьте аудиодекодер и освободите все данные.

  **Форма вызова [`plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L3803):**

  ```lm2
  video\pl_mpeg\plm_audio_destroy(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3911) · [Адаптер LMX: video.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3798)

  Источник: [pl_mpeg.h:765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-765) · [Адаптер LMX: video.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3798) · [pl_mpeg.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-767) · [Адаптер LMX: video.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3798)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_053deaeba3faa106).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:767 (pl_mpeg: plm_audio_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-767) · [Адаптер LMX: video.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3798)

- [`video\plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3770)

  Получите частоту дискретизации в выборках в секунду.

  **Форма вызова [`plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3770):**

  ```lm2
  video\pl_mpeg\plm_audio_get_samplerate(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3927) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764)

  Источник: [pl_mpeg.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-776) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764) · [pl_mpeg.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-778) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_11ef164780a01045).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:778 (pl_mpeg: plm_audio_get_samplerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-778) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764)

- [`video\plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L3760)

  Получите текущее внутреннее время в секундах.

  **Форма вызова [`plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L3760):**

  ```lm2
  video\pl_mpeg\plm_audio_get_time(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3933) · [Адаптер LMX: video.lm2:3754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3754)

  Источник: [pl_mpeg.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-781) · [Адаптер LMX: video.lm2:3754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3754) · [pl_mpeg.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-783) · [Адаптер LMX: video.lm2:3754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3754)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_cb99f7a37620782f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:783 (pl_mpeg: plm_audio_get_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-783) · [Адаптер LMX: video.lm2:3754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3754)

- [`video\plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3776)

  Узнайте, закончился ли файл. Это будет очищено при перемотке назад.

  **Форма вызова [`plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3776):**

  ```lm2
  video\pl_mpeg\plm_audio_has_ended(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3950) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764)

  Источник: [pl_mpeg.h:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-798) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764) · [pl_mpeg.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-800) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a3e0510b7b0e4cde).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:800 (pl_mpeg: plm_audio_has_ended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-800) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764)

- [`video\plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L3782)

  Узнайте, был ли найден заголовок frame, и мы сможем точно сообщить о частоте дискретизации.

  **Форма вызова [`plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L3782):**

  ```lm2
  video\pl_mpeg\plm_audio_has_header(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3918) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764)

  Источник: [pl_mpeg.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-770) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764) · [pl_mpeg.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-773) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a3277ed03bad6044).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:773 (pl_mpeg: plm_audio_has_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-773) · [Адаптер LMX: video.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3764)

- [`video\plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L3809)

  Перемотка внутреннего buffer. См. plm_buffer_rewind().

  **Форма вызова [`plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L3809):**

  ```lm2
  video\pl_mpeg\plm_audio_rewind(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3943) · [Адаптер LMX: video.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3798)

  Источник: [pl_mpeg.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-793) · [Адаптер LMX: video.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3798) · [pl_mpeg.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-795) · [Адаптер LMX: video.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3798)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_10533d82417182c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:795 (pl_mpeg: plm_audio_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-795) · [Адаптер LMX: video.lm2:3798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3798)

- [`video\plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L3196)

  Установите текущее внутреннее время в секундах. Это полезно только в том случае, если вы манипулируете базовым видеобуфером и хотите установить правильные timestamp.

  **Форма вызова [`plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L3196):**

  ```lm2
  video\pl_mpeg\plm_audio_set_time(input_self input_time)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3937) · [Адаптер LMX: video.lm2:3188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3188)

  Источник: [pl_mpeg.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-786) · [Адаптер LMX: video.lm2:3188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3188) · [pl_mpeg.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-790) · [Адаптер LMX: video.lm2:3188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3188)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0fa71fd8d5709c4d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:790 (pl_mpeg: plm_audio_set_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-790) · [Адаптер LMX: video.lm2:3188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3188)

- [`video\plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L4165)

  Создайте пустой buffer с начальной емкостью. buffer будет расти по мере необходимости. Декодированные данные *не* будут отброшены. Это можно использовать при загрузке файла по сети без необходимости регулирования загрузки. Это также позволяет осуществлять поиск по уже загруженным данным.

  **Форма вызова [`plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L4165):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_for_appending(input_initial_capacity)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1506) · [Адаптер LMX: video.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4157)

  Источник: [pl_mpeg.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-522) · [Адаптер LMX: video.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4157) · [pl_mpeg.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-527) · [Адаптер LMX: video.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4157)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a447e25b0efec4e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:527 (pl_mpeg: plm_buffer_create_for_appending)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-527) · [Адаптер LMX: video.lm2:4157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4157)

- [`video\plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L3156)

  **Форма вызова [`plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L3156):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_callbacks(input_load_callback input_seek_callback input_tell_callback input_length input_user)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1465) · [Адаптер LMX: video.lm2:3140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3140)

  Источник: [pl_mpeg.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-499) · [Адаптер LMX: video.lm2:3140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3140)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1976bae8d7aa807b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:499 (pl_mpeg: plm_buffer_create_with_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-499) · [Адаптер LMX: video.lm2:3140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3140)

- [`video\plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L4153)

  Создайте пустой buffer с начальной емкостью. buffer будет расти по мере необходимости. Данные, которые уже были прочитаны, будут удалены.

  **Форма вызова [`plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L4153):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_capacity(input_capacity)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1495) · [Адаптер LMX: video.lm2:4146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4146)

  Источник: [pl_mpeg.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-516) · [Адаптер LMX: video.lm2:4146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4146) · [pl_mpeg.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-519) · [Адаптер LMX: video.lm2:4146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4146)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_dd657ffc66c42088).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:519 (pl_mpeg: plm_buffer_create_with_capacity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-519) · [Адаптер LMX: video.lm2:4146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4146)

- [`video\plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3170)

  Создайте instance buffer с file handle. Передайте TRUE в close_when_done, чтобы позволить plmpeg вызывать fclose() для handle при вызове plm_destroy().

  **Форма вызова [`plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3170):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_file(input_fh input_close_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1446) · [Адаптер LMX: video.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3161)

  Источник: [pl_mpeg.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-486) · [Адаптер LMX: video.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3161) · [pl_mpeg.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-489) · [Адаптер LMX: video.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3161)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_b246fecd1b92d4d0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:489 (pl_mpeg: plm_buffer_create_with_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-489) · [Адаптер LMX: video.lm2:3161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3161)

- [`video\plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3125)

  Создайте instance buffer с именем файла. Возвращает NULL, если файл не удалось открыть.

  **Форма вызова [`plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3125):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_filename(input_filename)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1438) · [Адаптер LMX: video.lm2:3119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3119)

  Источник: [pl_mpeg.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-480) · [Адаптер LMX: video.lm2:3119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3119) · [pl_mpeg.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-483) · [Адаптер LMX: video.lm2:3119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3119)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ad3db3ce5a92323d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:483 (pl_mpeg: plm_buffer_create_with_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-483) · [Адаптер LMX: video.lm2:3119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3119)

- [`video\plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3579)

  Создайте instance buffer с pointer на memory в качестве источника. Предполагается, что весь файл находится в memory. byte не копируются. Передайте 1 в free_when_done, чтобы позволить plmpeg вызывать free() по pointer при вызове plm_destroy().

  **Форма вызова [`plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3579):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_memory(input_bytes input_length input_free_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1482) · [Адаптер LMX: video.lm2:3567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3567)

  Источник: [pl_mpeg.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-508) · [Адаптер LMX: video.lm2:3567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3567) · [pl_mpeg.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-513) · [Адаптер LMX: video.lm2:3567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3567)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_d6c4353762a6f289).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:513 (pl_mpeg: plm_buffer_create_with_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-513) · [Адаптер LMX: video.lm2:3567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3567)

- [`video\plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L3846)

  Уничтожить instance buffer и освободить все данные

  **Форма вызова [`plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L3846):**

  ```lm2
  video\pl_mpeg\plm_buffer_destroy(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1513) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841)

  Источник: [pl_mpeg.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-530) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841) · [pl_mpeg.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-532) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_50787de5dbd19a09).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:532 (pl_mpeg: plm_buffer_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-532) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841)

- [`video\plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L3830)

  Получите количество оставшихся (пока непрочитанных) byte в buffer. Это может быть полезно для ограничения записи.

  **Форма вызова [`plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L3830):**

  ```lm2
  video\pl_mpeg\plm_buffer_get_remaining(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1531) · [Адаптер LMX: video.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3824)

  Источник: [pl_mpeg.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-569) · [Адаптер LMX: video.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3824) · [pl_mpeg.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-572) · [Адаптер LMX: video.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3824)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c159a44fbad96ea6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:572 (pl_mpeg: plm_buffer_get_remaining)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-572) · [Адаптер LMX: video.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3824)

- [`video\plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L3837)

  Получите общий размер. Для файлов возвращается размер файла. Для всех остальных type он возвращает количество byte, находящихся в данный момент в buffer.

  **Форма вызова [`plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L3837):**

  ```lm2
  video\pl_mpeg\plm_buffer_get_size(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1525) · [Адаптер LMX: video.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3824)

  Источник: [pl_mpeg.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-563) · [Адаптер LMX: video.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3824) · [pl_mpeg.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-566) · [Адаптер LMX: video.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3824)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_01d9d42dce989a2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:566 (pl_mpeg: plm_buffer_get_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-566) · [Адаптер LMX: video.lm2:3824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3824)

- [`video\plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3820)

  Узнайте, находится ли позиция чтения buffer в конце и больше не ожидается данных.

  **Форма вызова [`plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3820):**

  ```lm2
  video\pl_mpeg\plm_buffer_has_ended(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1652) · [Адаптер LMX: video.lm2:3814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3814)

  Источник: [pl_mpeg.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-575) · [Адаптер LMX: video.lm2:3814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3814) · [pl_mpeg.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-578) · [Адаптер LMX: video.lm2:3814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3814)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_bdce68cb95f8b864).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:578 (pl_mpeg: plm_buffer_has_ended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-578) · [Адаптер LMX: video.lm2:3814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3814)

- [`video\plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L3853)

  Перемотка buffer обратно в начало. При загрузке из file handle также осуществляется переход к началу файла.

  **Форма вызова [`plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L3853):**

  ```lm2
  video\pl_mpeg\plm_buffer_rewind(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1577) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841)

  Источник: [pl_mpeg.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-557) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841) · [pl_mpeg.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-560) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_7979f7ce9b96548a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:560 (pl_mpeg: plm_buffer_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-560) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841)

- [`video\plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L3267)

  Установите callback, который вызывается всякий раз, когда buffer требуется больше данных.

  **Форма вызова [`plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L3267):**

  ```lm2
  video\pl_mpeg\plm_buffer_set_load_callback(input_self input_fp input_user)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1572) · [Адаптер LMX: video.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3258)

  Источник: [pl_mpeg.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-552) · [Адаптер LMX: video.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3258) · [pl_mpeg.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-554) · [Адаптер LMX: video.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3258)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f09a8dfede7ffa01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:554 (pl_mpeg: plm_buffer_set_load_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-554) · [Адаптер LMX: video.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3258)

- [`video\plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L3861)

  Отметьте текущую длину в byte как конец этого buffer и сообщите, что в него больше не будет записываться данных. Эту function следует вызывать сразу после последнего plm_buffer_write(). Для buffer _with_capacity это очищается с помощью plm_buffer_rewind().

  **Форма вызова [`plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L3861):**

  ```lm2
  video\pl_mpeg\plm_buffer_signal_end(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1568) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841)

  Источник: [pl_mpeg.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-544) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841) · [pl_mpeg.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-549) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2c9400114d09370b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:549 (pl_mpeg: plm_buffer_signal_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-549) · [Адаптер LMX: video.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3841)

- [`video\plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L3284)

  Скопируйте данные в buffer. Если записываемые данные превышают доступное пространство, buffer будет realloc() с большей емкостью. Возвращает количество записанных byte. Длина всегда будет такой же, как переданная, за исключением случаев, когда был создан buffer _with_memory(), для которого _write() запрещен.

  **Форма вызова [`plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L3284):**

  ```lm2
  video\pl_mpeg\plm_buffer_write(input_self input_bytes input_length)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1535) · [Адаптер LMX: video.lm2:3272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3272)

  Источник: [pl_mpeg.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-535) · [Адаптер LMX: video.lm2:3272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3272) · [pl_mpeg.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-541) · [Адаптер LMX: video.lm2:3272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3272)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a488ad56c0c1531f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:541 (pl_mpeg: plm_buffer_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-541) · [Адаптер LMX: video.lm2:3272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3272)

- [`video\plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3239)

  Создайте instance plmpeg с plm_buffer в качестве источника. Передайте TRUE в destroy_when_done, чтобы позволить plmpeg вызывать plm_buffer_destroy() в buffer при вызове plm_destroy().

  **Форма вызова [`plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3239):**

  ```lm2
  video\pl_mpeg\plm_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-907) · [Адаптер LMX: video.lm2:3229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3229)

  Источник: [pl_mpeg.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-287) · [Адаптер LMX: video.lm2:3229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3229) · [pl_mpeg.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-291) · [Адаптер LMX: video.lm2:3229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3229)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2c17d8d8fba73a68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:291 (pl_mpeg: plm_create_with_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-291) · [Адаптер LMX: video.lm2:3229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3229)

- [`video\plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3183)

  Создайте instance plmpeg с file handle. Передайте TRUE в close_when_done, чтобы позволить plmpeg вызывать fclose() для handle при вызове plm_destroy().

  **Форма вызова [`plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3183):**

  ```lm2
  video\pl_mpeg\plm_create_with_file(input_fh input_close_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-895) · [Адаптер LMX: video.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3174)

  Источник: [pl_mpeg.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-271) · [Адаптер LMX: video.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3174) · [pl_mpeg.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-274) · [Адаптер LMX: video.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3174)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_4040ce82df5de804).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:274 (pl_mpeg: plm_create_with_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-274) · [Адаптер LMX: video.lm2:3174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3174)

- [`video\plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3135)

  Создайте instance plmpeg с именем файла. Возвращает NULL, если файл не удалось открыть.

  **Форма вызова [`plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3135):**

  ```lm2
  video\pl_mpeg\plm_create_with_filename(input_filename)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-887) · [Адаптер LMX: video.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3129)

  Источник: [pl_mpeg.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-265) · [Адаптер LMX: video.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3129) · [pl_mpeg.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-268) · [Адаптер LMX: video.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3129)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_182ac8f25fea5e32).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:268 (pl_mpeg: plm_create_with_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-268) · [Адаптер LMX: video.lm2:3129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3129)

- [`video\plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3593)

  **Форма вызова [`plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3593):**

  ```lm2
  video\pl_mpeg\plm_create_with_memory(input_bytes input_length input_free_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-902) · [Адаптер LMX: video.lm2:3583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3583)

  Источник: [pl_mpeg.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-284) · [Адаптер LMX: video.lm2:3583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3583)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f42e08836ef9cf52).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:284 (pl_mpeg: plm_create_with_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-284) · [Адаптер LMX: video.lm2:3583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3583)

- [`video\plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L3225)

  Создайте демультиплексор с plm_buffer в качестве источника. При этом также будет предпринята попытка прочитать заголовки пакета и системы из buffer.

  **Форма вызова [`plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L3225):**

  ```lm2
  video\pl_mpeg\plm_demux_create(input_buffer input_destroy_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1817) · [Адаптер LMX: video.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3215)

  Источник: [pl_mpeg.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-597) · [Адаптер LMX: video.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3215) · [pl_mpeg.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-600) · [Адаптер LMX: video.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3215)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f5a8a67966f42592).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:600 (pl_mpeg: plm_demux_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-600) · [Адаптер LMX: video.lm2:3215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3215)

- [`video\plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L3919)

  Уничтожьте демультиплексор и освободите все данные.

  **Форма вызова [`plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L3919):**

  ```lm2
  video\pl_mpeg\plm_demux_destroy(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1832) · [Адаптер LMX: video.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3913)

  Источник: [pl_mpeg.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-603) · [Адаптер LMX: video.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3913) · [pl_mpeg.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-605) · [Адаптер LMX: video.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3913)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_d008ad1c504102dc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:605 (pl_mpeg: plm_demux_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-605) · [Адаптер LMX: video.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3913)

- [`video\plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3320)

  Получите продолжительность для указанного type packet, то есть интервал между первым PTS и последним PTS в источнике данных. Это имеет смысл только в том случае, если базовым источником данных является файл или фиксированная memory.

  **Форма вызова [`plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3320):**

  ```lm2
  video\pl_mpeg\plm_demux_get_duration(input_self input_type)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1987) · [Адаптер LMX: video.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3310)

  Источник: [pl_mpeg.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-657) · [Адаптер LMX: video.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3310) · [pl_mpeg.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-661) · [Адаптер LMX: video.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3310)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_31e779aa19ca91b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:661 (pl_mpeg: plm_demux_get_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-661) · [Адаптер LMX: video.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3310)

- [`video\plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3874)

  Возвращает количество audio stream, найденных в системном заголовке. Будет предпринята попытка прочитать системный заголовок, если он еще не присутствует.

  **Форма вызова [`plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3874):**

  ```lm2
  video\pl_mpeg\plm_demux_get_num_audio_streams(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1938) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

  Источник: [pl_mpeg.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-626) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866) · [pl_mpeg.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-629) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_7c60ca4ad735e4e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:629 (pl_mpeg: plm_demux_get_num_audio_streams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-629) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

- [`video\plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3882)

  Возвращает количество видеопотоков, найденных в системном заголовке. Будет предпринята попытка прочитать системный заголовок, если он еще не присутствует.

  **Форма вызова [`plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3882):**

  ```lm2
  video\pl_mpeg\plm_demux_get_num_video_streams(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1932) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

  Источник: [pl_mpeg.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-620) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866) · [pl_mpeg.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-623) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1a5a933363b88348).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:623 (pl_mpeg: plm_demux_get_num_video_streams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-623) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

- [`video\plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L3329)

  Получите PTS первого packet этого type. Возвращает PLM_PACKET_INVALID_TS, если packet этого type не найден.

  **Форма вызова [`plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L3329):**

  ```lm2
  video\pl_mpeg\plm_demux_get_start_time(input_self input_type)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1962) · [Адаптер LMX: video.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3310)

  Источник: [pl_mpeg.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-651) · [Адаптер LMX: video.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3310) · [pl_mpeg.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-654) · [Адаптер LMX: video.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3310)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0daf4d70df4f7909).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:654 (pl_mpeg: plm_demux_get_start_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-654) · [Адаптер LMX: video.lm2:3310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3310)

- [`video\plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3889)

  Узнайте, закончился ли файл. Это будет очищено при поиске или перемотке назад.

  **Форма вызова [`plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3889):**

  ```lm2
  video\pl_mpeg\plm_demux_has_ended(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1951) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

  Источник: [pl_mpeg.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-637) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866) · [pl_mpeg.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-639) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_9c16ce7d8175f533).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:639 (pl_mpeg: plm_demux_has_ended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-639) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

- [`video\plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3897)

  Возвращает TRUE/FALSE , были ли найдены заголовки пакета и системы. Будет предпринята попытка прочитать заголовки, если их еще нет.

  **Форма вызова [`plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3897):**

  ```lm2
  video\pl_mpeg\plm_demux_has_headers(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1839) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

  Источник: [pl_mpeg.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-608) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866) · [pl_mpeg.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-611) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0532dca61ee4c304).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:611 (pl_mpeg: plm_demux_has_headers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-611) · [Адаптер LMX: video.lm2:3866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3866)

- [`video\plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L3343)

  Проверьте файл на предмет фактического количества видео/audio stream. Подробности смотрите в plm_probe().

  **Форма вызова [`plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L3343):**

  ```lm2
  video\pl_mpeg\plm_demux_probe(input_self input_probesize)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1899) · [Адаптер LMX: video.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3334)

  Источник: [pl_mpeg.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-614) · [Адаптер LMX: video.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3334) · [pl_mpeg.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-617) · [Адаптер LMX: video.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3334)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_967b052762243906).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:617 (pl_mpeg: plm_demux_probe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-617) · [Адаптер LMX: video.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3334)

- [`video\plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L3926)

  Перемотка внутреннего buffer. См. plm_buffer_rewind().

  **Форма вызова [`plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L3926):**

  ```lm2
  video\pl_mpeg\plm_demux_rewind(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1944) · [Адаптер LMX: video.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3913)

  Источник: [pl_mpeg.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-632) · [Адаптер LMX: video.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3913) · [pl_mpeg.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-634) · [Адаптер LMX: video.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3913)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0aa69290c982a0b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:634 (pl_mpeg: plm_demux_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-634) · [Адаптер LMX: video.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3913)

- [`video\plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L4060)

  Уничтожьте instance plmpeg и освободите все данные.

  **Форма вызова [`plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L4060):**

  ```lm2
  video\pl_mpeg\plm_destroy(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-954) · [Адаптер LMX: video.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4055)

  Источник: [pl_mpeg.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-294) · [Адаптер LMX: video.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4055) · [pl_mpeg.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-296) · [Адаптер LMX: video.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4055)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_6922b3d0e9e7665f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:296 (pl_mpeg: plm_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-296) · [Адаптер LMX: video.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4055)

- [`video\plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3972)

  Получите или установите, включено ли декодирование звука. По умолчанию TRUE.

  **Форма вызова [`plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3972):**

  ```lm2
  video\pl_mpeg\plm_get_audio_enabled(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-966) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  Источник: [pl_mpeg.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-346) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966) · [pl_mpeg.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-348) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_86e01681d18ff23f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:348 (pl_mpeg: plm_get_audio_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-348) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

- [`video\plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3939)

  Получите или установите время ожидания звука в секундах — время, в течение которого аудиосэмплы декодируются раньше (или позже) времени декодирования видео. Обычно это значение должно быть установлено на продолжительность buffer аудио API, который вы используете для вывода. Например. для SDL2: (SDL_AudioSpec. семплы/частота сэмплирования)

  **Форма вызова [`plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3939):**

  ```lm2
  video\pl_mpeg\plm_get_audio_lead_time(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1080) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

  Источник: [pl_mpeg.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-367) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931) · [pl_mpeg.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-372) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_d1cacc8d060b0758).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:372 (pl_mpeg: plm_get_audio_lead_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-372) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

- [`video\plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3945)

  Получите продолжительность видео основного источника в секундах.

  **Форма вызова [`plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3945):**

  ```lm2
  video\pl_mpeg\plm_get_duration(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1092) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

  Источник: [pl_mpeg.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-381) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931) · [pl_mpeg.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-383) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_aee552ab05c45083).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:383 (pl_mpeg: plm_get_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-383) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

- [`video\plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L3977)

  **Форма вызова [`plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L3977):**

  ```lm2
  video\pl_mpeg\plm_get_height(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1052) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  Источник: [pl_mpeg.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-337) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_28bb0608cd62b4c5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:337 (pl_mpeg: plm_get_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-337) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

- [`video\plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L3983)

  Получить или установить цикл. По умолчанию FALSE.

  **Форма вызова [`plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L3983):**

  ```lm2
  video\pl_mpeg\plm_get_loop(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1110) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  Источник: [pl_mpeg.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-391) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966) · [pl_mpeg.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-393) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_86da7d4d60042602).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:393 (pl_mpeg: plm_get_loop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-393) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

- [`video\plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3989)

  Получите количество audio stream (0--4)  указано в шапке системы.

  **Форма вызова [`plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3989):**

  ```lm2
  video\pl_mpeg\plm_get_num_audio_streams(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1070) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  Источник: [pl_mpeg.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-352) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966) · [pl_mpeg.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-354) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_860b1a429f673c19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:354 (pl_mpeg: plm_get_num_audio_streams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-354) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

- [`video\plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3995)

  Получите количество видеопотоков (0--1)  указано в шапке системы.

  **Форма вызова [`plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3995):**

  ```lm2
  video\pl_mpeg\plm_get_num_video_streams(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1042) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  Источник: [pl_mpeg.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-329) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966) · [pl_mpeg.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-331) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ffb63fc99d8ef8fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:331 (pl_mpeg: plm_get_num_video_streams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-331) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

- [`video\plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3956)

  **Форма вызова [`plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3956):**

  ```lm2
  video\pl_mpeg\plm_get_pixel_aspect_ratio(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1064) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

  Источник: [pl_mpeg.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-338) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_90f78347d7f64958).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:338 (pl_mpeg: plm_get_pixel_aspect_ratio)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-338) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

- [`video\plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L4001)

  Получите частоту дискретизации audio stream в сэмплах в секунду.

  **Форма вызова [`plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L4001):**

  ```lm2
  video\pl_mpeg\plm_get_samplerate(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1074) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  Источник: [pl_mpeg.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-362) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966) · [pl_mpeg.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-364) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_785bb36ad875df54).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:364 (pl_mpeg: plm_get_samplerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-364) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

- [`video\plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L3962)

  Получите текущее внутреннее время в секундах.

  **Форма вызова [`plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L3962):**

  ```lm2
  video\pl_mpeg\plm_get_time(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1088) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

  Источник: [pl_mpeg.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-376) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931) · [pl_mpeg.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-378) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_872744fe18a24380).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:378 (pl_mpeg: plm_get_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-378) · [Адаптер LMX: video.lm2:3931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3931)

- [`video\plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L4007)

  Получите или установите, включено ли декодирование видео. По умолчанию TRUE.

  **Форма вызова [`plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L4007):**

  ```lm2
  video\pl_mpeg\plm_get_video_enabled(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1025) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  Источник: [pl_mpeg.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-323) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966) · [pl_mpeg.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-325) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f52200e7db50ceb2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:325 (pl_mpeg: plm_get_video_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-325) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

- [`video\plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L4013)

  Получите ширину/высоту отображения видеопотока.

  **Форма вызова [`plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L4013):**

  ```lm2
  video\pl_mpeg\plm_get_width(input_self)
  ```

  <a id="worked-capi_8f743c3fad5bb492"></a>
  **Пример на LMX · `plm_get_width`**

  Сравним результат `plm_get_width` с порогом 16, включая саму границу.

  ```lm2
  int: measured := video\pl_mpeg\plm_get_width(self), atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [pl_mpeg.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1046) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  Источник: [pl_mpeg.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-334) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966) · [pl_mpeg.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-336) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_8f743c3fad5bb492).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:336 (pl_mpeg: plm_get_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-336) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

- [`video\plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4019)

  Узнайте, закончился ли файл. Если цикл включен, он всегда будет возвращать FALSE.

  **Форма вызова [`plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4019):**

  ```lm2
  video\pl_mpeg\plm_has_ended(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1118) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  Источник: [pl_mpeg.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-397) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966) · [pl_mpeg.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-400) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_e77be6bab6615cb1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:400 (pl_mpeg: plm_has_ended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-400) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

- [`video\plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L4027)

  Узнайте, есть ли у нас заголовки для всех доступных stream, и мы можем сообщить количество видео/audio stream, размеры видео, частоту кадров и частоту дискретизации звука. Это возвращает FALSE, если файл не является файлом MPEG-PS  или — если файл не используется в качестве источника — когда доступно недостаточно данных.

  **Форма вызова [`plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L4027):**

  ```lm2
  video\pl_mpeg\plm_has_headers(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-970) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  Источник: [pl_mpeg.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-299) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966) · [pl_mpeg.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-305) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c1b3a46a4f36eec3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:305 (pl_mpeg: plm_has_headers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-305) · [Адаптер LMX: video.lm2:3966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3966)

- [`video\plm_probe`](../../docs/core_catalog/bindings/video.lm2#L3536)

  Проверьте данные MPEG-PS , чтобы найти фактическое количество видео- и audio stream в buffer. Для некоторых файлов (например, VideoCD) это может быть более точным, чем просто чтение количества stream из заголовков. Это следует использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending.

  **Форма вызова [`plm_probe`](../../docs/core_catalog/bindings/video.lm2#L3536):**

  ```lm2
  video\pl_mpeg\plm_probe(input_self input_probesize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте данные MPEG-PS , чтобы найти фактическое количество видео- и audio stream в buffer. Для некоторых файлов (например, VideoCD) это может быть более точным, чем просто чтение количества stream из заголовков. Это следует использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending.

  При использовании с buffer динамической memory декодирование размера зонда будет пропущено! Необходимый размер зонда зависит от файлов, которые вы собираетесь читать. Обычно нескольких сотен KB должно быть достаточно, чтобы найти все stream.

  После этого используйте plm_get_num_{audio|video}_streams(), чтобы получить количество stream в файле. Возвращает TRUE, если в пределах размера зонда обнаружены какие-либо stream.

  </details>

  **Реализация в заголовке:** [pl_mpeg.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-989) · [Адаптер LMX: video.lm2:3525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3525)

  Источник: [pl_mpeg.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-308) · [Адаптер LMX: video.lm2:3525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3525) · [pl_mpeg.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-320) · [Адаптер LMX: video.lm2:3525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3525)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_7bc68a7c90d49306).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:320 (pl_mpeg: plm_probe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-320) · [Адаптер LMX: video.lm2:3525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3525)

- [`video\plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L4066)

  Перемотать все buffer обратно в начало.

  **Форма вызова [`plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L4066):**

  ```lm2
  video\pl_mpeg\plm_rewind(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1096) · [Адаптер LMX: video.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4055)

  Источник: [pl_mpeg.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-386) · [Адаптер LMX: video.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4055) · [pl_mpeg.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-388) · [Адаптер LMX: video.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4055)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f1c5281c45eeb337).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:388 (pl_mpeg: plm_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-388) · [Адаптер LMX: video.lm2:4055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4055)

- [`video\plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3463)

  **Форма вызова [`plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3463):**

  ```lm2
  video\pl_mpeg\plm_set_audio_enabled(input_self input_enabled)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1002) · [Адаптер LMX: video.lm2:3457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3457)

  Источник: [pl_mpeg.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-349) · [Адаптер LMX: video.lm2:3457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3457)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1c202554890cedfe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:349 (pl_mpeg: plm_set_audio_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-349) · [Адаптер LMX: video.lm2:3457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3457)

- [`video\plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3406)

  **Форма вызова [`plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3406):**

  ```lm2
  video\pl_mpeg\plm_set_audio_lead_time(input_self input_lead_time)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1084) · [Адаптер LMX: video.lm2:3400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3400)

  Источник: [pl_mpeg.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-373) · [Адаптер LMX: video.lm2:3400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3400)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_e2adb93da36f5a9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:373 (pl_mpeg: plm_set_audio_lead_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-373) · [Адаптер LMX: video.lm2:3400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3400)

- [`video\plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L3490)

  Установите желаемый audio stream (0--3). Default 0.

  **Форма вызова [`plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L3490):**

  ```lm2
  video\pl_mpeg\plm_set_audio_stream(input_self input_stream_index)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1015) · [Адаптер LMX: video.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3483)

  Источник: [pl_mpeg.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-357) · [Адаптер LMX: video.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3483) · [pl_mpeg.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-359) · [Адаптер LMX: video.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3483)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_863a59573d2ce816).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:359 (pl_mpeg: plm_set_audio_stream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-359) · [Адаптер LMX: video.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3483)

- [`video\plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L3479)

  **Форма вызова [`plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L3479):**

  ```lm2
  video\pl_mpeg\plm_set_loop(input_self input_loop)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1114) · [Адаптер LMX: video.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3473)

  Источник: [pl_mpeg.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-394) · [Адаптер LMX: video.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3473)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_6244fb58bb4df129).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:394 (pl_mpeg: plm_set_loop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-394) · [Адаптер LMX: video.lm2:3473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3473)

- [`video\plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3469)

  **Форма вызова [`plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3469):**

  ```lm2
  video\pl_mpeg\plm_set_video_enabled(input_self input_enabled)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1029) · [Адаптер LMX: video.lm2:3457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3457)

  Источник: [pl_mpeg.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-326) · [Адаптер LMX: video.lm2:3457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3457)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ae210cf1c115cc84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:326 (pl_mpeg: plm_set_video_enabled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-326) · [Адаптер LMX: video.lm2:3457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3457)

- [`video\plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3253)

  ---------------------------------------------------------------------------- plm_video public API Декодирование видеоданных MPEG1 ("mpeg1") в необработанные frame YCrCb

  **Форма вызова [`plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3253):**

  ```lm2
  video\pl_mpeg\plm_video_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте видеодекодер с plm_buffer в качестве источника.

  </details>

  **Реализация в заголовке:** [pl_mpeg.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2779) · [Адаптер LMX: video.lm2:3243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3243)

  Источник: [pl_mpeg.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-671) · [Адаптер LMX: video.lm2:3243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3243) · [pl_mpeg.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-678) · [Адаптер LMX: video.lm2:3243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3243)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f49d2556caf8a110).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:678 (pl_mpeg: plm_video_create_with_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-678) · [Адаптер LMX: video.lm2:3243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3243)

- [`video\plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L4135)

  Уничтожьте видеодекодер и освободите все данные.

  **Форма вызова [`plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L4135):**

  ```lm2
  video\pl_mpeg\plm_video_destroy(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2794) · [Адаптер LMX: video.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4130)

  Источник: [pl_mpeg.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-681) · [Адаптер LMX: video.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4130) · [pl_mpeg.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-683) · [Адаптер LMX: video.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4130)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_82a6cf1cf026f9fe).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:683 (pl_mpeg: plm_video_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-683) · [Адаптер LMX: video.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4130)

- [`video\plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L4097)

  **Форма вызова [`plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L4097):**

  ```lm2
  video\pl_mpeg\plm_video_get_height(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2824) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

  Источник: [pl_mpeg.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-701) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_5b181c63126b1116).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:701 (pl_mpeg: plm_video_get_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-701) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

- [`video\plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L4082)

  **Форма вызова [`plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L4082):**

  ```lm2
  video\pl_mpeg\plm_video_get_pixel_aspect_ratio(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2812) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071)

  Источник: [pl_mpeg.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-695) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_11c894d27c3636c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:695 (pl_mpeg: plm_video_get_pixel_aspect_ratio)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-695) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071)

- [`video\plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L4088)

  Получите текущее внутреннее время в секундах.

  **Форма вызова [`plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L4088):**

  ```lm2
  video\pl_mpeg\plm_video_get_time(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2834) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071)

  Источник: [pl_mpeg.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-711) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071) · [pl_mpeg.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-713) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c368a65c09b02a93).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:713 (pl_mpeg: plm_video_get_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-713) · [Адаптер LMX: video.lm2:4071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4071)

- [`video\plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L4103)

  Получите ширину/высоту дисплея.

  **Форма вызова [`plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L4103):**

  ```lm2
  video\pl_mpeg\plm_video_get_width(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2818) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

  Источник: [pl_mpeg.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-698) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092) · [pl_mpeg.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-700) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_5e7281fc5dd157e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:700 (pl_mpeg: plm_video_get_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-700) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

- [`video\plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4109)

  Узнайте, закончился ли файл. Это будет очищено при перемотке назад.

  **Форма вызова [`plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4109):**

  ```lm2
  video\pl_mpeg\plm_video_has_ended(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2851) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

  Источник: [pl_mpeg.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-728) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092) · [pl_mpeg.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-730) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_dd869313f41fc605).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:730 (pl_mpeg: plm_video_has_ended)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-730) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

- [`video\plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L4115)

  Узнайте, был ли найден заголовок последовательности, и мы сможем точно сообщить о размерах и частоте кадров.

  **Форма вызова [`plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L4115):**

  ```lm2
  video\pl_mpeg\plm_video_has_header(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2921) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

  Источник: [pl_mpeg.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-686) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092) · [pl_mpeg.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-689) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2ce0c28e8a03479c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:689 (pl_mpeg: plm_video_has_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-689) · [Адаптер LMX: video.lm2:4092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4092)

- [`video\plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L4141)

  Перемотка внутреннего buffer. См. plm_buffer_rewind().

  **Форма вызова [`plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L4141):**

  ```lm2
  video\pl_mpeg\plm_video_rewind(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2843) · [Адаптер LMX: video.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4130)

  Источник: [pl_mpeg.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-723) · [Адаптер LMX: video.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4130) · [pl_mpeg.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-725) · [Адаптер LMX: video.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4130)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_42fd88dd5c232240).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:725 (pl_mpeg: plm_video_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-725) · [Адаптер LMX: video.lm2:4130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-4130)

- [`video\plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L3562)

  Установите режим "no delay". Если этот параметр включен, декодер предполагает, что видео *не* содержит B-frame. Это полезно для уменьшения задержки при потоковой передаче. По умолчанию — FALSE.

  **Форма вызова [`plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L3562):**

  ```lm2
  video\pl_mpeg\plm_video_set_no_delay(input_self input_no_delay)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2830) · [Адаптер LMX: video.lm2:3554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3554)

  Источник: [pl_mpeg.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-704) · [Адаптер LMX: video.lm2:3554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3554) · [pl_mpeg.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-708) · [Адаптер LMX: video.lm2:3554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3554)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ef8a04937f5a9069).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:708 (pl_mpeg: plm_video_set_no_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-708) · [Адаптер LMX: video.lm2:3554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3554)

- [`video\plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L3549)

  Установите текущее внутреннее время в секундах. Это полезно только в том случае, если вы манипулируете базовым видеобуфером и хотите установить правильные timestamp.

  **Форма вызова [`plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L3549):**

  ```lm2
  video\pl_mpeg\plm_video_set_time(input_self input_time)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2838) · [Адаптер LMX: video.lm2:3541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3541)

  Источник: [pl_mpeg.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-716) · [Адаптер LMX: video.lm2:3541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3541) · [pl_mpeg.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-720) · [Адаптер LMX: video.lm2:3541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_564dbdba3f98aa0b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Исходник C: pl_mpeg.h:720 (pl_mpeg: plm_video_set_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-720) · [Адаптер LMX: video.lm2:3541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3541)

<a id="example-capi_4b1df25f0240a045"></a>
### Пример на LMX · `jo_write_mpeg`

Откроем новый двоичный файл для записи. Для чёрного кадра 16 × 16 подготовим 1024 нулевых байта, по четыре байта на пиксель RGBX. Зададим 30 кадров в секунду.

```lm2
BlackVideoFrame:
    @FILE: file
    const: @uchar: pixels
    run:
        int:
            width := 16
            height := 16
            fps := 30
        video\jo_mpeg\jo_write_mpeg(file pixels width height fps)
```

В файл попадает кадр MPEG. У функции нет возвращаемого значения, поэтому ошибки записи нужно проверять у самого потока.

[`jo_write_mpeg`](../../docs/core_catalog/bindings/help/media_jo_mpeg.ru.md#method-capi_4b1df25f0240a045) · [Исходные данные](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2#L83) · [Проверка вызова](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2#L127)

**Практические примеры**

- [Закодировать короткий серый ролик MPEG-1](../../docs/core_catalog/bindings/help/media_jo_mpeg.ru.md#scenario-more_systems_mpeg_gray_clip)

<a id="example-capi_c159a44fbad96ea6"></a>
### Пример на LMX · `plm_buffer_get_remaining`

Создадим буфер MPEG поверх четырёх байтов `00 00 01 B3`. До чтения проверим, достаточно ли данных для четырёхбайтового кода начала последовательности.

```lm2
CanReadStartCode:
    @video\pl_mpeg\plm_buffer_t: buffer
    return: int
    run:
        size_t: remaining := video\pl_mpeg\plm_buffer_get_remaining(buffer)
        return: remaining >= 4
```

Все четыре байта ещё доступны. Проверка длины разрешает чтение, а сами байты определяют значение кода.

[`plm_buffer_get_remaining`](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c159a44fbad96ea6) · [Исходные данные](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2#L67)

**Практические примеры**

- [Преобразовать плоскости яркости и цвета в RGB](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#scenario-more_systems_plmpeg_yuv_rgb)

<a id="purpose-input"></a>
## Чтение и позиционирование

Потоковый буфер хранит ещё не обработанные байты. Для чтения из файла или пользовательского источника используются разные способы заполнения; позиционирование согласуется с возможностями источника.

**Аргументы:** `context` — Контекст nestegg: `read_reset` возвращает парсер к последнему корректному состоянию перед ошибкой `read_packet`.

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L2999)

  Сбросьте состояние синтаксического анализатора до последнего допустимого состояния перед сбоем nestegg_read_packet.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L2999):**

  ```lm2
  video\nestegg\nestegg_read_reset(input_context)
  ```

  <a id="worked-capi_e6da36f56a9a2c5a"></a>
  **Пример на LMX · `nestegg_read_reset`**

  Сверим ответ `nestegg_read_reset` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := video\nestegg\nestegg_read_reset(context), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [nestegg.c:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3437)

  Источник: [nestegg.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-386) · [Адаптер LMX: video.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2985) · [nestegg.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-390) · [Адаптер LMX: video.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2985)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e6da36f56a9a2c5a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:390 (nestegg: nestegg_read_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-390) · [Адаптер LMX: video.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2985)

<a id="purpose-configuration"></a>
## Контексты и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `enc`, `param`, `sizeof_persist`, `sizeof_scratch` | Encoder H264E, параметры изображения/кодирования и места для размеров постоянной и рабочей памяти в байтах. |
| `vbv_size_bytes`, `vbv_fullness_bytes` | Ёмкость и текущая заполненность видеобуфера VBV в байтах. |
| `pStorage`, `storage`, `dpb`, `pMb`, `pMbLayer`, `pMbStorage` | Состояние декодера, буфер опорных кадров и описания macroblock. |
| `pStrmData`, `strm`, `strmData`, `nuNext`, `pSeqParamSet`, `pPicParamSet`, `pSps1`, `pSps2` | Битовый поток, NAL и наборы параметров SPS/PPS для разбора и проверки. |
| `ref`, `pRef`, `fill`, `data`, `image`, `currImage`, `above`, `left`, `mb` | Опорные/текущие пиксели, соседние границы блока и буферы предсказания. |
| `width`, `height`, `partWidth`, `partHeight`, `blockWidth`, `blockHeight`, `x0`, `y0`, `fillScanLength` | Размеры и позиции обрабатываемых пиксельных блоков; `fillScanLength` — шаг строки целевого буфера. |
| `context`, `io`, `callback`, `max_offset`, `duration`, `scale` | Контейнер nestegg, callback ввода/журнала, граница чтения в байтах и места для длительности/временного масштаба в наносекундах. |
| `buffer`, `length`, `start_pos`, `end_pos`, `tstamp` | Байты для определения контейнера и выходные позиции cue в байтах/временная метка в наносекундах. |

- [`video\H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2393)

  Инициализировать сеанс кодирования

  **Результат:** -ноль в случае успеха
  -error code (H264E_STATUS_*), в случае неудачи

  **Форма вызова [`H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2393):**

  ```lm2
  video\minih264\H264E_init(input_enc input_param)
  ```

  **Реализация в заголовке:** [minih264e.h:11182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11182) · [Адаптер LMX: video.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2384)

  Источник: [minih264e.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-270) · [Адаптер LMX: video.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2384) · [minih264e.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-277) · [Адаптер LMX: video.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2384)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_2f2d699135e1cf63).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: minih264e.h:277 (minih264: H264E_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-277) · [Адаптер LMX: video.lm2:2384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2384)

- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2357)

  Это function "hack" для установки внутреннего состояния управления скоростью. Обратите внимание, что кодер позволяет приложению полностью игнорировать управление скоростью, поэтому эту function следует использовать только ленивым программистам, которые просто хотят изменить размер VBV, не реализуя пользовательское управление скоростью.

  **Форма вызова [`H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2357):**

  ```lm2
  video\minih264\H264E_set_vbv_state(input_enc input_vbv_size_bytes input_vbv_fullness_bytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что уровень H.264 определяется размером VBV при инициализации.

  </details>

  **Реализация в заголовке:** [minih264e.h:11708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11708) · [Адаптер LMX: video.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347)

  Источник: [minih264e.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-300) · [Адаптер LMX: video.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347) · [minih264e.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-308) · [Адаптер LMX: video.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_27a199f78f570bbc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: minih264e.h:308 (minih264: H264E_set_vbv_state)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-308) · [Адаптер LMX: video.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2347)

- [`video\H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L2411)

  Возвращает требования к постоянной и рабочей memory для заданных параметров кодирования.

  **Результат:** -ноль в случае успеха
  -error code (H264E_STATUS_*), в случае неудачи

  пример:

  int sizeof_persist, sizeof_scratch, error;
  H264E_persist_t * enc;
  H264E_scratch_t * scratch;

  error = H264E_sizeof(param, &sizeof_persist, &sizeof_scratch);
  if (!error)
  {
  enc     = malloc(sizeof_persist);
  scratch = malloc(sizeof_scratch);
  error = H264E_init(enc, param);
  }

  **Форма вызова [`H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L2411):**

  ```lm2
  video\minih264\H264E_sizeof(input_param input_sizeof_persist input_sizeof_scratch)
  ```

  **Реализация в заголовке:** [minih264e.h:11678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11678) · [Адаптер LMX: video.lm2:2398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398)

  Источник: [minih264e.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-242) · [Адаптер LMX: video.lm2:2398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398) · [minih264e.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-264) · [Адаптер LMX: video.lm2:2398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_456860c95259f83f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: minih264e.h:264 (minih264: H264E_sizeof)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-264) · [Адаптер LMX: video.lm2:2398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2398)

  <a id="scenario-more_systems_h264_key_frame"></a>
  **Закодировать ключевой кадр H.264**

  Подадим серый кадр YUV420 размером 16 × 16. Яркость занимает полную плоскость, две цветовые плоскости имеют половинный размер по каждой оси.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/media_minih264.lm2"

  MoreSystemsH264KeyFrame:
      return: int
      run:
          Minih264Native\CreateOptions: config
          Standard\memset(@config 0 sizeof(config))
          config\width := 16
          config\height := 16
          config\gop := 1
          config\const_input_flag := 1
          config\num_layers := 1
          int:
              persistentSize := 0
              scratchSize := 0
          Standard\assert(video\minih264\H264E_sizeof(@config @persistentSize @scratchSize) = Minih264Native\H264E_STATUS_SUCCESS())
          @video\minih264\H264E_persist_t: encoder := Standard\malloc(persistentSize)
          @video\minih264\H264E_scratch_t: scratch := Standard\malloc(scratchSize)
          @uchar: pixels := Standard\malloc(384)
          Standard\assert(encoder != 0 && scratch != 0 && pixels != 0)
          Standard\memset(pixels 128 384)
          Standard\assert(video\minih264\H264E_init(encoder @config) = Minih264Native\H264E_STATUS_SUCCESS())
          video\minih264\H264E_io_yuv_t: frame
          frame\yuv[0] := pixels
          frame\yuv[1] := @pixels[256]
          frame\yuv[2] := @pixels[320]
          frame\stride[0] := 16
          frame\stride[1] := 8
          frame\stride[2] := 8
          Minih264Native\RunOptions: options
          Standard\memset(@options 0 sizeof(options))
          options\frame_type := Minih264Native\H264E_FRAME_TYPE_KEY()
          options\encode_speed := Minih264Native\H264E_SPEED_FASTEST()
          options\desired_frame_bytes := 1000
          options\qp_min := 10
          options\qp_max := 20
          @uchar: encoded := 0
          int:
              size := 0
              sps := 0
              pps := 0
              idr := 0
          Standard\assert(video\minih264\H264E_encode(encoder scratch @options @frame @encoded @size) = Minih264Native\H264E_STATUS_SUCCESS())
          Standard\assert(encoded != 0 && size > 8)
          int: i := 0
          while: i + 3 < size
              if: encoded[i] = 0 && encoded[i + 1] = 0 && encoded[i + 2] = 1
                  int: kind := encoded[i + 3] & 31
                  sps := sps | (kind = 7)
                  pps := pps | (kind = 8)
                  idr := idr | (kind = 5)
              i += 1
          Standard\assert(sps && pps && idr)
          i := 0
          while: i < 384
              Standard\assert(pixels[i] = 128)
              i += 1
          Standard\free(pixels)
          Standard\free(scratch)
          Standard\free(encoder)
          Standard\puts("H.264 key frame: SPS, PPS and IDR present")
          return: 0
  ```

  Кодировщик создаёт параметры последовательности SPS, параметры кадра PPS и ключевой кадр IDR. Исходные пиксели остаются равными 128; выходной буфер принадлежит рабочей памяти кодировщика.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_key_frame.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_h264_key_frame.lm3&lang=ru&ref=main#line-1)

- [`video\abs`](../../docs/core_catalog/bindings/video.lm2#L64)

  **Форма вызова [`abs`](../../docs/core_catalog/bindings/video.lm2#L64):**

  ```lm2
  video\h264bsd\abs(input_a)
  ```

  Источник: [h264bsd_util.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-178) · [Адаптер LMX: video.lm2:59](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-59)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_964cfbb9c1c94a4c).

  **По теме:** [DevDocs: abs (связанная операция C)](https://devdocs.io/c/numeric/math/abs) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\clip`](../../docs/core_catalog/bindings/video.lm2#L75)

  **Форма вызова [`clip`](../../docs/core_catalog/bindings/video.lm2#L75):**

  ```lm2
  video\h264bsd\clip(input_x input_y input_z)
  ```

  Источник: [h264bsd_util.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-179) · [Адаптер LMX: video.lm2:68](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-68)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_cd69c1cba3d2e1c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L787)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK несуществующая или неверная комбинация наборов параметров, попытка изменить SPS с изображением, отличным от IDR MEMORY_ALLOCATION_ERROR сбой при memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L787):**

  ```lm2
  video\h264bsd\h264bsdActivateParamSets(input_pStorage input_ppsId input_isIdr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdActivateParamSets

  Функциональное описание:
  Активируйте определенную комбинацию SPS/PPS . Эта function должна вызываться в начале каждого изображения. Набор parameter изображения можно изменить по желанию, но набор parameter последовательности можно изменить только в том случае, если начальным изображением является изображение IDR.

  Когда новый SPS активирован, function выделяет memory для хранилищ макроблоков и карты групп слайсов и (повторно) инициализирует buffer декодированных изображений. Если это не первая активация, старые выделения освобождаются, и FreeDpb вызывается перед новыми выделениями.

  Входы:
  pointer pStorage на structure данных storage ppsId идентифицирует PPS, который необходимо активировать, идентификатор SPS, полученный из flag PPS
  isIdr           , указывающий, является ли изображение изображением IDR.

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_storage.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-297)

  Источник: [h264bsd_storage.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-265) · [h264bsd_storage.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-164) · [Адаптер LMX: video.lm2:774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-774)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_30389ad9f77b4304).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L877)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, неверные данные stream PARAM_SET_ERROR использование неверного набора параметров

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L877):**

  ```lm2
  video\h264bsd\h264bsdCheckAccessUnitBoundary(input_strm input_nuNext input_storage input_accessUnitBoundaryFlag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdCheckAccessUnitBoundary

  Функциональное описание:
  Проверьте, запускает ли следующий блок NAL новый блок доступа. Следующие условия определяют запуск новой единицы доступа:

  -NAL type агрегатов 6-11, 13-18 (e.g. SPS, PPS)

  Следующие условия проверены только для блоков NAL, значения сравниваются со значениями, полученными из предыдущего фрагмента:

  - type устройства NAL отличается (срез / срез IDR)
  -frame_num отличается
  -nal_ref_idc отличается, и одно из значений — 0
  -POC Информация отличается.
  -оба являются фрагментами IDR, а idr_pic_id отличается

  Входы:
  strm pointer на structure потоковых данных nuNext pointer на structure модуля NAL pointer на structure хранения

  Выходы:
  accessUnitBoundaryFlag здесь сохраняется результат, TRUE для границы блока доступа, FALSE в противном случае.

  </details>

  **Реализация C:** [h264bsd_storage.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-626)

  Источник: [h264bsd_storage.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-591) · [h264bsd_storage.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-168) · [Адаптер LMX: video.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-863)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_579f9a88f15a1e05).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L967)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L967):**

  ```lm2
  video\h264bsd\h264bsdCheckDeltaPicOrderCnt(input_pStrmData input_pSeqParamSet input_nalUnitType input_picOrderPresentFlag input_deltaPicOrderCnt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdCheckDeltaPicOrderCnt

  Функциональное описание:
  Просмотрите значения delta_pic_order_cnt[0]  и delta_pic_order_cnt[1]
   из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

  Входы:
  pStrmData pointer на structure данных stream pSeqParamSet pointer на активный SPS
  nalUnitType             type текущего модуля NAL picOrderPresentFlag flag, указывающий, присутствует ли delta_pic_order_cnt[1]
   в stream

  Выходы:
  Здесь хранятся значения deltaPicOrderCnt.

  </details>

  **Реализация C:** [h264bsd_slice_header.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1158)

  Источник: [h264bsd_slice_header.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1132) · [h264bsd_slice_header.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-166) · [Адаптер LMX: video.lm2:950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-950)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_0db8ed298694531d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L926)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L926):**

  ```lm2
  video\h264bsd\h264bsdCheckDeltaPicOrderCntBottom(input_pStrmData input_pSeqParamSet input_nalUnitType input_deltaPicOrderCntBottom)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdCheckDeltaPicOrderCntBottom

  Функциональное описание:
  Взгляните на значение delta_pic_order_cnt_bottom из заголовка среза.
  function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

  Входы:
  pStrmData pointer на structure данных stream. pSeqParamSet pointer на активный type SPS
  nalUnitType      текущего модуля NAL.

  Выходы:
  Здесь хранится значение deltaPicOrderCntBottom.

  </details>

  **Реализация C:** [h264bsd_slice_header.c:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1051)

  Источник: [h264bsd_slice_header.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1027) · [h264bsd_slice_header.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-160) · [Адаптер LMX: video.lm2:912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-912)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_1174148e5fbc6891).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L1169)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L1169):**

  ```lm2
  video\h264bsd\h264bsdCheckIdrPicId(input_pStrmData input_maxFrameNum input_nalUnitType input_idrPicId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdCheckIdrPicId

  Функциональное описание:
  Взгляните на значение idr_pic_id из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

  Входы:
  pStrmData pointer на structure данных stream maxFrameNum максимальный номер frame из активного SPS
  nalUnitType     type текущего модуля NAL

  Выходы:
  Здесь хранится значение idrPicId.

  </details>

  **Реализация C:** [h264bsd_slice_header.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-866)

  Источник: [h264bsd_slice_header.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-842) · [h264bsd_slice_header.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-148) · [Адаптер LMX: video.lm2:1155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1155)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6db9ea50442da3cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L945)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L945):**

  ```lm2
  video\h264bsd\h264bsdCheckPicOrderCntLsb(input_pStrmData input_pSeqParamSet input_nalUnitType input_picOrderCntLsb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdCheckPicOrderCntLsb

  Функциональное описание:
  Взгляните на значение pic_order_cnt_lsb из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

  Входы:
  pStrmData pointer на structure данных stream. pSeqParamSet pointer на активный type SPS
  nalUnitType      текущего модуля NAL.

  Выходы:
  Здесь хранится значение picOrderCntLsb.

  </details>

  **Реализация C:** [h264bsd_slice_header.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-951)

  Источник: [h264bsd_slice_header.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-927) · [h264bsd_slice_header.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-154) · [Адаптер LMX: video.lm2:931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e9dd66b725dd4ab7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L1062)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L1062):**

  ```lm2
  video\h264bsd\h264bsdCheckPpsId(input_pStrmData input_ppsId)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdCheckPpsId

  Функциональное описание:
  Взгляните на значение pic_parameter_set_id из заголовка среза. function не изменяет текущие позиции stream, а копирует structure данных stream в structure tmp, которая используется при доступе к данным stream.

  Входы:
  pStrmData pointer на structure данных stream

  Выходы:
  Здесь хранится значение picParamSetId.

  </details>

  **Реализация C:** [h264bsd_slice_header.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-731)

  Источник: [h264bsd_slice_header.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-709) · [h264bsd_slice_header.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-141) · [Адаптер LMX: video.lm2:1052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1052)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_cf139f0a061b16fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L1206)

  lint -e715 отключить информацию о lint nalUnitType не упоминается

  **Форма вызова [`h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L1206):**

  ```lm2
  video\h264bsd\h264bsdCheckPriorPicsFlag(input_noOutputOfPriorPicsFlag input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType)
  ```

  **Реализация C:** [h264bsd_slice_header.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1400)

  Источник: [h264bsd_slice_header.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1399) · [h264bsd_slice_header.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-180) · [Адаптер LMX: video.lm2:1191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1191)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_fefd7a42662d0e33).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L988)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L988):**

  ```lm2
  video\h264bsd\h264bsdCheckRedundantPicCnt(input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType input_redundantPicCnt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdCheckRedundantPicCnt

  Описание:
  Читает значение redundant_pic_cnt из заголовка среза без изменения текущей позиции stream. Для доступа к данным используется копия structure данных stream в structure tmp.

  Входы:
  pStrmData — pointer на structure данных stream.
  pSeqParamSet — pointer на активный SPS.
  pPicParamSet — pointer на активный PPS.
  nalUnitType — type текущего блока NAL.

  Выходы:
  redundantPicCnt — сюда записывается значение.

  </details>

  **Реализация C:** [h264bsd_slice_header.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1262)

  Источник: [h264bsd_slice_header.c:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1237) · [h264bsd_slice_header.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.h&lang=ru#line-173) · [Адаптер LMX: video.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-972)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7b562c93a5e8138e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L390)

  **Форма вызова [`h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L390):**

  ```lm2
  video\h264bsd\h264bsdClearMbLayer(input_pMbLayer input_size)
  ```

  Источник: [h264bsd_macroblock_layer.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-208) · [Адаптер LMX: video.lm2:383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-383)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6088d056e53aaeea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L1703)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L1703):**

  ```lm2
  video\h264bsd\h264bsdCompareSeqParamSets(input_pSps1 input_pSps2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdCompareSeqParamSets

  Функциональное описание:
  Сравните два набора parameter последовательности.

  Входы:
  pSps1 pointer на набор parameter последовательности pSps2 pointer на другой набор parameter последовательности

  Выходы:
  Наборы parameter последовательности 0 равны 1 в противном случае.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_seq_param_set.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=ru#line-509)

  Источник: [h264bsd_seq_param_set.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.c&lang=ru#line-492) · [h264bsd_seq_param_set.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_seq_param_set.h&lang=ru#line-84) · [Адаптер LMX: video.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1696)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6bc174804c2ab2a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L769)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L769):**

  ```lm2
  video\h264bsd\h264bsdComputeSliceGroupMap(input_pStorage input_sliceGroupChangeCycle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdComputeSliceGroupMap

  Функциональное описание:
  Вычислить карту группы срезов. Просто вызовите h264bsdDecodeSliceGroupMap с соответствующими parameter.

  Входы:
  pStorage pointer на structure хранения sliceGroupChangeCycle

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_storage.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-576)

  Источник: [h264bsd_storage.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-556) · [h264bsd_storage.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-165) · [Адаптер LMX: video.lm2:761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-761)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c7d4a661db36e98d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L594)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L594):**

  ```lm2
  video\h264bsd\h264bsdConceal(input_pStorage input_currImage input_sliceType)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdConceal

  Функциональное описание:
  Выполните скрытие ошибок для изображения. Два type сокрытия выполняются на основе sliceType:
  1) , копии предыдущего изображения для P-срезов.
  2) сокрытие от соседних пикселей для I-срезов

  Сокрытие I-type основано на идеях Ярно Тулкки.
  Алгоритм маскирования определяет коэффициенты частотной области на основе соседних пикселей, применяет integer преобразование (то же самое преобразование, которое используется при остаточной обработке) и использует результаты в качестве значений пикселей для скрытых макроблоков. Transform создает array 4x4, и одно значение пикселя должно использоваться для блоков яркости 4x4 и блоков цветности 2x2.

  Аналогичное сокрытие выполняется для всего изображения (выбор type основан на последнем успешно декодированном заголовке фрагмента изображения, но это обрабатывается вызывающей function). Понятно, что это может привести к неправильному type маскировки, когда изображение содержит оба type срезов. Однако определение type слайса макроблок за макроблоком невозможно выполнить из-за того, что невозможно узнать, какому слайсу принадлежит каждый поврежденный (не успешно декодированный) макроблок.

  Маскирование ошибок начинается с поиска первого правильно декодированного макроблока и сокрытия строки, содержащей рассматриваемый макроблок. После этого все макроблоки над рассматриваемой строкой скроются. Наконец, выполняется скрытие строк ниже.
  Порядок маскировки для изображения 4x4, где макроблок 9 является первым правильно декодированным, следующий (правильно декодированные макроблоки отмечены 'x', цифры указывают порядок маскирования):

  4  6  8 10
  3  5  7  9
  1  x x 2
  11 12 13 14

  Если все макроблоки изображения потеряны, маскированием является копирование предыдущего изображения для P-type и установка изображения в постоянный серый цвет (значение пикселя 128) для I-type.

  Скрытие устанавливает parameter квантования скрытых макроблоков на значение 40 и type макроблока на внутренний, чтобы включить фильтр деблокирования для сглаживания краев скрытых областей.

  Входы:
  pStorage pointer на structure хранения currImage pointer на текущую structure изображения sliceType type среза

  Выходы:
  Здесь будут записываться скрытые макроблоки currImage.

  </details>

  **Реализация C:** [h264bsd_conceal.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.c&lang=ru#line-124)

  Источник: [h264bsd_conceal.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.c&lang=ru#line-61) · [h264bsd_conceal.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_conceal.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-583)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_01075c0dd3ed3069).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L2022)

  ------------------------------------------------------------------------------

  **Результат:** количество ведущих нулей в кодовом слове

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L2022):**

  ```lm2
  video\h264bsd\h264bsdCountLeadingZeros(input_value input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.1 function: h264bsdCountLeadingZeros

  Функциональное описание:
  Подсчитайте ведущие нули в кодовом слове. Предполагается, что кодовое слово выровнено по правому краю, последний bit кодового слова в младшем разряде значения.

  Входы:
  значение длины кодового слова количество bit в кодовом слове

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_util.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-81)

  Источник: [h264bsd_util.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-61) · [h264bsd_util.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-166) · [Адаптер LMX: video.lm2:2013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2013)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d95083c99fbd0633).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L1378)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L1378):**

  ```lm2
  video\h264bsd\h264bsdFillBlock(input_ref input_fill input_x0 input_y0 input_width input_height input_blockWidth input_blockHeight input_fillScanLength)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdFillBlock

  Функциональное описание:
  Эта function получает блок эталонных пикселей. Он определяет, необходимо ли переполнение или нет, и неоднократно вызывает соответствующую function (с помощью pointer function), которая заполняет одну строку блока.
  Входы:
  ref pointer на опорный frame x0 координата x для блока y0 координата y для блока ширина ширина опорного frame высота высота опорного frame blockWidth ширина блока blockHeight высота блока fillScanLength длина строки в выходном array (пиксели)
  Выходы:
  заполнить pointer на array, в котором записан выходной блок

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_reconstruct.c:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-2244)

  Источник: [h264bsd_reconstruct.c:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-2222) · [h264bsd_reconstruct.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-72) · [Адаптер LMX: video.lm2:1363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1363)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7a04e6c7054e3e58).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:72 (h264bsd: h264bsdFillBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-72) · [Адаптер LMX: video.lm2:1363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1363)

- [`video\h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L1275)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L1275):**

  ```lm2
  video\h264bsd\h264bsdFillRow7(input_ref input_fill input_left input_center input_right)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdFillRow7

  Функциональное описание:
  Эта function получает ряд эталонных пикселей, когда горизонтальная координата частично отрицательна или частично больше ширины эталонного изображения (переполнение некоторых пикселей на левом и/или правом краю).
  Входы:
  ref pointer для ссылки на образцы левое количество пикселей для переполнения по левому краю центральное количество пикселей для копирования нужное количество пикселей для переполнения по правому краю
  Выходы:
  pointer заполнения, где хранятся образцы

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_reconstruct.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-2192)

  Источник: [h264bsd_reconstruct.c:2174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-2174) · [h264bsd_reconstruct.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-203) · [Адаптер LMX: video.lm2:1265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1265)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_69a14b56f2011420).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:203 (h264bsd: h264bsdFillRow7)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-203) · [Адаптер LMX: video.lm2:1265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1265)

- [`video\h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L1664)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L1664):**

  ```lm2
  video\h264bsd\h264bsdFlushDpb(input_dpb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdFlushDpb

  Функциональное описание:
  function для очистки DPB. function помещает все изображения, необходимые для отображения, в output buffer. Эта function должна вызываться в конце stream для получения изображений, буферизованных для целей переупорядочения отображения.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_dpb.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1501)

  Источник: [h264bsd_dpb.c:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1489) · [h264bsd_dpb.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-145) · [Адаптер LMX: video.lm2:1659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_acc63da2101fb572).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:145 (h264bsd: h264bsdFlushDpb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-145) · [Адаптер LMX: video.lm2:1659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)

- [`video\h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L1670)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L1670):**

  ```lm2
  video\h264bsd\h264bsdFreeDpb(input_dpb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdFreeDpb

  Функциональное описание:
  function освобождения памяти, зарезервированной для DPB.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_dpb.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1524)

  Источник: [h264bsd_dpb.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1515) · [h264bsd_dpb.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-147) · [Адаптер LMX: video.lm2:1659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6c972a1f804afe88).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:147 (h264bsd: h264bsdFreeDpb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-147) · [Адаптер LMX: video.lm2:1659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)

- [`video\h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L405)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседний макроблок NULL, если недоступен

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L405):**

  ```lm2
  video\h264bsd\h264bsdGetNeighbourMb(input_pMb input_neighbour)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdGetNeighbourMb

  Функциональное описание:
  Получить pointer на соседний макроблок.

  Входы:
  pMb pointer на structure макроблока макроблока, сосед которого является желаемым. Сосед указывает, какой сосед требуется.

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_neighbour.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-199)

  Источник: [h264bsd_neighbour.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-178) · [h264bsd_neighbour.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-69) · [Адаптер LMX: video.lm2:395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-395)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_fdbe85514e459fad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L348)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L348):**

  ```lm2
  video\h264bsd\h264bsdGetNeighbourPels(input_image input_above input_left input_mbNum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdGetNeighbourPels

  Функциональное описание:
  Получите значения пикселей из соседних макроблоков в array 'above' и 'left'.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_intra_prediction.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-545)

  Источник: [h264bsd_intra_prediction.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-535) · [h264bsd_intra_prediction.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=ru#line-64) · [Адаптер LMX: video.lm2:338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-338)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_687c36def289e346).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L223)

  ------------------------------------------------------------------------------

  **Результат:** pointer на желаемые данные эталонного изображения NULL, если указан неверный index или несуществующее изображение

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L223):**

  ```lm2
  video\h264bsd\h264bsdGetRefPicData(input_dpb input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdGetRefPicData

  Функциональное описание:
  function для получения данных опорного изображения из списка опорных изображений

  </details>

  **Реализация C:** [h264bsd_dpb.c:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-847)

  Источник: [h264bsd_dpb.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-833) · [h264bsd_dpb.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-122) · [Адаптер LMX: video.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-213)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_dfcb44ba833de815).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:122 (h264bsd: h264bsdGetRefPicData)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-122) · [Адаптер LMX: video.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-213)

- [`video\h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L260)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR, если memory allocation не удалось

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L260):**

  ```lm2
  video\h264bsd\h264bsdInitDpb(input_dpb input_picSizeInMbs input_dpbSize input_numRefFrames input_maxFrameNum input_noReordering)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdInitDpb

  Функциональное описание:
  function для инициализации DPB. Резервирует память для buffer, списка опорных изображений и output buffer. dpbSize указывает максимальный размер DPB, указанный levelIdc в stream.
  Если flag noReordering равен FALSE, то DPB сохраняет изображения dpbSize для целей изменения порядка отображения. С другой стороны, если flag TRUE, DPB хранит только эталонные изображения maxRefFrames.
  и выводит все изображения сразу.

  Входы:
  picSizeInMbs размер изображения в макроблоках dpbSize размер DPB (количество изображений) maxRefFrames максимальное количество опорных frame maxFrameNum максимальное количество frame noReordering flag, указывающий, что DPB не нужно готовиться к изменению порядка frame для отображения

  Выходы:
  pointer dpb на storage данных dpb

  </details>

  **Реализация C:** [h264bsd_dpb.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-981)

  Источник: [h264bsd_dpb.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-951) · [h264bsd_dpb.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-102) · [Адаптер LMX: video.lm2:246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-246)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_ad7b814ea506c5d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:102 (h264bsd: h264bsdInitDpb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-102) · [Адаптер LMX: video.lm2:246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-246)

- [`video\h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L560)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L560):**

  ```lm2
  video\h264bsd\h264bsdInitMbNeighbours(input_pMbStorage input_picWidth input_picSizeInMbs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdInitMbNeighbours

  Функциональное описание:
  Инициализируйте соседей макроблока. function устанавливает pointer соседних макроблоков в structure макроблоков так, чтобы они указывали на макроблоки слева, сверху, сверху справа и сверху слева.
  pointer устанавливаются NULL, если сосед не вписывается в картинку.

  Входы:
  picWidth ширина картинки в макроблоках picSizeInMbs уточнять не нужно

  Выходы:
  Здесь хранятся pointer соседей pMbStorage каждой structure mbStorage.

  </details>

  **Реализация C:** [h264bsd_neighbour.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-128)

  Источник: [h264bsd_neighbour.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-104) · [h264bsd_neighbour.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-66) · [Адаптер LMX: video.lm2:551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-551)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_22238c7504f53c6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L1677)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L1677):**

  ```lm2
  video\h264bsd\h264bsdInitRefPicList(input_dpb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdInitRefPicList

  Функциональное описание:
  function для инициализации списка эталонных изображений. function просто устанавливает pointer в списке в соответствии с картинками в buffer.
  Предполагается, что buffer содержит изображения, отсортированные в соответствии с тем, что стандарт H.264 говорит о исходном списке эталонных изображений.

  Входы:
  pointer dpb на structure данных dpb

  Выходы:
  field dpb 'list' инициализировано

  </details>

  **Реализация C:** [h264bsd_dpb.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1105)

  Источник: [h264bsd_dpb.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1084) · [h264bsd_dpb.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-118) · [Адаптер LMX: video.lm2:1659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_72a3187b4728ae36).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:118 (h264bsd: h264bsdInitRefPicList)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-118) · [Адаптер LMX: video.lm2:1659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1659)

- [`video\h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L1797)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L1797):**

  ```lm2
  video\h264bsd\h264bsdInitStorage(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя function: h264bsdInitStorage

  Функциональное описание:
  Инициализируйте structure storage. Устанавливает содержимое storage в '0', за исключением идентификаторов активных наборов parameter, которые инициализируются недопустимыми значениями.

  Входы:

  Выходы:
  Здесь хранятся инициализированные данные pStorage.

  </details>

  **Реализация C:** [h264bsd_storage.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-87)

  Источник: [h264bsd_storage.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-68) · [h264bsd_storage.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-158) · [Адаптер LMX: video.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_43ea02b036cd194e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L429)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка в прогнозировании вектора движения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L429):**

  ```lm2
  video\h264bsd\h264bsdInterPrediction(input_pMb input_pMbLayer input_dpb input_mbNum input_image input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdInterPrediction

  Функциональное описание:
  Обрабатывает один промежуточный макроблок. Выполняет прогнозирование вектора движения и восстанавливает макроблок прогнозирования. Записывает окончательный макроблок (прогноз + остаток) в выходное изображение (currImage).

  Входы:
  pMb pointer на информацию, специфичную для макроблока pMbLayer pointer на текущие данные макроблока из stream dpb pointer на buffer декодированного изображения mbNum текущий номер макроблока
  currImage pointer на pointer выходных данных изображения, где будет храниться прогнозируемый макроблок

  Выходы:
  structure pMb обновляется текущим макроблоком. currImage текущий макроблок записывается в изображение. Прогноз данных сохраняется здесь.

  </details>

  **Реализация C — варианты исходников:** [h264bsd_inter_prediction.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=ru#line-198) · [h264bsd_inter_prediction.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=ru#line-361)

  Источник: [h264bsd_inter_prediction.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.c&lang=ru#line-171) · [h264bsd_inter_prediction.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_inter_prediction.h&lang=ru#line-53) · [Адаптер LMX: video.lm2:410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-410)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_28e37bd1f0987b97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L1340)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L1340):**

  ```lm2
  video\h264bsd\h264bsdInterpolateChromaHor(input_pRef input_predPartChroma input_x0 input_y0 input_width input_height input_xFrac input_chromaPartWidth input_chromaPartHeight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdInterpolateChromaHor

  Функциональное описание:
  Эта function выполняет интерполяцию цветности в горизонтальном направлении. Перелив производится только в случае необходимости. Опорное изображение (pRef) считывается в правильной позиции, а предсказанная часть записывается в цветность макроблока (predPartChroma).

  Входы:
  pRef pointer на опорный frame Cb верхний левый угол x0 integer координата x для прогнозирования y0 integer координата y для прогнозирования ширина ширина опорного frame цветность в пикселях высота высота цветности опорного frame в пикселях xFrac горизонтальная доля для прогнозирования в 1/8 пикселях chromaPartWidth ширина прогнозируемая часть в пикселях chromaPartHeight высота прогнозируемой части в пикселях
  Выходы:
  predPartChroma pointer, куда записывается предсказанная часть

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_reconstruct.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-109)

  Источник: [h264bsd_reconstruct.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-86) · [h264bsd_reconstruct.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-83) · [Адаптер LMX: video.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1325)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_292820b9aef5ab22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:83 (h264bsd: h264bsdInterpolateChromaHor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-83) · [Адаптер LMX: video.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1325)

- [`video\h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L1479)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L1479):**

  ```lm2
  video\h264bsd\h264bsdInterpolateChromaHorVer(input_ref input_predPartChroma input_x0 input_y0 input_width input_height input_xFrac input_yFrac input_chromaPartWidth input_chromaPartHeight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdInterpolateChromaHorVer

  Функциональное описание:
  Эта function выполняет интерполяцию цветности в горизонтальном и вертикальном направлении. Перелив производится только в случае необходимости. Опорное изображение (ref) считывается в правильной позиции, а предсказанная часть записывается в цветность макроблока (predPartChroma).

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_reconstruct.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-301)

  Источник: [h264bsd_reconstruct.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-289) · [h264bsd_reconstruct.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-105) · [Адаптер LMX: video.lm2:1463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1463)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8a07b90eb85010f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:105 (h264bsd: h264bsdInterpolateChromaHorVer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-105) · [Адаптер LMX: video.lm2:1463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1463)

- [`video\h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L1359)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L1359):**

  ```lm2
  video\h264bsd\h264bsdInterpolateChromaVer(input_pRef input_predPartChroma input_x0 input_y0 input_width input_height input_yFrac input_chromaPartWidth input_chromaPartHeight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdInterpolateChromaVer

  Функциональное описание:
  Эта function выполняет интерполяцию цветности в вертикальном направлении.
  Перелив производится только в случае необходимости. Опорное изображение (pRef) считывается в правильной позиции, а предсказанная часть записывается в цветность макроблока (predPartChroma).

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_reconstruct.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-205)

  Источник: [h264bsd_reconstruct.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-193) · [h264bsd_reconstruct.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-94) · [Адаптер LMX: video.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1344)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_abc96977cdd27008).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:94 (h264bsd: h264bsdInterpolateChromaVer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-94) · [Адаптер LMX: video.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1344)

- [`video\h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L1294)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L1294):**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdInterpolateHorHalf

  Функциональное описание:
  function для выполнения горизонтальной интерполяции положения пикселя 'b' для блока. Перелив производится только в случае необходимости. Опорное изображение (ref) считывается в правильной позиции, а прогнозируемая часть записывается в array макроблоков (мб).

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_reconstruct.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-742)

  Источник: [h264bsd_reconstruct.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-730) · [h264bsd_reconstruct.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-138) · [Адаптер LMX: video.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_329ffed4f5c73b8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:138 (h264bsd: h264bsdInterpolateHorHalf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-138) · [Адаптер LMX: video.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)

- [`video\h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1396)

  **Форма вызова [`h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1396):**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
  ```

  **Реализация C:** [h264bsd_reconstruct.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-865)

  Источник: [h264bsd_reconstruct.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-148) · [Адаптер LMX: video.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1382)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_df782ee064db3416).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:148 (h264bsd: h264bsdInterpolateHorQuarter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-148) · [Адаптер LMX: video.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1382)

- [`video\h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1427)

  **Форма вызова [`h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1427):**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horVerOffset)
  ```

  **Реализация C:** [h264bsd_reconstruct.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1003)

  Источник: [h264bsd_reconstruct.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-159) · [Адаптер LMX: video.lm2:1413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1413)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c8d1cabd6db659b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:159 (h264bsd: h264bsdInterpolateHorVerQuarter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-159) · [Адаптер LMX: video.lm2:1413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1413)

- [`video\h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L1307)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L1307):**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdInterpolateMidHalf

  Функциональное описание:
  function для выполнения горизонтальной и вертикальной интерполяции положения пикселя 'j' для блока. Перелив производится только в случае необходимости.
  Опорное изображение (ref) считывается в правильной позиции, а прогнозируемая часть записывается в array макроблоков (мб).

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_reconstruct.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1209)

  Источник: [h264bsd_reconstruct.c:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1197) · [h264bsd_reconstruct.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-170) · [Адаптер LMX: video.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_20e234fad4438fd9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:170 (h264bsd: h264bsdInterpolateMidHalf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-170) · [Адаптер LMX: video.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)

- [`video\h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1409)

  **Форма вызова [`h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1409):**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
  ```

  **Реализация C:** [h264bsd_reconstruct.c:1599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1599)

  Источник: [h264bsd_reconstruct.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-191) · [Адаптер LMX: video.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1382)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_cfa505135aa089d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:191 (h264bsd: h264bsdInterpolateMidHorQuarter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-191) · [Адаптер LMX: video.lm2:1382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1382)

- [`video\h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1445)

  **Форма вызова [`h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1445):**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
  ```

  **Реализация C:** [h264bsd_reconstruct.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1395)

  Источник: [h264bsd_reconstruct.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-180) · [Адаптер LMX: video.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1431)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_17d2cec8eb918880).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:180 (h264bsd: h264bsdInterpolateMidVerQuarter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-180) · [Адаптер LMX: video.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1431)

- [`video\h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L1320)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L1320):**

  ```lm2
  video\h264bsd\h264bsdInterpolateVerHalf(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdInterpolateVerHalf

  Функциональное описание:
  function для выполнения вертикальной интерполяции положения пикселя 'h' для блока. Перелив производится только в случае необходимости. Опорное изображение (ref) считывается в правильной позиции, а прогнозируемая часть записывается в array макроблоков (мб).

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_reconstruct.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-490)

  Источник: [h264bsd_reconstruct.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-478) · [h264bsd_reconstruct.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-117) · [Адаптер LMX: video.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_b712f13b26b16e2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:117 (h264bsd: h264bsdInterpolateVerHalf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-117) · [Адаптер LMX: video.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1280)

- [`video\h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1458)

  **Форма вызова [`h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1458):**

  ```lm2
  video\h264bsd\h264bsdInterpolateVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
  ```

  **Реализация C:** [h264bsd_reconstruct.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-608)

  Источник: [h264bsd_reconstruct.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-127) · [Адаптер LMX: video.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1431)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_ef7fc9fd00a72f6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_reconstruct.h:127 (h264bsd: h264bsdInterpolateVerQuarter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.h&lang=ru#line-127) · [Адаптер LMX: video.lm2:1431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1431)

- [`video\h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L502)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L502):**

  ```lm2
  video\h264bsd\h264bsdIntra16x16Prediction(input_pMb input_data input_residual input_above input_left input_constrainedIntraPred)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: Intra16x16Prediction

  Функциональное описание:
  Выполните режим внутреннего прогнозирования 16x16 для пикселей яркости и добавьте остаток в прогноз. Полученные пиксели яркости сохраняются в array макроблоков 'data'.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_intra_prediction.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-627)

  Источник: [h264bsd_intra_prediction.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-616) · [h264bsd_intra_prediction.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=ru#line-58) · [Адаптер LMX: video.lm2:486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-486)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_446275260a8f3a01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L546)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L546):**

  ```lm2
  video\h264bsd\h264bsdIntra4x4Prediction(input_pMb input_data input_mbLayer input_above input_left input_constrainedIntraPred)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: Intra4x4Prediction

  Функциональное описание:
  Выполните внутреннее предсказание 4x4 для пикселей яркости и добавьте остаток в предсказание. Полученные пиксели яркости сохраняются в array макроблоков 'data'. Режим внутреннего прогнозирования 4x4 для каждого блока хранится в structure 'pMb'.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_intra_prediction.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-701)

  Источник: [h264bsd_intra_prediction.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-689) · [h264bsd_intra_prediction.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=ru#line-55) · [Адаптер LMX: video.lm2:529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-529)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_3ba0fd1fdcdb8fbf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L524)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L524):**

  ```lm2
  video\h264bsd\h264bsdIntraChromaPrediction(input_pMb input_data input_residual input_above input_left input_predMode input_constrainedIntraPred)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: IntraChromaPrediction

  Функциональное описание:
  Выполните внутреннее предсказание для пикселей цветности и добавьте остаток в предсказание. Полученные пиксели цветности сохраняются в 'data'.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_intra_prediction.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-845)

  Источник: [h264bsd_intra_prediction.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-835) · [h264bsd_intra_prediction.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=ru#line-61) · [Адаптер LMX: video.lm2:507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-507)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4b894d0350c67b9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L481)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка во внутреннем прогнозировании

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L481):**

  ```lm2
  video\h264bsd\h264bsdIntraPrediction(input_pMb input_mbLayer input_image input_mbNum input_constrainedIntraPred input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdIntraPrediction

  Функциональное описание:
  Обрабатывает один внутренний макроблок. Выполняет внутреннее прогнозирование, используя указанный режим прогнозирования. Записывает итоговый макроблок (прогноз + остаток) в выходное изображение (изображение)

  Входы:
  pMb pointer на информацию, специфичную для макроблока mbLayer pointer на текущие данные макроблока из изображения stream, pointer на выходное изображение mbNum текущий номер макроблока constrainedIntraPred flag, указывающий, используются ли соседние промежуточные макроблоки во внутреннем pointer данных прогнозирования, где будет храниться выходной макроблок

  Выходы:
  structure pMb обновляется с использованием текущего изображения макроблока. Текущий макроблок записывается в данные изображения. Здесь хранится текущий макроблок.

  </details>

  **Реализация C:** [h264bsd_intra_prediction.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-478)

  Источник: [h264bsd_intra_prediction.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.c&lang=ru#line-450) · [h264bsd_intra_prediction.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_intra_prediction.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-462)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d905bc8433842a0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L1691)

  ------------------------------------------------------------------------------

  **Результат:** Сосед TRUE доступен Сосед FALSE недоступен

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L1691):**

  ```lm2
  video\h264bsd\h264bsdIsNeighbourAvailable(input_pMb input_pNeighbour)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdIsNeighbourAvailable

  Функциональное описание:
  Проверьте, доступен ли соседний макроблок. Соседний макроблок считается доступным, если он находится внутри изображения и принадлежит тому же слайсу, что и текущий макроблок.

  Входы:
  pMb pointer на текущий макроблок pNeighbour pointer на соседний макроблок

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_neighbour.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-370)

  Источник: [h264bsd_neighbour.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-348) · [h264bsd_neighbour.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-71) · [Адаптер LMX: video.lm2:1682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1682)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4ca6aeee957e07bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L189)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неудача

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L189):**

  ```lm2
  video\h264bsd\h264bsdMarkDecRefPic(input_dpb input_mark input_image input_frameNum input_picOrderCnt input_isIdr input_picId input_numErrMbs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdMarkDecRefPic

  Функциональное описание:
  function для выполнения процесса маркировки эталонного изображения. Эту function следует вызывать как для эталонных, так и для неэталонных изображений.  Нестандартные изображения должны иметь pointer отметки, установленный на NULL.

  Входы:
  dpb pointer на structure данных DPB mark pointer на опорное изображение команды маркировки pointer изображения на текущее изображение, которое должно быть помещено в buffer frameNum номер frame текущего изображения picOrderCnt счетчик порядка изображений для текущего изображения isIdr flag, указывающий, является ли текущее изображение изображением IDR currentPicId идентификатор текущего изображения из приложения, сохраненный вместе с изображением numErrMbs количество скрытых макроблоков в текущем изображении, сохраненное вместе с изображением

  Выходы:
  dpb 'buffer' изменен, возможные выходные frame помещены в 'outBuf'.

  </details>

  **Реализация C:** [h264bsd_dpb.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-629)

  Источник: [h264bsd_dpb.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-596) · [h264bsd_dpb.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-130) · [Адаптер LMX: video.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-167)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d0a5348bd356ca82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:130 (h264bsd: h264bsdMarkDecRefPic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-130) · [Адаптер LMX: video.lm2:167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-167)

- [`video\h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L744)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L744):**

  ```lm2
  video\h264bsd\h264bsdMarkSliceCorrupted(input_pStorage input_firstMbInSlice)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.3 Имя function: h264bsdMarkSliceCorrupted

  Функциональное описание:
  Пометить макроблоки среза как поврежденные. Если в storage слайсов установлен lastMbAddr -> picWidhtInMbs (или хотя бы 10), макроблоки обратно из lastMbAddr помечаются как поврежденные. Однако, если lastMbAddr не установлен -> помечаются все макроблоки среза.

  Входы:
  pStorage pointer на structure хранения firstMbInSlice адрес первого макроблока в слайсе, он идентифицирует слайс, который должен быть помечен как поврежденный

  Выходы:
  pStorage        mbStorage  для поврежденных макроблоков обновлено

  </details>

  **Реализация C:** [h264bsd_slice_data.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=ru#line-298)

  Источник: [h264bsd_slice_data.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.c&lang=ru#line-275) · [h264bsd_slice_data.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_data.h&lang=ru#line-57) · [Адаптер LMX: video.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-736)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4def623b1bb73491).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L146)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L146):**

  ```lm2
  video\h264bsd\h264bsdMbPartPredMode(input_mbType)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdMbPartPredMode

  Функциональное описание:
  Возвращает режим прогнозирования type макроблока.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_macroblock_layer.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-254)

  Источник: [h264bsd_macroblock_layer.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-245) · [h264bsd_macroblock_layer.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-206) · [Адаптер LMX: video.lm2:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-140)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_a460881b55ccd7a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L1847)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_TRUE данных больше HANTRO_FALSE данных больше нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L1847):**

  ```lm2
  video\h264bsd\h264bsdMoreRbspData(input_strmData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.3 function: h264bsdMoreRbspData

  Функциональное описание:
  Проверьте, есть ли еще данные в текущем RBSP. Стандарт определяет эту function так, чтобы было больше данных, если
  -осталось более 8 bit или
  -последние bit не являются завершающими bit RBSP

  Входы:
  pStrmData pointer на structure данных stream

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_util.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-172)

  Источник: [h264bsd_util.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-150) · [h264bsd_util.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-172) · [Адаптер LMX: video.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1839)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_2e010c3bc7e85ca7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L1985)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L1985):**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockA(input_blockIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdNeighbour4x4BlockA

  Функциональное описание:
  Получите левый сосед блока. function возвращает pointer на таблицу, определенную в начале файла.

  Входы:
  blockIndex указывает блок, соседи которого нужны.

  Выходы:

  </details>

  **Реализация C:** [h264bsd_neighbour.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-242)

  Источник: [h264bsd_neighbour.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-224) · [h264bsd_neighbour.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-73) · [Адаптер LMX: video.lm2:1977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1977)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7077fa7d821a036d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L1993)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L1993):**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockB(input_blockIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdNeighbour4x4BlockB

  Функциональное описание:
  Поднимитесь выше соседа блока. function возвращает pointer на таблицу, определенную в начале файла.

  Входы:
  blockIndex указывает блок, соседи которого нужны.

  Выходы:

  </details>

  **Реализация C:** [h264bsd_neighbour.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-273)

  Источник: [h264bsd_neighbour.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-255) · [h264bsd_neighbour.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-74) · [Адаптер LMX: video.lm2:1977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1977)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_441e5a3b61c0859f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L2001)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L2001):**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockC(input_blockIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdNeighbour4x4BlockC

  Функциональное описание:
  Найдите правого соседа блока. function возвращает pointer на таблицу, определенную в начале файла.

  Входы:
  blockIndex указывает блок, соседи которого нужны.

  Выходы:

  </details>

  **Реализация C:** [h264bsd_neighbour.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-304)

  Источник: [h264bsd_neighbour.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-286) · [h264bsd_neighbour.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-75) · [Адаптер LMX: video.lm2:1977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1977)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_da7708e07403da08).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L2009)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L2009):**

  ```lm2
  video\h264bsd\h264bsdNeighbour4x4BlockD(input_blockIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdNeighbour4x4BlockD

  Функциональное описание:
  Получить верхнего левого соседа блока. function возвращает pointer на таблицу, определенную в начале файла.

  Входы:
  blockIndex указывает блок, соседи которого нужны.

  Выходы:

  </details>

  **Реализация C:** [h264bsd_neighbour.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-335)

  Источник: [h264bsd_neighbour.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.c&lang=ru#line-317) · [h264bsd_neighbour.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_neighbour.h&lang=ru#line-76) · [Адаптер LMX: video.lm2:1977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1977)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7d5e1c50547e4214).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L1239)

  ------------------------------------------------------------------------------

  **Результат:** адрес следующего макроблока 0, если ни один из следующих макроблоков не принадлежит той же группе слайсов, что и currMbAddr

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L1239):**

  ```lm2
  video\h264bsd\h264bsdNextMbAddress(input_pSliceGroupMap input_picSizeInMbs input_currMbAddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.4 function: h264bsdNextMbAddress

  Функциональное описание:
  Получить адрес следующего макроблока в текущей группе слайсов.

  Входы:
  pSliceGroupMap Группа слайсов для каждого макроблока picSizeInMbs Размер изображения currMbAddr с чего начать

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_util.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-219)

  Источник: [h264bsd_util.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-197) · [h264bsd_util.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-174) · [Адаптер LMX: video.lm2:1228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1228)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_5126d8296006af97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L156)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L156):**

  ```lm2
  video\h264bsd\h264bsdNumMbPart(input_mbType)
  ```

  <a id="worked-capi_8c122af9a1d95035"></a>
  **Пример на LMX · `h264bsdNumMbPart`**

  Соберём входные данные для `h264bsdNumMbPart` в одном описании метода.

  ```lm2
  ReadH264bsdNumMbPart:
      video\h264bsd\mbType_e: mbType
      return: video\h264bsd\u32
      run:
          return: video\h264bsd\h264bsdNumMbPart(mbType)
  ```

  При вызове `run` получим значение типа `u32`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdNumMbPart

  Функциональное описание:
  Возвращает количество разделов макроблока в type макроблока.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_macroblock_layer.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-282)

  Источник: [h264bsd_macroblock_layer.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-273) · [h264bsd_macroblock_layer.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-195) · [Адаптер LMX: video.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-150)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8c122af9a1d95035).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L1960)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L1960):**

  ```lm2
  video\h264bsd\h264bsdNumSubMbPart(input_subMbType)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdNumSubMbPart

  Функциональное описание:
  Возвращает количество подразделов в type субмакроблока.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_macroblock_layer.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-318)

  Источник: [h264bsd_macroblock_layer.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-309) · [h264bsd_macroblock_layer.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-196) · [Адаптер LMX: video.lm2:1954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1954)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4d9d9dcc53e87aab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L162)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L162):**

  ```lm2
  video\h264bsd\h264bsdPredModeIntra16x16(input_mbType)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdPredModeIntra16x16

  Функциональное описание:
  Возвращает режим прогнозирования для внутреннего макроблока 16x16.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_macroblock_layer.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-919)

  Источник: [h264bsd_macroblock_layer.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-910) · [h264bsd_macroblock_layer.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-204) · [Адаптер LMX: video.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-150)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_dc0ed52d2cdfae7c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L309)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успешно обработанные данные HANTRO_NOK находятся за пределами допустимого диапазона [-512, 511]

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L309):**

  ```lm2
  video\h264bsd\h264bsdProcessBlock(input_data input_qp input_skip input_coeffMap)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdProcessBlock

  Функциональное описание:
  function выполняет обратное зигзагообразное сканирование, обратное масштабирование и обратное преобразование для остаточного блока яркости или цветности.

  Входы:
  pointer данных на данные, подлежащие обработке. parameter квантования qp. Пропустить обработку данных[0], установить ненулевое значение, если коэффициент постоянного тока обрабатывается отдельно. coeffMap        16 lsb указывает, какие коэффициенты ненулевые, bit 0 (lsb) для коэффициента 0, bit 1 для коэффициента 1 и т. д.

  Выходы:
  данные обработанные данные

  </details>

  **Реализация C:** [h264bsd_transform.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-97)

  Источник: [h264bsd_transform.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-73) · [h264bsd_transform.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=ru#line-50) · [Адаптер LMX: video.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-297)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7601d609de7ec625).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L284)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L284):**

  ```lm2
  video\h264bsd\h264bsdProcessChromaDc(input_data input_qp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdProcessChromaDc

  Функциональное описание:
  function выполняет обратное преобразование и обратное масштабирование для блока коэффициентов цветности DC.

  Входы:
  pointer данных на данные, подлежащие обработке, parameter квантования qp

  Выходы:
  данные обработанные данные

  </details>

  **Реализация C:** [h264bsd_transform.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-359)

  Источник: [h264bsd_transform.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-340) · [h264bsd_transform.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=ru#line-52) · [Адаптер LMX: video.lm2:276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-276)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_3d41c472e7d9f2f5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L292)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L292):**

  ```lm2
  video\h264bsd\h264bsdProcessLumaDc(input_data input_qp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdProcessLumaDc

  Функциональное описание:
  function выполняет обратное зигзагообразное сканирование, обратное преобразование и обратное масштабирование для блока коэффициентов яркости DC.

  Входы:
  pointer данных на данные, подлежащие обработке, parameter квантования qp

  Выходы:
  данные обработанные данные

  </details>

  **Реализация C:** [h264bsd_transform.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-255)

  Источник: [h264bsd_transform.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.c&lang=ru#line-236) · [h264bsd_transform.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_transform.h&lang=ru#line-51) · [Адаптер LMX: video.lm2:276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-276)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c41a555846e8967f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L1855)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK      RBSP обнаружены конечные bit HANTRO_NOK в противном случае

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L1855):**

  ```lm2
  video\h264bsd\h264bsdRbspTrailingBits(input_strmData)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  5.2 function: h264bsdRbspTrailingBits

  Функциональное описание:
  Проверьте конечные bit payload необработанного байтового stream (RBSP), т. е. заполнение.
  Остальная часть текущего byte (весь byte, если byte уже выровнен) в buffer stream должна содержать bit '1', за которым следуют ноль или более bit '0'.

  Входы:
  pStrmData pointer на structure данных stream

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_util.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-124)

  Источник: [h264bsd_util.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.c&lang=ru#line-102) · [h264bsd_util.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_util.h&lang=ru#line-170) · [Адаптер LMX: video.lm2:1839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1839)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_caa7d5da9a81d948).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L208)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK, если в командах изменения порядка указаны несуществующие изображения.

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L208):**

  ```lm2
  video\h264bsd\h264bsdReorderRefPicList(input_dpb input_order input_currFrameNum input_numRefIdxActive)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdReorderRefPicList

  Функциональное описание:
  function для выполнения изменения порядка списка опорных изображений на основе команд изменения порядка, полученных в заголовке фрагмента. Подробности процесса см. в стандарте H.264.

  Входы:
  pointer dpb на structure хранения dpb, pointer порядка на команды изменения порядка currFrameNum номер текущего frame numRefIdxActive количество активных опорных index для текущего изображения

  Выходы:
  dpb 'list' field structure переупорядочено

  </details>

  **Реализация C:** [h264bsd_dpb.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-225)

  Источник: [h264bsd_dpb.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-199) · [h264bsd_dpb.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-124) · [Адаптер LMX: video.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-194)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_72f3c6d65475bb8e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:124 (h264bsd: h264bsdReorderRefPicList)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-124) · [Адаптер LMX: video.lm2:194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-194)

- [`video\h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L271)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L271):**

  ```lm2
  video\h264bsd\h264bsdResetDpb(input_dpb input_picSizeInMbs input_dpbSize input_numRefFrames input_maxFrameNum input_noReordering)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdResetDpb

  Функциональное описание:
  function сброса DPB. Эту function следует вызывать, когда слайс IDR (кроме первого) активирует новый набор parameter последовательности.
  function вызывает h264bsdFreeDpb для освобождения старой выделенной памяти и h264bsdInitDpb для повторной инициализации DPB. Те же входные, выходные и возвращаемые данные, что и для h264bsdInitDpb.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_dpb.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1061)

  Источник: [h264bsd_dpb.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.c&lang=ru#line-1048) · [h264bsd_dpb.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-110) · [Адаптер LMX: video.lm2:246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-246)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c1d16e32da79d3d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Исходник C: h264bsd_dpb.h:110 (h264bsd: h264bsdResetDpb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_dpb.h&lang=ru#line-110) · [Адаптер LMX: video.lm2:246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-246)

- [`video\h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L1804)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L1804):**

  ```lm2
  video\h264bsd\h264bsdResetStorage(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdResetStorage

  Функциональное описание:
  Сбросить содержимое storage. Это следует вызывать до начала обработки нового изображения.

  Входы:
  pStorage pointer на structure хранения

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_storage.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-441)

  Источник: [h264bsd_storage.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-421) · [h264bsd_storage.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-159) · [Адаптер LMX: video.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1778)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6045a21513f85652).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L609)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR ошибка при memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L609):**

  ```lm2
  video\h264bsd\h264bsdStorePicParamSet(input_pStorage input_pPicParamSet)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdStorePicParamSet

  Функциональное описание:
  Сохраните набор parameter изображения в storage. Если активный PPS перезаписан -> проверьте, изменяется ли активный SPS, и если да, -> установите parameter для принудительной повторной активации наборов parameter.

  Входы:
  pStorage pointer на structure хранения pPicParamSet pointer на набор parameter для сохранения

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_storage.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-210)

  Источник: [h264bsd_storage.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-188) · [h264bsd_storage.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-163) · [Адаптер LMX: video.lm2:599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-599)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4c539e78770fd624).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L624)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR ошибка при memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L624):**

  ```lm2
  video\h264bsd\h264bsdStoreSeqParamSet(input_pStorage input_pSeqParamSet)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdStoreSeqParamSet

  Функциональное описание:
  Сохраните набор parameter последовательности в storage. Если активный SPS перезаписан -> проверьте, изменилось ли содержимое, и если да, установите parameter, чтобы принудительно повторно активировать наборы parameter.

  Входы:
  pStorage pointer на structure хранения pSeqParamSet pointer на набор parameter для сохранения

  Выходы:
  нет

  </details>

  **Реализация C:** [h264bsd_storage.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-127)

  Источник: [h264bsd_storage.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-104) · [h264bsd_storage.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-162) · [Адаптер LMX: video.lm2:614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-614)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_09fdf163378b50fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L1950)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L1950):**

  ```lm2
  video\h264bsd\h264bsdSubMbPartMode(input_subMbType)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdSubMbPartMode

  Функциональное описание:
  Возвращает режим подраздела макроблока.

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_macroblock_layer.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-1433)

  Источник: [h264bsd_macroblock_layer.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.c&lang=ru#line-1424) · [h264bsd_macroblock_layer.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_macroblock_layer.h&lang=ru#line-198) · [Адаптер LMX: video.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1944)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e48290d94100ed56).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1766)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1766):**

  ```lm2
  video\h264bsd\h264bsdValidParamSets(input_pStorage)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: h264bsdValidParamSets

  Функциональное описание:
  Проверьте, существует ли в storage допустимая комбинация SPS/PPS .
  function пробует каждый PPS в buffer и проверяет, существует ли соответствующий SPS, и вызывает CheckPps, чтобы определить, соответствует ли PPS размерам изображения SPS.

  Входы:
  pStorage pointer на structure хранения

  Выходы:
  HANTRO_OK есть хотя бы одна допустимая комбинация HANTRO_NOK действительные комбинации не найдены

  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [h264bsd_storage.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-863)

  Источник: [h264bsd_storage.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.c&lang=ru#line-843) · [h264bsd_storage.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_storage.h&lang=ru#line-174) · [Адаптер LMX: video.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-1708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_88a711d626c8030a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L3008)

  Уничтожьте context гнезда и освободите связанную memory.

  **Форма вызова [`nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L3008):**

  ```lm2
  video\nestegg\nestegg_destroy(input_context)
  ```

  **Реализация C:** [nestegg.c:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2755)

  Источник: [nestegg.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-231) · [Адаптер LMX: video.lm2:3003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3003) · [nestegg.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-233) · [Адаптер LMX: video.lm2:3003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3003)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_bf627c39be5dfc64).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:233 (nestegg: nestegg_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-233) · [Адаптер LMX: video.lm2:3003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-3003)

- [`video\nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2655)

  Запросите продолжительность медиапотока в наносекундах.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2655):**

  ```lm2
  video\nestegg\nestegg_duration(input_context input_duration)
  ```

  **Реализация C:** [nestegg.c:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2765)

  Источник: [nestegg.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-235) · [Адаптер LMX: video.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2646) · [nestegg.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-240) · [Адаптер LMX: video.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2646)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_bf4e76c6c116bd73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:240 (nestegg: nestegg_duration)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-240) · [Адаптер LMX: video.lm2:2646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2646)

- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2771)

  Запросите начальное и конечное offset для определенного кластера.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2771):**

  ```lm2
  video\nestegg\nestegg_get_cue_point(input_context input_cluster_num input_max_offset input_start_pos input_end_pos input_tstamp)
  ```

  **Реализация C:** [nestegg.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2803)

  Источник: [nestegg.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-258) · [Адаптер LMX: video.lm2:2755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2755) · [nestegg.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-268) · [Адаптер LMX: video.lm2:2755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2755)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_9d7e3bfa6b458193).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:268 (nestegg: nestegg_get_cue_point)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-268) · [Адаптер LMX: video.lm2:2755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2755)

- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L2992)

  Запросите наличие подсказок.

  **Результат:** 0 В СМИ нет никаких намеков.
  1 В СМИ есть подсказки.

  **Форма вызова [`nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L2992):**

  ```lm2
  video\nestegg\nestegg_has_cues(input_context)
  ```

  **Реализация C:** [nestegg.c:3953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3953)

  Источник: [nestegg.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-548) · [Адаптер LMX: video.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2985) · [nestegg.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-552) · [Адаптер LMX: video.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2985)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_17acc50677033048).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:552 (nestegg: nestegg_has_cues)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-552) · [Адаптер LMX: video.lm2:2985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2985)

- [`video\nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2908)

  Инициализируйте context Nesteg. Во время инициализации анализатор будет считывать в stream обработки все элементы до тех пор, пока не будет достигнут первый блок мультимедиа. На этом этапе все метаданные трека обработаны.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2908):**

  ```lm2
  video\nestegg\nestegg_init(input_context input_io input_callback input_max_offset)
  ```

  **Реализация C:** [nestegg.c:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2675)

  Источник: [nestegg.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-220) · [Адаптер LMX: video.lm2:2894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2894) · [nestegg.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-229) · [Адаптер LMX: video.lm2:2894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2894)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e5ab1d9446f52ebb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:229 (nestegg: nestegg_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-229) · [Адаптер LMX: video.lm2:2894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2894)

- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2434)

  Попробуйте определить, похож ли buffer на начало файла Mkv.

  **Результат:** 0 Этот файл не является файлом MKV.
  1 Файл имеет формат Mkv Mkv.

  **Форма вызова [`nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2434):**

  ```lm2
  video\nestegg\nestegg_sniff_mkv(input_buffer input_length)
  ```

  **Реализация C:** [nestegg.c:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3981)

  Источник: [nestegg.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-561) · [Адаптер LMX: video.lm2:2425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2425) · [nestegg.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-566) · [Адаптер LMX: video.lm2:2425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2425)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_66f52b7e9b1664f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:566 (nestegg: nestegg_sniff_mkv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-566) · [Адаптер LMX: video.lm2:2425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2425)

- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2442)

  Попробуйте определить, похож ли buffer на начало файла WebM.

  **Результат:** 0 Этот файл не является файлом WebM.
  1 Это файл WebM.

  **Форма вызова [`nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2442):**

  ```lm2
  video\nestegg\nestegg_sniff_webm(input_buffer input_length)
  ```

  **Реализация C:** [nestegg.c:3976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3976)

  Источник: [nestegg.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-554) · [Адаптер LMX: video.lm2:2425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2425) · [nestegg.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-559) · [Адаптер LMX: video.lm2:2425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2425)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_10edd758cdb5fa82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:559 (nestegg: nestegg_sniff_webm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-559) · [Адаптер LMX: video.lm2:2425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2425)

  <a id="scenario-more_systems_webm_signature"></a>
  **Отличить WebM по заголовку EBML**

  EBML хранит поля с идентификатором и длиной; поле DocType сообщает тип контейнера. Передадим минимальный заголовок с DocType=webm.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsWebmSignature:
      return: int
      run:
          []uchar: header := [0x1a 0x45 0xdf 0xa3 0x87 0x42 0x82 0x84 119 101 98 109]
          Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 12) = 1)
          Standard\assert(video\nestegg\nestegg_sniff_mkv(@header[0] 12) = 0)
          Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 4) = 0)
          Standard\puts("EBML DocType: WebM accepted, Matroska rejected")
          return: 0
  ```

  Проверка WebM принимает заголовок, проверка Matroska его не принимает. Обрезанный до четырёх байтов ввод также не распознаётся как WebM.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.lm3&lang=ru&ref=main#line-1)

- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2682)

  Запросите масштаб tstamp медиапотока в наносекундах.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2682):**

  ```lm2
  video\nestegg\nestegg_tstamp_scale(input_context input_scale)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. timestamp, представленные negtegg, масштабируются на это значение перед представлением вызывающему объекту.

  </details>

  **Реализация C:** [nestegg.c:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2787)

  Источник: [nestegg.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-242) · [Адаптер LMX: video.lm2:2673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2673) · [nestegg.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-249) · [Адаптер LMX: video.lm2:2673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2673)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e8192bcbe59db5ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Исходник C: nestegg.h:249 (nestegg: nestegg_tstamp_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Finclude%2Fnestegg%2Fnestegg.h&lang=ru#line-249) · [Адаптер LMX: video.lm2:2673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fvideo.lm2&lang=ru#line-2673)

<a id="example-capi_456860c95259f83f"></a>
### Пример на LMX · `H264E_sizeof`

В параметрах кодировщика H.264 зададим ширину 15 и высоту 16, включим `const_input_flag` и выберем один слой. Подготовим два поля для размеров памяти.

```lm2
OddFrameWidth:
    const: @video\minih264\H264E_create_param_t: options
    @int: stateSize scratchSize
    return: int
    run:
        return: video\minih264\H264E_sizeof(options stateSize scratchSize)
```

Код 5 указывает на нечётную ширину. Размеры ещё не рассчитаны. Повторим запрос с чётной шириной до выделения памяти.

[`H264E_sizeof`](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_456860c95259f83f) · [Исходные данные](../../docs/core_catalog/bindings/media_minih264.help.lm2#L67) · [Проверка вызова](../../docs/core_catalog/bindings/media_minih264.help.lm2#L96)

**Практические примеры**

- [Закодировать ключевой кадр H.264](../../docs/core_catalog/bindings/help/media_minih264.ru.md#scenario-more_systems_h264_key_frame)

<a id="example-capi_d95083c99fbd0633"></a>
### Пример на LMX · `h264bsdCountLeadingZeros`

Прочитаем восьмибитное кодовое слово `00000001`. В функцию передадим его значение 1 и длину 8, чтобы сохранить информацию о старших нулях.

```lm2
LeadingZeros:
    return: video\h264bsd\u32
    run:
        video\h264bsd\u32: word := 1
        video\h264bsd\u32: bitCount := 8
        return: video\h264bsd\h264bsdCountLeadingZeros(word bitCount)
```

До первой единицы расположены семь нулей. Та же единица в четырёхбитном слове дала бы три нуля.

[`h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d95083c99fbd0633) · [Исходные данные](../../docs/core_catalog/bindings/media_h264bsd.help.lm2#L59) · [Проверка вызова](../../docs/core_catalog/bindings/media_h264bsd.help.lm2#L73)

**Практические примеры**

- [Прочитать три числа из битового потока H.264](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#scenario-more_systems_h264_golomb)

<a id="example-capi_10edd758cdb5fa82"></a>
### Пример на LMX · `nestegg_sniff_webm`

Проверим, могут ли четыре нулевых байта начинать запись WebM.

```lm2
DetectWebm:
    const: @uchar: header
    return: int
    run:
        size_t: length := 4
        return: video\nestegg\nestegg_sniff_webm(header length)
```

Результат 0 означает отсутствие обязательного заголовка EBML, с которого начинается файл WebM.

[`nestegg_sniff_webm`](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_10edd758cdb5fa82) · [Исходные данные](../../docs/core_catalog/bindings/media_nestegg.help.lm2#L58) · [Проверка вызова](../../docs/core_catalog/bindings/media_nestegg.help.lm2#L73)

**Практические примеры**

- [Отличить WebM по заголовку EBML](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#scenario-more_systems_webm_signature)
