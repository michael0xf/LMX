# Видео

Видео — библиотеки h264bsd, jo_mpeg, minih264, nestegg и pl_mpeg.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `video`.

Контейнер сначала разбирается на потоки и пакеты, после чего декодер получает сжатые данные и выдаёт кадры. Кодировщик выполняет обратную задачу: принимает кадры заданного формата и записывает сжатый поток.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| h264bsd | [Справка](../../docs/core_catalog/bindings/media_h264bsd.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L8) | Декодирование H.264 и скалярные операции кодовых слов в профиле без NEON. |
| jo_mpeg | [Справка](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_jo_mpeg.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2319) | Запись видеокадров в поток MPEG. |
| minih264 | [Справка](../../docs/core_catalog/bindings/media_minih264.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_minih264.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2341) | Кодирование H.264 с постоянной и временной памятью вызывающего после проверки параметров кадра. |
| nestegg | [Справка](../../docs/core_catalog/bindings/media_nestegg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L2471) | Демультиплексирование WebM/Matroska и проверка заголовков контейнера без сетевого соединения. |
| pl_mpeg | [Справка](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/video.lm2#L3154) | Демультиплексирование и декодирование потоков MPEG через явно заданные буферы и обработчики. |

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

  Источник: [h264bsd_decoder.h:88](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_5951aef988d939ad).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdAlloc](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L88)

- [`video\h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L1734)

  ------------------------------------------------------------------------------

  **Результат:** pointer на область memory для изображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdAllocateDpbImage`](../../docs/core_catalog/bindings/video.lm2#L1734):**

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

  Источник: [h264bsd_dpb.c:863](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L863) · [h264bsd_dpb.h:120](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c493a317820c48d2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdAllocateDpbImage](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L120)

- [`video\h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L1232)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckFrameNum`](../../docs/core_catalog/bindings/video.lm2#L1232):**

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

  Источник: [h264bsd_slice_header.c:768](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L768) · [h264bsd_slice_header.h:143](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_81591d8beefe24c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L277)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка в маркировке эталонного изображения скользящего окна или frameNum, равное предыдущему опорному frame, использованному для эталонного изображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckGapsInFrameNum`](../../docs/core_catalog/bindings/video.lm2#L277):**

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

  Источник: [h264bsd_dpb.c:1216](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1216) · [h264bsd_dpb.h:140](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_854002bebf34e96e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdCheckGapsInFrameNum](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L140)

- [`video\h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1797)

  ------------------------------------------------------------------------------

  **Результат:** 1 найдена хотя бы одна допустимая комбинация SPS/PPS  0 не найдено допустимых комбинаций наборов параметров

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1797):**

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

  Источник: [h264bsd_decoder.c:847](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L847) · [h264bsd_decoder.h:82](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_90e7a9011b0c9f94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdCheckValidParamSets](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L82)

- [`video\h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L1619)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdConvertToBGRA`](../../docs/core_catalog/bindings/video.lm2#L1619):**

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

  Источник: [h264bsd_decoder.c:1219](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1219) · [h264bsd_decoder.h:92](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_98a5337727438e35).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdConvertToBGRA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L92)

- [`video\h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L1629)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdConvertToRGBA`](../../docs/core_catalog/bindings/video.lm2#L1629):**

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

  Источник: [h264bsd_decoder.c:1138](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1138) · [h264bsd_decoder.h:91](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_264231cb63c00539).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdConvertToRGBA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L91)

- [`video\h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L1639)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdConvertToYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L1639):**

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

  Источник: [h264bsd_decoder.c:1300](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1300) · [h264bsd_decoder.h:93](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_29584b41e7b9e2a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdConvertToYCbCrA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L93)

- [`video\h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L759)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCroppingParams`](../../docs/core_catalog/bindings/video.lm2#L759):**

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

  Источник: [h264bsd_decoder.c:947](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L947) · [h264bsd_decoder.h:78](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_439d7a02394763d4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdCroppingParams](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L78)

- [`video\h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L782)

  ------------------------------------------------------------------------------

  **Результат:** H264BSD_RDY декодирование завершено, ничего особенного H264BSD_PIC_RDY декодирование изображения завершено H264BSD_HDRS_RDY активированы наборы параметров, можно прочитать такую информацию, как размеры изображения и т. д. H264BSD_ERROR ошибка при декодировании H264BSD_PARAM_SET_ERROR серьезная ошибка при декодировании, не удалось активировать наборы параметров

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecode`](../../docs/core_catalog/bindings/video.lm2#L782):**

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

  Источник: [h264bsd_decoder.c:115](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L115) · [h264bsd_decoder.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c1b625c2f0adf553).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdDecode](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L65)

- [`video\h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L1157)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeExpGolombMapped`](../../docs/core_catalog/bindings/video.lm2#L1157):**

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

  Источник: [h264bsd_vlc.c:278](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L278) · [h264bsd_vlc.h:57](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_178837f759e78f26).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L853)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeExpGolombSigned`](../../docs/core_catalog/bindings/video.lm2#L853):**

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

  Источник: [h264bsd_vlc.c:203](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L203) · [h264bsd_vlc.h:55](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_a0d615548b14b32e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L1141)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeExpGolombTruncated`](../../docs/core_catalog/bindings/video.lm2#L1141):**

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

  Источник: [h264bsd_vlc.c:333](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L333) · [h264bsd_vlc.h:60](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_79617c18407b9545).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L1124)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, не найдено допустимое кодовое слово, обратите внимание на исключение с BIG_CODE_NUM

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeExpGolombUnsigned`](../../docs/core_catalog/bindings/video.lm2#L1124):**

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

  Источник: [h264bsd_vlc.c:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.c#L71) · [h264bsd_vlc.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vlc.h#L53)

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
          []uchar: bytes [0xa6]
          video\h264bsd\strmData_t: stream
          stream\pStrmBuffStart := @bytes[0]
          stream\pStrmCurrPos := @bytes[0]
          stream\bitPosInWord := 0
          stream\strmBuffSize := 1
          stream\strmBuffReadBits := 0
          uint: value 99
          uint: expected 0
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

- [`video\h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L498)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка при декодировании макроблока

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeMacroblock`](../../docs/core_catalog/bindings/video.lm2#L498):**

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

  Источник: [h264bsd_macroblock_layer.c:938](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L938) · [h264bsd_macroblock_layer.h:200](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L200)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f127c7289ff61b3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L894)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK конец stream или ошибка в stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeMacroblockLayer`](../../docs/core_catalog/bindings/video.lm2#L894):**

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

  Источник: [h264bsd_macroblock_layer.c:112](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L112) · [h264bsd_macroblock_layer.h:191](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_1d8d36d391e6dd1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L909)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверная информация заголовка модуля NAL

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeNalUnit`](../../docs/core_catalog/bindings/video.lm2#L909):**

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

  Источник: [h264bsd_nal_unit.c:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_nal_unit.c#L50) · [h264bsd_nal_unit.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_nal_unit.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6f60c16618fc31a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L619)

  ------------------------------------------------------------------------------

  **Результат:** количество заказов фотографий

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodePicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L619):**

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

  Источник: [h264bsd_pic_order_cnt.c:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_order_cnt.c#L50) · [h264bsd_pic_order_cnt.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_order_cnt.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f39c65f309ebcf44).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L943)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK сбой, неверная информация или конец stream MEMORY_ALLOCATION_ERROR для сбоя memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L943):**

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

  Источник: [h264bsd_pic_param_set.c:59](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_param_set.c#L59) · [h264bsd_pic_param_set.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_pic_param_set.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_be94eaeff1db64dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L873)

  ------------------------------------------------------------------------------

  **Результат:** numCoeffs по bit [4,11]  в случае успеха coeffMap по bit [16,31]  в случае успеха, это битовая карта, где каждый bit указывает, был ли соответствующий коэффициент нулевым (0) или ненулевым (1)
  HANTRO_NOK            end stream или ошибкой в stream)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeResidualBlockCavlc`](../../docs/core_catalog/bindings/video.lm2#L873):**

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

  Источник: [h264bsd_cavlc.c:724](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_cavlc.c#L724) · [h264bsd_cavlc.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_cavlc.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_020e9d6074e0b5d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L1055)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeSeiMessage`](../../docs/core_catalog/bindings/video.lm2#L1055):**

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

  Источник: [h264bsd_sei.c:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_sei.c#L166) · [h264bsd_sei.h:246](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_sei.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_797ef26fa893361f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L958)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK сбой, неверная информация или конец stream MEMORY_ALLOCATION_ERROR для сбоя memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L958):**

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

  Источник: [h264bsd_seq_param_set.c:60](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.c#L60) · [h264bsd_seq_param_set.h:81](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e90b532a937a7790).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L1095)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeSliceData`](../../docs/core_catalog/bindings/video.lm2#L1095):**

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

  Источник: [h264bsd_slice_data.c:56](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.c#L56) · [h264bsd_slice_data.h:54](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_9ba2b212d6e708d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L1270)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L1270):**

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

  Источник: [h264bsd_slice_group_map.c:480](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_group_map.c#L480) · [h264bsd_slice_group_map.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_group_map.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_b543ee9a4291dc61).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L1076)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream или конец stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeSliceHeader`](../../docs/core_catalog/bindings/video.lm2#L1076):**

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

  Источник: [h264bsd_slice_header.c:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L74) · [h264bsd_slice_header.h:135](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c50b0b5fcf92f1b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L1172)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream или конец stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDecodeVuiParameters`](../../docs/core_catalog/bindings/video.lm2#L1172):**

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

  Источник: [h264bsd_vui.c:63](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vui.c#L63) · [h264bsd_vui.h:127](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_vui.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_1617ef3ec9108f8f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L1722)

  ------------------------------------------------------------------------------

  **Результат:** pointer на structure выходного изображения, NULL, если нет изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdDpbOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L1722):**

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

  Источник: [h264bsd_dpb.c:1460](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1460) · [h264bsd_dpb.h:143](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_56edf3d82b3b6999).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdDpbOutputPicture](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L143)

- [`video\h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L362)

  **Форма вызова [`h264bsdFilterPicture`](../../docs/core_catalog/bindings/video.lm2#L362):**

  ```lm2
  video\h264bsd\h264bsdFilterPicture(input_image input_mb)
  ```

  **Реализация C — варианты исходников:** [h264bsd_deblocking.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=ru#line-575) · [h264bsd_deblocking.c:1775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_deblocking.c&lang=ru#line-1775)

  Источник: [h264bsd_deblocking.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_deblocking.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_dc57902dcaabb57f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L1864)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFlushBuffer`](../../docs/core_catalog/bindings/video.lm2#L1864):**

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

  Источник: [h264bsd_decoder.c:822](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L822) · [h264bsd_decoder.h:84](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_3f1b68bc2b3b62eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdFlushBuffer](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L84)

- [`video\h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L1871)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFree`](../../docs/core_catalog/bindings/video.lm2#L1871):**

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

  Источник: [h264bsd_decoder.c:1115](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1115) · [h264bsd_decoder.h:89](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c7c21b60f0282daa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdFree](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L89)

- [`video\h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L808)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInit`](../../docs/core_catalog/bindings/video.lm2#L808):**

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

  Источник: [h264bsd_decoder.c:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L71) · [h264bsd_decoder.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e999410b22010c2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInit](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L64)

- [`video\h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1805)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_TRUE конец изображения HANTRO_FALSE нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIsEndOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1805):**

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

  Источник: [h264bsd_storage.c:501](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L501) · [h264bsd_storage.h:161](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_244dbf9ddb9f073f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1813)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_TRUE новое изображение запускается HANTRO_FALSE не запускается

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIsStartOfPicture`](../../docs/core_catalog/bindings/video.lm2#L1813):**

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

  Источник: [h264bsd_storage.c:463](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L463) · [h264bsd_storage.h:160](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4f267c23a1fa8cd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L1819)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdMatrixCoefficients`](../../docs/core_catalog/bindings/video.lm2#L1819):**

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

  Источник: [h264bsd_decoder.c:912](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L912) · [h264bsd_decoder.h:77](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_18db15f107ca08ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdMatrixCoefficients](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L77)

- [`video\h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L738)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNextOutputPicture`](../../docs/core_catalog/bindings/video.lm2#L738):**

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

  Источник: [h264bsd_decoder.c:577](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L577) · [h264bsd_decoder.h:69](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c063a63c80af8cae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdNextOutputPicture](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L69)

- [`video\h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L698)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNextOutputPictureBGRA`](../../docs/core_catalog/bindings/video.lm2#L698):**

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

  Источник: [h264bsd_decoder.c:668](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L668) · [h264bsd_decoder.h:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_bf0a65bd2bc1c67e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdNextOutputPictureBGRA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L71)

- [`video\h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L709)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNextOutputPictureRGBA`](../../docs/core_catalog/bindings/video.lm2#L709):**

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

  Источник: [h264bsd_decoder.c:626](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L626) · [h264bsd_decoder.h:70](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f7978bacba2f298c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdNextOutputPictureRGBA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L70)

- [`video\h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L720)

  ------------------------------------------------------------------------------

  **Результат:** pointer на данные изображения NULL, если нет доступных изображений для отображения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNextOutputPictureYCbCrA`](../../docs/core_catalog/bindings/video.lm2#L720):**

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

  Источник: [h264bsd_decoder.c:710](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L710) · [h264bsd_decoder.h:72](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_15de9c4d105ffd52).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdNextOutputPictureYCbCrA](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L72)

- [`video\h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L1827)

  ------------------------------------------------------------------------------

  **Результат:** ширина изображения 0, если наборы parameter еще не активированы

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdPicHeight`](../../docs/core_catalog/bindings/video.lm2#L1827):**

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

  Источник: [h264bsd_decoder.c:787](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L787) · [h264bsd_decoder.h:75](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_286216f5492e4d39).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdPicHeight](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L75)

- [`video\h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L1835)

  ------------------------------------------------------------------------------

  **Результат:** ширина изображения 0, если наборы parameter еще не активированы

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdPicWidth`](../../docs/core_catalog/bindings/video.lm2#L1835):**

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

  Источник: [h264bsd_decoder.c:752](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L752) · [h264bsd_decoder.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6d5be7998ad2af01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdPicWidth](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L74)

- [`video\h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L1841)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdProfile`](../../docs/core_catalog/bindings/video.lm2#L1841):**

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

  Источник: [h264bsd_decoder.c:1070](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1070) · [h264bsd_decoder.h:86](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_615725e872c3fa2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdProfile](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L86)

- [`video\h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L679)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdSampleAspectRatio`](../../docs/core_catalog/bindings/video.lm2#L679):**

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

  Источник: [h264bsd_decoder.c:1003](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L1003) · [h264bsd_decoder.h:80](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_183b82f896aae20d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdSampleAspectRatio](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L80)

- [`video\h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L404)

  ------------------------------------------------------------------------------

  **Результат:** нет
  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdSetCurrImageMbPointers`](../../docs/core_catalog/bindings/video.lm2#L404):**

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

  Источник: [h264bsd_util.c:248](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L248) · [h264bsd_util.h:176](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L176)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_01bb584f85f220df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L1892)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdShutdown`](../../docs/core_catalog/bindings/video.lm2#L1892):**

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

  Источник: [h264bsd_decoder.c:517](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L517) · [h264bsd_decoder.h:67](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_f9ff8ff378b7025d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdShutdown](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L67)

- [`video\h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L1855)

  ------------------------------------------------------------------------------

  **Результат:** 1   video_full_range_flag получен и значение 1
  0   в противном случае

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdVideoRange`](../../docs/core_catalog/bindings/video.lm2#L1855):**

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

  Источник: [h264bsd_decoder.c:877](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.c#L877) · [h264bsd_decoder.h:76](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_2dfffe7cd461e528).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdVideoRange](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_decoder.h#L76)

- [`video\h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L375)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdWriteMacroblock`](../../docs/core_catalog/bindings/video.lm2#L375):**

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

  Источник: [h264bsd_image.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.c#L61) · [h264bsd_image.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d31a2e527fceba26).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L421)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdWriteOutputBlocks`](../../docs/core_catalog/bindings/video.lm2#L421):**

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

  Источник: [h264bsd_image.c:147](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.c#L147) · [h264bsd_image.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_image.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_15865c2a605ca3ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L2780)

  Seek to `offset.` Stream будет искать прямое offset. Должен использоваться для поиска начала кластера; синтаксический анализатор не сможет понять другие offset.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_offset_seek`](../../docs/core_catalog/bindings/video.lm2#L2780):**

  ```lm2
  video\nestegg\nestegg_offset_seek(input_context input_offset)
  ```

  **Реализация C:** [nestegg.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2869)

  Источник: [nestegg.h:272](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L272) · [nestegg.h:279](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_b8c46b23489e6e1d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_offset_seek](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L279)

- [`video\nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L3071)

  Запросить статус ключевого кадра для данного packet.

  **Результат:** #NESTEGG_PACKET_HAS_KEYFRAME_FALSE packet не содержит ключевых кадров.
  #NESTEGG_PACKET_HAS_KEYFRAME_TRUE packet содержит ключевые кадры.
  #NESTEGG_PACKET_HAS_KEYFRAME_UNKNOWN Неизвестное содержимое ключевого кадра packet.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_has_keyframe`](../../docs/core_catalog/bindings/video.lm2#L3071):**

  ```lm2
  video\nestegg\nestegg_packet_has_keyframe(input_packet)
  ```

  **Реализация C:** [nestegg.c:3775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3775)

  Источник: [nestegg.h:425](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L425) · [nestegg.h:431](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_f1fc0486dabc6791).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_has_keyframe](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L431)

- [`video\nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2718)

  Считайте общее количество frame для дорожки, не затрагивая текущее состояние анализатора.\ Это необходимо вызывать перед любым вызовом nestegg_read_packet!

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_read_total_frames_count`](../../docs/core_catalog/bindings/video.lm2#L2718):**

  ```lm2
  video\nestegg\nestegg_read_total_frames_count(input_context input_frames_out)
  ```

  **Реализация C:** [nestegg.c:4235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-4235)

  Источник: [nestegg.h:413](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L413) · [nestegg.h:419](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L419)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_2aefd2c70e0dc63b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_read_total_frames_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L419)

- [`video\nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2920)

  Поиск от `track` до `tstamp.` Поиск в stream завершится в самой ранней ключевой точке stream, в момент `tstamp.` или раньше. Другие дорожки в stream будут выводить packet с неуказанными, но близкими timestamp.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_seek`](../../docs/core_catalog/bindings/video.lm2#L2920):**

  ```lm2
  video\nestegg\nestegg_track_seek(input_context input_track input_tstamp)
  ```

  **Реализация C:** [nestegg.c:2888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2888)

  Источник: [nestegg.h:281](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L281) · [nestegg.h:289](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_3e7869317e00aff3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_seek](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L289)

- [`video\plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L3793)

  Декодируйте и верните один "frame" аудио и увеличьте внутреннее время на (PLM_AUDIO_SAMPLES_PER_FRAME/частота выборки) секунд. Возвращенный samples_t действителен до следующего вызова plm_audio_decode() или до уничтожения аудиодекодера.

  **Форма вызова [`plm_audio_decode`](../../docs/core_catalog/bindings/video.lm2#L3793):**

  ```lm2
  video\pl_mpeg\plm_audio_decode(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3954)

  Источник: [pl_mpeg.h:803](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L803) · [pl_mpeg.h:808](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_95a5e52f740a3bf3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L808)

- [`video\plm_decode`](../../docs/core_catalog/bindings/video.lm2#L3446)

  Переведите внутренний таймер на несколько секунд и декодируйте видео/аудио до этого времени. Это вызовет video_decode_callback и audio_decode_callback любое количество раз. Пропуск frame не реализован, т.е. будет декодировано все до текущего момента.

  **Форма вызова [`plm_decode`](../../docs/core_catalog/bindings/video.lm2#L3446):**

  ```lm2
  video\pl_mpeg\plm_decode(input_self input_seconds)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1132)

  Источник: [pl_mpeg.h:417](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L417) · [pl_mpeg.h:422](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_aa7d79717a64849e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L422)

- [`video\plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L4043)

  Декодируйте и возвращайте один аудиокадр. Возвращает NULL, если ни один frame не может быть декодирован (либо из-за того, что источник закончился, либо из-за повреждения данных). Если вы хотите декодировать только аудио, вам следует отключить видео с помощью plm_set_video_enabled(). Возвращенный plm_samples_t действителен до следующего вызова plm_decode_audio() или до вызова plm_destroy().

  **Форма вызова [`plm_decode_audio`](../../docs/core_catalog/bindings/video.lm2#L4043):**

  ```lm2
  video\pl_mpeg\plm_decode_audio(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1210)

  Источник: [pl_mpeg.h:434](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L434) · [pl_mpeg.h:440](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L440)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1c6c3518f9407bc7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_decode_audio](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L440)

- [`video\plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L4031)

  Декодируйте и возвращайте один видеокадр. Возвращает NULL, если ни один frame не может быть декодирован (либо из-за того, что источник закончился, либо из-за повреждения данных). Если вы хотите декодировать только видео, вам следует отключить звук с помощью plm_set_audio_enabled(). Возвращенный plm_frame_t действителен до следующего вызова plm_decode_video() или до вызова plm_destroy().

  **Форма вызова [`plm_decode_video`](../../docs/core_catalog/bindings/video.lm2#L4031):**

  ```lm2
  video\pl_mpeg\plm_decode_video(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1191)

  Источник: [pl_mpeg.h:425](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L425) · [pl_mpeg.h:431](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L431)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f4c6954f369e424b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_decode_video](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L431)

- [`video\plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L3903)

  Декодируйте и верните следующий packet. Возвращенный packet_t действителен до следующего вызова plm_demux_decode() или до уничтожения демультиплексора.

  **Форма вызова [`plm_demux_decode`](../../docs/core_catalog/bindings/video.lm2#L3903):**

  ```lm2
  video\pl_mpeg\plm_demux_decode(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2175)

  Источник: [pl_mpeg.h:664](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L664) · [pl_mpeg.h:667](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L667)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_220995e7c0276685).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L667)

- [`video\plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L3335)

  Найдите packet указанного type с номером PTS незадолго до указанного времени. Если force_intra — это TRUE, будут учитываться только packet, содержащие внутренний frame — это имеет смысл только в том случае, если type PLM_DEMUX_PACKET_VIDEO_1. Обратите внимание, что указанное время считается основанным на 0, независимо от первого PTS в источнике данных.

  **Форма вызова [`plm_demux_seek`](../../docs/core_catalog/bindings/video.lm2#L3335):**

  ```lm2
  video\pl_mpeg\plm_demux_seek(input_self input_time input_type input_force_intra)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2032)

  Источник: [pl_mpeg.h:642](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L642) · [pl_mpeg.h:648](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L648)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_90e1f437cf511582).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_seek](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L648)

- [`video\plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L3383)

  **Форма вызова [`plm_frame_to_abgr`](../../docs/core_catalog/bindings/video.lm2#L3383):**

  ```lm2
  video\pl_mpeg\plm_frame_to_abgr(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3646 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3646) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

  Источник: [pl_mpeg.h:752](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L752)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_b1002f651a6d421f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_abgr](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L752)

- [`video\plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L3390)

  **Форма вызова [`plm_frame_to_argb`](../../docs/core_catalog/bindings/video.lm2#L3390):**

  ```lm2
  video\pl_mpeg\plm_frame_to_argb(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3645 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3645) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

  Источник: [pl_mpeg.h:751](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L751)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2855ef61a6a164ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_argb](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L751)

- [`video\plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L3397)

  **Форма вызова [`plm_frame_to_bgr`](../../docs/core_catalog/bindings/video.lm2#L3397):**

  ```lm2
  video\pl_mpeg\plm_frame_to_bgr(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3642 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3642) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

  Источник: [pl_mpeg.h:748](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_69a55a427504b5d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_bgr](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L748)

- [`video\plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L3404)

  **Форма вызова [`plm_frame_to_bgra`](../../docs/core_catalog/bindings/video.lm2#L3404):**

  ```lm2
  video\pl_mpeg\plm_frame_to_bgra(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3644 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3644) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

  Источник: [pl_mpeg.h:750](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L750)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_5008a17da6722f8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_bgra](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L750)

- [`video\plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L3415)

  Преобразуйте данные YCrCb frame в чередующиеся данные RGB. stride определяет ширину buffer назначения в byte. Т.е. количество byte от одной строки к другой. stride должен быть не менее (frame->width * bytes_per_pixel). buffer, на который указывает *dest, должен иметь размер не менее (stride * frame->высота). Обратите внимание, что альфа-компонент buffer назначения всегда остается нетронутым.

  **Форма вызова [`plm_frame_to_rgb`](../../docs/core_catalog/bindings/video.lm2#L3415):**

  ```lm2
  video\pl_mpeg\plm_frame_to_rgb(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3641 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3641) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

  Источник: [pl_mpeg.h:740](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L740) · [pl_mpeg.h:747](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L747)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_28c98a79871b5fe4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_rgb](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L747)

  <a id="scenario-more_systems_plmpeg_yuv_rgb"></a>
  **Преобразовать плоскости яркости и цвета в RGB**

  Кадр YCbCr хранит яркость отдельно от цветовых разностей. Создадим четыре серых пикселя: две крайние яркости 16 и 235, цветовые компоненты по 128.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsPlmpegYuvRgb:
      return: int
      run:
          []uchar: luma [16 235 16 235]
          []uchar: cb [128]
          []uchar: cr [128]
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
          int: i 0
          while: i < 4
              int: expected 0
              if: i % 2 != 0
                  expected := 254
              int: channel 0
              while: channel < 3
                  Standard\assert(rgb[3 * i + channel] = expected)
                  channel += 1
              i += 1
          Standard\puts("YCbCr -> RGB: black 0, white 254")
          return: 0
  ```

  Преобразование даёт чёрные пиксели (0, 0, 0) и белые (254, 254, 254). Значение 254 возникает при целочисленном округлении преобразования.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_plmpeg_yuv_rgb.lm3&lang=ru&ref=main#line-1)

- [`video\plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L3422)

  **Форма вызова [`plm_frame_to_rgba`](../../docs/core_catalog/bindings/video.lm2#L3422):**

  ```lm2
  video\pl_mpeg\plm_frame_to_rgba(input_frame input_dest input_stride)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3643 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3643) · [тело макроса: pl_mpeg.h:3613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3613)

  Источник: [pl_mpeg.h:749](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L749)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1da46370362eaf4c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_frame_to_rgba](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L749)

- [`video\plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3943)

  Получите частоту frame видеопотока в frame в секунду.

  **Форма вызова [`plm_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L3943):**

  ```lm2
  video\pl_mpeg\plm_get_framerate(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1058)

  Источник: [pl_mpeg.h:341](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L341) · [pl_mpeg.h:343](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_e102b3d5fc5245b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_framerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L343)

- [`video\plm_seek`](../../docs/core_catalog/bindings/video.lm2#L3464)

  Ищите указанное время, зажатое между 0 -- длительность. Это можно использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending. Если seek_exact равен TRUE, будет выполнен поиск точного времени, в противном случае будет выполнен поиск последнего внутреннего frame непосредственно перед желаемым временем.

  **Форма вызова [`plm_seek`](../../docs/core_catalog/bindings/video.lm2#L3464):**

  ```lm2
  video\pl_mpeg\plm_seek(input_self input_time input_seek_exact)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ищите указанное время, зажатое между 0 -- длительность. Это можно использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending. Если seek_exact равен TRUE, будет выполнен поиск точного времени, в противном случае будет выполнен поиск последнего внутреннего frame непосредственно перед желаемым временем.

  Точный поиск может быть медленным, поскольку все frame до искомого должны быть декодированы поверх предыдущего внутреннего frame. Если поиск увенчается успехом, эта function вызовет video_decode_callback ровно один раз с целевым frame. Если звук включен, он также будет вызывать audio_decode_callback любое количество раз, пока audio_lead_time не будет удовлетворен.

  Возвращает TRUE, если поиск удался, или FALSE, если frame не найден.

  </details>

  **Реализация в заголовке:** [pl_mpeg.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1330)

  Источник: [pl_mpeg.h:443](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L443) · [pl_mpeg.h:456](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L456)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f2ba0036b618aae1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_seek](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L456)

- [`video\plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L3479)

  Аналогично plm_seek(), но не вызывает video_decode_callback, audio_decode_callback  и не предпринимает никаких попыток синхронизации звука. Возвращает найденный frame или NULL, если frame не найден.

  **Форма вызова [`plm_seek_frame`](../../docs/core_catalog/bindings/video.lm2#L3479):**

  ```lm2
  video\pl_mpeg\plm_seek_frame(input_self input_time input_seek_exact)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1275)

  Источник: [pl_mpeg.h:459](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L459) · [pl_mpeg.h:463](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_14d9f1531c40c96c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_seek_frame](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L463)

- [`video\plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3532)

  Установите callback для декодированных аудиосэмплов, используемых с plm_decode(). Если callback не установлен, аудиоданные будут игнорироваться и не декодироваться. parameter *user будет передан в ваш callback.

  **Форма вызова [`plm_set_audio_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3532):**

  ```lm2
  video\pl_mpeg\plm_set_audio_decode_callback(input_self input_fp input_user)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1127)

  Источник: [pl_mpeg.h:410](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L410) · [pl_mpeg.h:414](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L414)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_977bdad319c83b6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_audio_decode_callback](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L414)

- [`video\plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3547)

  Установите callback для декодированных видеокадров, используемых с помощью plm_decode(). Если callback не установлен, видеоданные будут игнорироваться и не декодироваться. parameter *user будет передан в ваш callback.

  **Форма вызова [`plm_set_video_decode_callback`](../../docs/core_catalog/bindings/video.lm2#L3547):**

  ```lm2
  video\pl_mpeg\plm_set_video_decode_callback(input_self input_fp input_user)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1122)

  Источник: [pl_mpeg.h:403](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L403) · [pl_mpeg.h:407](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f3f3fd7d4a3f17e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_video_decode_callback](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L407)

- [`video\plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L4118)

  Декодируйте и верните один frame видео и увеличьте внутреннее время на 1/частоту frame в секундах. Возвращенный frame_t действителен до следующего вызова plm_video_decode() или до уничтожения видеодекодера.

  **Форма вызова [`plm_video_decode`](../../docs/core_catalog/bindings/video.lm2#L4118):**

  ```lm2
  video\pl_mpeg\plm_video_decode(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2855)

  Источник: [pl_mpeg.h:733](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L733) · [pl_mpeg.h:737](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L737)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_290974573333634c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_decode](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L737)

- [`video\plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L4069)

  Получите частоту frame в frame в секунду.

  **Форма вызова [`plm_video_get_framerate`](../../docs/core_catalog/bindings/video.lm2#L4069):**

  ```lm2
  video\pl_mpeg\plm_video_get_framerate(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2806)

  Источник: [pl_mpeg.h:692](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L692) · [pl_mpeg.h:694](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L694)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_750e93cb9e6d0a73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_get_framerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L694)

<a id="purpose-encoding"></a>
## Кодирование

До кодирования задайте размеры и формат кадра и подготовьте память кодировщика. Для minih264 отдельно вычисляются размеры постоянного состояния и временной рабочей памяти.

| Аргументы | Назначение и использование |
| --- | --- |
| `enc`, `scratch`, `run_param` | Состояние H.264 encoder, его рабочая память и параметры кодирования текущего кадра. |
| `frame` | Входной кадр с указателями на YUV-плоскости и их шагами строк. |
| `coded_data`, `sizeof_coded_data` | Место для адреса закодированных данных и их размера в байтах. |

- [`video\H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2427)

  Кодирование одного видеокадра

  **Результат:** -ноль в случае успеха
  -error code (H264E_STATUS_*), в случае неудачи

  **Форма вызова [`H264E_encode`](../../docs/core_catalog/bindings/video.lm2#L2427):**

  ```lm2
  video\minih264\H264E_encode(input_enc input_scratch input_run_param input_frame input_coded_data input_sizeof_coded_data)
  ```

  <a id="worked-capi_dc0749b163baf200"></a>
  **Пример на LMX · `H264E_encode`**

  Сверим ответ `H264E_encode` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed video\minih264\H264E_encode(enc scratch run_param frame coded_data sizeof_coded_data)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  output buffer находится в рабочей области RAM.

  </details>

  **Реализация в заголовке:** [minih264e.h:11464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11464)

  Источник: [minih264e.h:282](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L282) · [minih264e.h:291](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_dc0749b163baf200).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: minih264: H264E_encode](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L291)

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

- [`video\h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L1602)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка в stream byte

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdExtractNalUnit`](../../docs/core_catalog/bindings/video.lm2#L1602):**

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

  Источник: [h264bsd_byte_stream.c:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_byte_stream.c#L52) · [h264bsd_byte_stream.h:51](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_byte_stream.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_425f413b59555bf9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L1187)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех END_OF_STREAM осталось недостаточно bit

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFlushBits`](../../docs/core_catalog/bindings/video.lm2#L1187):**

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

  Источник: [h264bsd_stream.c:169](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L169) · [h264bsd_stream.h:63](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8868a3288054e45a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L1196)

  ------------------------------------------------------------------------------

  **Результат:** bit читаются из stream END_OF_STREAM, если осталось недостаточно bit

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdGetBits`](../../docs/core_catalog/bindings/video.lm2#L1196):**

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

  Источник: [h264bsd_stream.c:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L53) · [h264bsd_stream.h:59](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d9def4e63af4b46b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L1905)

  ------------------------------------------------------------------------------

  **Результат:** stream TRUE выровнен по byte. stream FALSE не выровнен по byte.

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIsByteAligned`](../../docs/core_catalog/bindings/video.lm2#L1905):**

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

  Источник: [h264bsd_stream.c:211](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L211) · [h264bsd_stream.h:65](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_9d64f73680fc2cfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L1313)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdPredictSamples`](../../docs/core_catalog/bindings/video.lm2#L1313):**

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

  Источник: [h264bsd_reconstruct.c:1793](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L1793) · [h264bsd_reconstruct.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e25035e4e205a74f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdPredictSamples](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L52)

- [`video\h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1916)

  ------------------------------------------------------------------------------

  **Результат:** bit, считанные из stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdShowBits32`](../../docs/core_catalog/bindings/video.lm2#L1916):**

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

  Источник: [h264bsd_stream.c:94](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.c#L94) · [h264bsd_stream.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_stream.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8e743eec98933d86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2336)

  Чтобы получить для этого файл заголовка, либо вырежьте и вставьте заголовок, либо создайте jo_mpeg.h, #define JO_MPEG_HEADER_FILE_ONLY, а затем включите в него jo_mpeg.c.

  **Форма вызова [`jo_write_mpeg`](../../docs/core_catalog/bindings/video.lm2#L2336):**

  ```lm2
  video\jo_mpeg\jo_write_mpeg(input_fp input_rgbx input_width input_height input_fps)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает false в случае неудачи

  </details>

  Источник: [jo_mpeg.cpp:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L39) · [jo_mpeg.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L44)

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
          int: i 0
          while: i < 256
              pixels[4 * i] := 128
              pixels[4 * i + 1] := 128
              pixels[4 * i + 2] := 128
              pixels[4 * i + 3] := 255
              i += 1
          @Standard\File: file Standard\tmpfile()
          Standard\assert(file != 0)
          int: n 0
          while: n < 4
              video\jo_mpeg\jo_write_mpeg(file @pixels[0] 16 16 25)
              n += 1
          Standard\assert(Standard\fflush(file) = 0)
          Standard\rewind(file)
          @video\pl_mpeg\plm_buffer_t: buffer video\pl_mpeg\plm_buffer_create_with_file(file 0)
          Standard\assert(buffer != 0)
          @video\pl_mpeg\plm_video_t: decoder video\pl_mpeg\plm_video_create_with_buffer(buffer 1)
          Standard\assert(decoder != 0)
          video\pl_mpeg\plm_video_set_no_delay(decoder 1)
          n := 0
          while: n < 4
              @video\pl_mpeg\plm_frame_t: frame video\pl_mpeg\plm_video_decode(decoder)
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

- [`video\nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L3080)

  Уничтожьте nestegg_packet и освободите связанную memory.

  **Форма вызова [`nestegg_free_packet`](../../docs/core_catalog/bindings/video.lm2#L3080):**

  ```lm2
  video\nestegg\nestegg_free_packet(input_packet)
  ```

  **Реализация C:** [nestegg.c:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3761)

  Источник: [nestegg.h:421](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L421) · [nestegg.h:423](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_143237ad0fb250a4).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_free_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L423)

- [`video\nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2642)

  Получите pointer на дополнительные данные с идентификатором `id` дополнительных пакетных данных. Если `id` отсутствует в packet, возвращается -1.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_additional_data`](../../docs/core_catalog/bindings/video.lm2#L2642):**

  ```lm2
  video\nestegg\nestegg_packet_additional_data(input_packet input_id input_data input_length)
  ```

  **Реализация C:** [nestegg.c:3854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3854)

  Источник: [nestegg.h:472](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L472) · [nestegg.h:482](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L482)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_9def6d9d2205e8dc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_additional_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L482)

- [`video\nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2581)

  Запрос количества фрагментов данных, содержащихся в `packet.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_count`](../../docs/core_catalog/bindings/video.lm2#L2581):**

  ```lm2
  video\nestegg\nestegg_packet_count(input_packet input_count)
  ```

  **Реализация C:** [nestegg.c:3829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3829)

  Источник: [nestegg.h:454](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L454) · [nestegg.h:459](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_4c74fcf8cb812ce7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L459)

- [`video\nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2660)

  Получите pointer на номер фрагмента `item` пакетных данных.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_data`](../../docs/core_catalog/bindings/video.lm2#L2660):**

  ```lm2
  video\nestegg\nestegg_packet_data(input_packet input_item input_data input_length)
  ```

  **Реализация C:** [nestegg.c:3836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3836)

  Источник: [nestegg.h:461](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L461) · [nestegg.h:469](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_737b85f7fb38af76).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L469)

- [`video\nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2539)

  Возвращает discard_padding для данного packet.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_discard_padding`](../../docs/core_catalog/bindings/video.lm2#L2539):**

  ```lm2
  video\nestegg\nestegg_packet_discard_padding(input_packet input_discard_padding)
  ```

  **Реализация C:** [nestegg.c:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3804)

  Источник: [nestegg.h:485](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L485) · [nestegg.h:490](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_d49d119ea0ff5c8e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_discard_padding](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L490)

- [`video\nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2608)

  Запрос продолжительности в наносекундах `packet.`

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_duration`](../../docs/core_catalog/bindings/video.lm2#L2608):**

  ```lm2
  video\nestegg\nestegg_packet_duration(input_packet input_duration)
  ```

  **Реализация C:** [nestegg.c:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3795)

  Источник: [nestegg.h:447](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L447) · [nestegg.h:452](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_78230c810cfe533b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L452)

- [`video\nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L3063)

  Запрос, зашифрован ли packet.

  **Результат:** #NESTEGG_PACKET_HAS_SIGNAL_BYTE_FALSE Нет byte сигнала, информация о шифровании не считывается из packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_UNENCRYPTED bit шифрования не установлен, информация о шифровании не считывается из packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_ENCRYPTED bitset шифрования, информация о шифровании считывается из packet.
  #NESTEGG_PACKET_HAS_SIGNAL_BYTE_PARTITIONED Набор разбитых bit, информация о шифровании и разделении считывается из packet.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_encryption`](../../docs/core_catalog/bindings/video.lm2#L3063):**

  ```lm2
  video\nestegg\nestegg_packet_encryption(input_packet)
  ```

  **Реализация C:** [nestegg.c:3875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3875)

  Источник: [nestegg.h:493](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L493) · [nestegg.h:504](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L504)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_fb7e74564808676f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_encryption](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L504)

- [`video\nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2554)

  Запросите позицию логического stream после того, как packet будет полностью прочитан. Для packet SimpleBlock это конец блока; для packet BlockGroup это конец всей группы, включая любые элементы BlockDuration, ReferenceBlock и BlockAdditions.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_end_offset`](../../docs/core_catalog/bindings/video.lm2#L2554):**

  ```lm2
  video\nestegg\nestegg_packet_end_offset(input_packet input_end_offset)
  ```

  **Реализация C:** [nestegg.c:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3822)

  Источник: [nestegg.h:538](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L538) · [nestegg.h:546](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_2a6d5f4302b3a832).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_end_offset](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L546)

- [`video\nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2508)

  Запросите IV для получения зашифрованного packet. Ожидает packet от зашифрованной дорожки и возвращает ошибку, если получен packet, не имеющий сигнала.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_iv`](../../docs/core_catalog/bindings/video.lm2#L2508):**

  ```lm2
  video\nestegg\nestegg_packet_iv(input_packet input_iv input_length)
  ```

  **Реализация C:** [nestegg.c:3900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3900)

  Источник: [nestegg.h:506](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L506) · [nestegg.h:515](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_c4695af0858ffc8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_iv](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L515)

- [`video\nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2525)

  Запросите packet на наличие offset.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_offsets`](../../docs/core_catalog/bindings/video.lm2#L2525):**

  ```lm2
  video\nestegg\nestegg_packet_offsets(input_packet input_partition_offsets input_num_offsets)
  ```

  **Реализация C:** [nestegg.c:3924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3924)

  Источник: [nestegg.h:518](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L518) · [nestegg.h:526](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_8d69ba33acb9ce16).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_offsets](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L526)

- [`video\nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2567)

  Возвращает reference_block заданный packet.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_reference_block`](../../docs/core_catalog/bindings/video.lm2#L2567):**

  ```lm2
  video\nestegg\nestegg_packet_reference_block(input_packet input_reference_block)
  ```

  **Реализация C:** [nestegg.c:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3813)

  Источник: [nestegg.h:530](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L530) · [nestegg.h:535](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_423ff4390deb92b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_reference_block](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L535)

- [`video\nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2594)

  Запросить трек-номер `packet.`

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_track`](../../docs/core_catalog/bindings/video.lm2#L2594):**

  ```lm2
  video\nestegg\nestegg_packet_track(input_packet input_track)
  ```

  **Реализация C:** [nestegg.c:3781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3781)

  Источник: [nestegg.h:433](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L433) · [nestegg.h:438](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e53b4d7e411647eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_track](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L438)

- [`video\nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2621)

  Запросите метку времени в наносекундах для `packet.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_packet_tstamp`](../../docs/core_catalog/bindings/video.lm2#L2621):**

  ```lm2
  video\nestegg\nestegg_packet_tstamp(input_packet input_tstamp)
  ```

  **Реализация C:** [nestegg.c:3788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3788)

  Источник: [nestegg.h:440](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L440) · [nestegg.h:445](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_7340c45ae49c9152).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_packet_tstamp](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L445)

- [`video\nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2869)

  Прочитайте последний packet трека, не затрагивая текущее состояние parser.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_read_last_packet`](../../docs/core_catalog/bindings/video.lm2#L2869):**

  ```lm2
  video\nestegg\nestegg_read_last_packet(input_context input_track input_packet)
  ```

  **Реализация C:** [nestegg.c:3684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3684)

  Источник: [nestegg.h:403](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L403) · [nestegg.h:409](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L409)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_84009f994768b882).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_read_last_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L409)

- [`video\nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2676)

  Прочитайте packet медиаданных. packet состоит из одного или нескольких фрагментов данных, связанных с одной дорожкой. nestegg_read_packet следует вызывать в цикле, пока return value — 1, чтобы запустить анализатор stream вперед. @см. nestegg_free_packet

  **Результат:** 1 Дополнительные packet могут быть прочитаны при последующих вызовах.
  0 Конец stream.
  Ошибка -1.

  **Форма вызова [`nestegg_read_packet`](../../docs/core_catalog/bindings/video.lm2#L2676):**

  ```lm2
  video\nestegg\nestegg_read_packet(input_context input_packet)
  ```

  **Реализация C:** [nestegg.c:3444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3444)

  Источник: [nestegg.h:392](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L392) · [nestegg.h:401](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L401)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_18b563ab2e1eae7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_read_packet](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L401)

- [`video\nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2837)

  Запросите parameter звука, указанные в `track.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_audio_params`](../../docs/core_catalog/bindings/video.lm2#L2837):**

  ```lm2
  video\nestegg\nestegg_track_audio_params(input_context input_track input_params)
  ```

  **Реализация C:** [nestegg.c:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3280)

  Источник: [nestegg.h:345](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L345) · [nestegg.h:351](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_0d9c77ab854a72e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_audio_params](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L351)

- [`video\nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2940)

  Получите pointer на номер фрагмента `item` данных инициализации кодека для дорожки.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_codec_data`](../../docs/core_catalog/bindings/video.lm2#L2940):**

  ```lm2
  video\nestegg\nestegg_track_codec_data(input_context input_track input_item input_data input_length)
  ```

  **Реализация C:** [nestegg.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3065)

  Источник: [nestegg.h:323](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L323) · [nestegg.h:333](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L333)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_0026c79e2638eb9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_codec_data](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L333)

- [`video\nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2886)

  Запросите количество фрагментов инициализации кодека для `track.`. Каждый фрагмент данных должен быть передан function инициализации кодека в возвращенном порядке.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_codec_data_count`](../../docs/core_catalog/bindings/video.lm2#L2886):**

  ```lm2
  video\nestegg\nestegg_track_codec_data_count(input_context input_track input_count)
  ```

  **Реализация C:** [nestegg.c:3013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3013)

  Источник: [nestegg.h:312](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L312) · [nestegg.h:320](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_671b2b4e6b37e393).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_codec_data_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L320)

- [`video\nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2747)

  Запросите кодек ID, указанный в `track.`.

  **Результат:** #NESTEGG_CODEC_VP8 Кодек трека: VP8.
  #NESTEGG_CODEC_VP9 Кодек трека: VP9.
  #NESTEGG_CODEC_AV1 Кодек трека: AV1.
  #NESTEGG_CODEC_VORBIS Кодек трека — Vorbis.
  #NESTEGG_CODEC_OPUS Кодек трека — Opus.
  #NESTEGG_CODEC_UNKNOWN Кодек дорожки неизвестен.
  Ошибка -1.

  **Форма вызова [`nestegg_track_codec_id`](../../docs/core_catalog/bindings/video.lm2#L2747):**

  ```lm2
  video\nestegg\nestegg_track_codec_id(input_context input_track)
  ```

  **Реализация C:** [nestegg.c:2956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2956)

  Источник: [nestegg.h:300](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L300) · [nestegg.h:310](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L310)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_78dc994acee1cd41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_codec_id](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L310)

- [`video\nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2799)

  Запрос ContentEncKeyId для `track.`. Возвращает ошибку, если трек не зашифрован или не распознан.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_content_enc_key_id`](../../docs/core_catalog/bindings/video.lm2#L2799):**

  ```lm2
  video\nestegg\nestegg_track_content_enc_key_id(input_context input_track input_content_enc_key_id input_content_enc_key_id_length)
  ```

  **Реализация C:** [nestegg.c:3347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3347)

  Источник: [nestegg.h:363](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L363) · [nestegg.h:372](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_539a23147bacaa97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_content_enc_key_id](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L372)

- [`video\nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2690)

  Запросите количество дорожек в медиапотоке.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_count`](../../docs/core_catalog/bindings/video.lm2#L2690):**

  ```lm2
  video\nestegg\nestegg_track_count(input_context input_tracks)
  ```

  **Реализация C:** [nestegg.c:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2796)

  Источник: [nestegg.h:251](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L251) · [nestegg.h:256](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_733291c55bf38748).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_count](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L256)

- [`video\nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2903)

  Запросите длительность frame по умолчанию для `track.`. Для видеодорожки это обычно обратная частота frame видео.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_default_duration`](../../docs/core_catalog/bindings/video.lm2#L2903):**

  ```lm2
  video\nestegg\nestegg_track_default_duration(input_context input_track input_duration)
  ```

  **Реализация C:** [nestegg.c:3419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3419)

  Источник: [nestegg.h:376](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L376) · [nestegg.h:383](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_7822adac378c2a23).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_default_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L383)

- [`video\nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2756)

  Запросить статус кодировки для `track.`. Если трек имеет несколько кодировок, будет возвращена первая.

  **Результат:** #NESTEGG_ENCODING_COMPRESSION Трек сжат, но не зашифрован.
  #NESTEGG_ENCODING_ENCRYPTION Трек зашифрован и сжат.
  Ошибка -1.

  **Форма вызова [`nestegg_track_encoding`](../../docs/core_catalog/bindings/video.lm2#L2756):**

  ```lm2
  video\nestegg\nestegg_track_encoding(input_context input_track)
  ```

  **Реализация C:** [nestegg.c:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3317)

  Источник: [nestegg.h:354](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L354) · [nestegg.h:361](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L361)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_2841089fd82ca616).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_encoding](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L361)

- [`video\nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2765)

  Запросите type, указанный в `track.`.

  **Результат:** #NESTEGG_TRACK_VIDEO type дорожки — видео.
  #NESTEGG_TRACK_AUDIO type дорожки — аудио.
  #NESTEGG_TRACK_UNKNOWN type трека неизвестен.
  Ошибка -1.

  **Форма вызова [`nestegg_track_type`](../../docs/core_catalog/bindings/video.lm2#L2765):**

  ```lm2
  video\nestegg\nestegg_track_type(input_context input_track)
  ```

  **Реализация C:** [nestegg.c:2934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2934)

  Источник: [nestegg.h:291](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L291) · [nestegg.h:298](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_8c60cd4a03dcbfe9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_type](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L298)

- [`video\nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2853)

  Запросите parameter видео, указанные `track.`.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_track_video_params`](../../docs/core_catalog/bindings/video.lm2#L2853):**

  ```lm2
  video\nestegg\nestegg_track_video_params(input_context input_track input_params)
  ```

  **Реализация C:** [nestegg.c:3146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3146)

  Источник: [nestegg.h:336](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L336) · [nestegg.h:342](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_086d87a73a2b1579).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_track_video_params](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L342)

- [`video\plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3245)

  ---------------------------------------------------------------------------- plm_audio public API Декодирование MPEG-1 Audio Layer II ("mp2") данных в необработанные образцы

  **Форма вызова [`plm_audio_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3245):**

  ```lm2
  video\pl_mpeg\plm_audio_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте аудиодекодер с plm_buffer в качестве источника.

  </details>

  **Реализация в заголовке:** [pl_mpeg.h:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3893)

  Источник: [pl_mpeg.h:755](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L755) · [pl_mpeg.h:762](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L762)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_069b75a031c88c74).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_create_with_buffer](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L762)

- [`video\plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L3802)

  Уничтожьте аудиодекодер и освободите все данные.

  **Форма вызова [`plm_audio_destroy`](../../docs/core_catalog/bindings/video.lm2#L3802):**

  ```lm2
  video\pl_mpeg\plm_audio_destroy(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3911)

  Источник: [pl_mpeg.h:765](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L765) · [pl_mpeg.h:767](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L767)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_053deaeba3faa106).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L767)

- [`video\plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3769)

  Получите частоту дискретизации в выборках в секунду.

  **Форма вызова [`plm_audio_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3769):**

  ```lm2
  video\pl_mpeg\plm_audio_get_samplerate(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3927)

  Источник: [pl_mpeg.h:776](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L776) · [pl_mpeg.h:778](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L778)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_11ef164780a01045).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_get_samplerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L778)

- [`video\plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L3759)

  Получите текущее внутреннее время в секундах.

  **Форма вызова [`plm_audio_get_time`](../../docs/core_catalog/bindings/video.lm2#L3759):**

  ```lm2
  video\pl_mpeg\plm_audio_get_time(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3933)

  Источник: [pl_mpeg.h:781](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L781) · [pl_mpeg.h:783](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L783)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_cb99f7a37620782f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_get_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L783)

- [`video\plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3775)

  Узнайте, закончился ли файл. Это будет очищено при перемотке назад.

  **Форма вызова [`plm_audio_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3775):**

  ```lm2
  video\pl_mpeg\plm_audio_has_ended(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3950)

  Источник: [pl_mpeg.h:798](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L798) · [pl_mpeg.h:800](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L800)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a3e0510b7b0e4cde).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L800)

- [`video\plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L3781)

  Узнайте, был ли найден заголовок frame, и мы сможем точно сообщить о частоте дискретизации.

  **Форма вызова [`plm_audio_has_header`](../../docs/core_catalog/bindings/video.lm2#L3781):**

  ```lm2
  video\pl_mpeg\plm_audio_has_header(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3918)

  Источник: [pl_mpeg.h:770](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L770) · [pl_mpeg.h:773](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L773)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a3277ed03bad6044).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_has_header](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L773)

- [`video\plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L3808)

  Перемотка внутреннего buffer. См. plm_buffer_rewind().

  **Форма вызова [`plm_audio_rewind`](../../docs/core_catalog/bindings/video.lm2#L3808):**

  ```lm2
  video\pl_mpeg\plm_audio_rewind(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3943)

  Источник: [pl_mpeg.h:793](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L793) · [pl_mpeg.h:795](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_10533d82417182c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L795)

- [`video\plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L3231)

  Установите текущее внутреннее время в секундах. Это полезно только в том случае, если вы манипулируете базовым видеобуфером и хотите установить правильные timestamp.

  **Форма вызова [`plm_audio_set_time`](../../docs/core_catalog/bindings/video.lm2#L3231):**

  ```lm2
  video\pl_mpeg\plm_audio_set_time(input_self input_time)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:3937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-3937)

  Источник: [pl_mpeg.h:786](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L786) · [pl_mpeg.h:790](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L790)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0fa71fd8d5709c4d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_audio_set_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L790)

- [`video\plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L4157)

  Создайте пустой buffer с начальной емкостью. buffer будет расти по мере необходимости. Декодированные данные *не* будут отброшены. Это можно использовать при загрузке файла по сети без необходимости регулирования загрузки. Это также позволяет осуществлять поиск по уже загруженным данным.

  **Форма вызова [`plm_buffer_create_for_appending`](../../docs/core_catalog/bindings/video.lm2#L4157):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_for_appending(input_initial_capacity)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1506)

  Источник: [pl_mpeg.h:522](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L522) · [pl_mpeg.h:527](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a447e25b0efec4e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_for_appending](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L527)

- [`video\plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L3191)

  **Форма вызова [`plm_buffer_create_with_callbacks`](../../docs/core_catalog/bindings/video.lm2#L3191):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_callbacks(input_load_callback input_seek_callback input_tell_callback input_length input_user)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1465)

  Источник: [pl_mpeg.h:499](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L499)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1976bae8d7aa807b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_with_callbacks](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L499)

- [`video\plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L4145)

  Создайте пустой buffer с начальной емкостью. buffer будет расти по мере необходимости. Данные, которые уже были прочитаны, будут удалены.

  **Форма вызова [`plm_buffer_create_with_capacity`](../../docs/core_catalog/bindings/video.lm2#L4145):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_capacity(input_capacity)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1495)

  Источник: [pl_mpeg.h:516](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L516) · [pl_mpeg.h:519](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_dd657ffc66c42088).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_with_capacity](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L519)

- [`video\plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3205)

  Создайте instance buffer с file handle. Передайте TRUE в close_when_done, чтобы позволить plmpeg вызывать fclose() для handle при вызове plm_destroy().

  **Форма вызова [`plm_buffer_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3205):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_file(input_fh input_close_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1446)

  Источник: [pl_mpeg.h:486](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L486) · [pl_mpeg.h:489](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_b246fecd1b92d4d0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_with_file](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L489)

- [`video\plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3163)

  Создайте instance buffer с именем файла. Возвращает NULL, если файл не удалось открыть.

  **Форма вызова [`plm_buffer_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3163):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_filename(input_filename)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1438)

  Источник: [pl_mpeg.h:480](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L480) · [pl_mpeg.h:483](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L483)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ad3db3ce5a92323d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_with_filename](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L483)

- [`video\plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3605)

  Создайте instance buffer с pointer на memory в качестве источника. Предполагается, что весь файл находится в memory. byte не копируются. Передайте 1 в free_when_done, чтобы позволить plmpeg вызывать free() по pointer при вызове plm_destroy().

  **Форма вызова [`plm_buffer_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3605):**

  ```lm2
  video\pl_mpeg\plm_buffer_create_with_memory(input_bytes input_length input_free_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1482)

  Источник: [pl_mpeg.h:508](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L508) · [pl_mpeg.h:513](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_d6c4353762a6f289).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_create_with_memory](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L513)

- [`video\plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L3845)

  Уничтожить instance buffer и освободить все данные

  **Форма вызова [`plm_buffer_destroy`](../../docs/core_catalog/bindings/video.lm2#L3845):**

  ```lm2
  video\pl_mpeg\plm_buffer_destroy(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1513)

  Источник: [pl_mpeg.h:530](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L530) · [pl_mpeg.h:532](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_50787de5dbd19a09).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L532)

- [`video\plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L3829)

  Получите количество оставшихся (пока непрочитанных) byte в buffer. Это может быть полезно для ограничения записи.

  **Форма вызова [`plm_buffer_get_remaining`](../../docs/core_catalog/bindings/video.lm2#L3829):**

  ```lm2
  video\pl_mpeg\plm_buffer_get_remaining(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1531)

  Источник: [pl_mpeg.h:569](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L569) · [pl_mpeg.h:572](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L572)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c159a44fbad96ea6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_get_remaining](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L572)

- [`video\plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L3836)

  Получите общий размер. Для файлов возвращается размер файла. Для всех остальных type он возвращает количество byte, находящихся в данный момент в buffer.

  **Форма вызова [`plm_buffer_get_size`](../../docs/core_catalog/bindings/video.lm2#L3836):**

  ```lm2
  video\pl_mpeg\plm_buffer_get_size(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1525)

  Источник: [pl_mpeg.h:563](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L563) · [pl_mpeg.h:566](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_01d9d42dce989a2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_get_size](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L566)

- [`video\plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3819)

  Узнайте, находится ли позиция чтения buffer в конце и больше не ожидается данных.

  **Форма вызова [`plm_buffer_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3819):**

  ```lm2
  video\pl_mpeg\plm_buffer_has_ended(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1652)

  Источник: [pl_mpeg.h:575](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L575) · [pl_mpeg.h:578](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_bdce68cb95f8b864).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L578)

- [`video\plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L3852)

  Перемотка buffer обратно в начало. При загрузке из file handle также осуществляется переход к началу файла.

  **Форма вызова [`plm_buffer_rewind`](../../docs/core_catalog/bindings/video.lm2#L3852):**

  ```lm2
  video\pl_mpeg\plm_buffer_rewind(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1577)

  Источник: [pl_mpeg.h:557](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L557) · [pl_mpeg.h:560](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_7979f7ce9b96548a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L560)

- [`video\plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L3298)

  Установите callback, который вызывается всякий раз, когда buffer требуется больше данных.

  **Форма вызова [`plm_buffer_set_load_callback`](../../docs/core_catalog/bindings/video.lm2#L3298):**

  ```lm2
  video\pl_mpeg\plm_buffer_set_load_callback(input_self input_fp input_user)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1572)

  Источник: [pl_mpeg.h:552](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L552) · [pl_mpeg.h:554](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f09a8dfede7ffa01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_set_load_callback](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L554)

- [`video\plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L3860)

  Отметьте текущую длину в byte как конец этого buffer и сообщите, что в него больше не будет записываться данных. Эту function следует вызывать сразу после последнего plm_buffer_write(). Для buffer _with_capacity это очищается с помощью plm_buffer_rewind().

  **Форма вызова [`plm_buffer_signal_end`](../../docs/core_catalog/bindings/video.lm2#L3860):**

  ```lm2
  video\pl_mpeg\plm_buffer_signal_end(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1568)

  Источник: [pl_mpeg.h:544](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L544) · [pl_mpeg.h:549](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2c9400114d09370b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_signal_end](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L549)

- [`video\plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L3315)

  Скопируйте данные в buffer. Если записываемые данные превышают доступное пространство, buffer будет realloc() с большей емкостью. Возвращает количество записанных byte. Длина всегда будет такой же, как переданная, за исключением случаев, когда был создан buffer _with_memory(), для которого _write() запрещен.

  **Форма вызова [`plm_buffer_write`](../../docs/core_catalog/bindings/video.lm2#L3315):**

  ```lm2
  video\pl_mpeg\plm_buffer_write(input_self input_bytes input_length)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1535)

  Источник: [pl_mpeg.h:535](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L535) · [pl_mpeg.h:541](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_a488ad56c0c1531f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_buffer_write](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L541)

- [`video\plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3271)

  Создайте instance plmpeg с plm_buffer в качестве источника. Передайте TRUE в destroy_when_done, чтобы позволить plmpeg вызывать plm_buffer_destroy() в buffer при вызове plm_destroy().

  **Форма вызова [`plm_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3271):**

  ```lm2
  video\pl_mpeg\plm_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-907)

  Источник: [pl_mpeg.h:287](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L287) · [pl_mpeg.h:291](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L291)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2c17d8d8fba73a68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_create_with_buffer](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L291)

- [`video\plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3218)

  Создайте instance plmpeg с file handle. Передайте TRUE в close_when_done, чтобы позволить plmpeg вызывать fclose() для handle при вызове plm_destroy().

  **Форма вызова [`plm_create_with_file`](../../docs/core_catalog/bindings/video.lm2#L3218):**

  ```lm2
  video\pl_mpeg\plm_create_with_file(input_fh input_close_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-895)

  Источник: [pl_mpeg.h:271](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L271) · [pl_mpeg.h:274](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L274)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_4040ce82df5de804).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_create_with_file](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L274)

- [`video\plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3173)

  Создайте instance plmpeg с именем файла. Возвращает NULL, если файл не удалось открыть.

  **Форма вызова [`plm_create_with_filename`](../../docs/core_catalog/bindings/video.lm2#L3173):**

  ```lm2
  video\pl_mpeg\plm_create_with_filename(input_filename)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-887)

  Источник: [pl_mpeg.h:265](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L265) · [pl_mpeg.h:268](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_182ac8f25fea5e32).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_create_with_filename](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L268)

- [`video\plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3618)

  **Форма вызова [`plm_create_with_memory`](../../docs/core_catalog/bindings/video.lm2#L3618):**

  ```lm2
  video\pl_mpeg\plm_create_with_memory(input_bytes input_length input_free_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-902)

  Источник: [pl_mpeg.h:284](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f42e08836ef9cf52).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_create_with_memory](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L284)

- [`video\plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L3258)

  Создайте демультиплексор с plm_buffer в качестве источника. При этом также будет предпринята попытка прочитать заголовки пакета и системы из buffer.

  **Форма вызова [`plm_demux_create`](../../docs/core_catalog/bindings/video.lm2#L3258):**

  ```lm2
  video\pl_mpeg\plm_demux_create(input_buffer input_destroy_when_done)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1817)

  Источник: [pl_mpeg.h:597](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L597) · [pl_mpeg.h:600](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f5a8a67966f42592).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_create](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L600)

- [`video\plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L3912)

  Уничтожьте демультиплексор и освободите все данные.

  **Форма вызова [`plm_demux_destroy`](../../docs/core_catalog/bindings/video.lm2#L3912):**

  ```lm2
  video\pl_mpeg\plm_demux_destroy(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1832)

  Источник: [pl_mpeg.h:603](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L603) · [pl_mpeg.h:605](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_d008ad1c504102dc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L605)

- [`video\plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3349)

  Получите продолжительность для указанного type packet, то есть интервал между первым PTS и последним PTS в источнике данных. Это имеет смысл только в том случае, если базовым источником данных является файл или фиксированная memory.

  **Форма вызова [`plm_demux_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3349):**

  ```lm2
  video\pl_mpeg\plm_demux_get_duration(input_self input_type)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1987)

  Источник: [pl_mpeg.h:657](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L657) · [pl_mpeg.h:661](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_31e779aa19ca91b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_get_duration](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L661)

- [`video\plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3872)

  Возвращает количество audio stream, найденных в системном заголовке. Будет предпринята попытка прочитать системный заголовок, если он еще не присутствует.

  **Форма вызова [`plm_demux_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3872):**

  ```lm2
  video\pl_mpeg\plm_demux_get_num_audio_streams(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1938)

  Источник: [pl_mpeg.h:626](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L626) · [pl_mpeg.h:629](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_7c60ca4ad735e4e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_get_num_audio_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L629)

- [`video\plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3879)

  Возвращает количество видеопотоков, найденных в системном заголовке. Будет предпринята попытка прочитать системный заголовок, если он еще не присутствует.

  **Форма вызова [`plm_demux_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3879):**

  ```lm2
  video\pl_mpeg\plm_demux_get_num_video_streams(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1932)

  Источник: [pl_mpeg.h:620](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L620) · [pl_mpeg.h:623](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L623)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1a5a933363b88348).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_get_num_video_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L623)

- [`video\plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L3357)

  Получите PTS первого packet этого type. Возвращает PLM_PACKET_INVALID_TS, если packet этого type не найден.

  **Форма вызова [`plm_demux_get_start_time`](../../docs/core_catalog/bindings/video.lm2#L3357):**

  ```lm2
  video\pl_mpeg\plm_demux_get_start_time(input_self input_type)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1962)

  Источник: [pl_mpeg.h:651](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L651) · [pl_mpeg.h:654](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L654)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0daf4d70df4f7909).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_get_start_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L654)

- [`video\plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3885)

  Узнайте, закончился ли файл. Это будет очищено при поиске или перемотке назад.

  **Форма вызова [`plm_demux_has_ended`](../../docs/core_catalog/bindings/video.lm2#L3885):**

  ```lm2
  video\pl_mpeg\plm_demux_has_ended(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1951)

  Источник: [pl_mpeg.h:637](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L637) · [pl_mpeg.h:639](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L639)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_9c16ce7d8175f533).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L639)

- [`video\plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3892)

  Возвращает TRUE/FALSE , были ли найдены заголовки пакета и системы. Будет предпринята попытка прочитать заголовки, если их еще нет.

  **Форма вызова [`plm_demux_has_headers`](../../docs/core_catalog/bindings/video.lm2#L3892):**

  ```lm2
  video\pl_mpeg\plm_demux_has_headers(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1839)

  Источник: [pl_mpeg.h:608](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L608) · [pl_mpeg.h:611](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L611)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0532dca61ee4c304).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_has_headers](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L611)

- [`video\plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L3370)

  Проверьте файл на предмет фактического количества видео/audio stream. Подробности смотрите в plm_probe().

  **Форма вызова [`plm_demux_probe`](../../docs/core_catalog/bindings/video.lm2#L3370):**

  ```lm2
  video\pl_mpeg\plm_demux_probe(input_self input_probesize)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1899)

  Источник: [pl_mpeg.h:614](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L614) · [pl_mpeg.h:617](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L617)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_967b052762243906).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_probe](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L617)

- [`video\plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L3918)

  Перемотка внутреннего buffer. См. plm_buffer_rewind().

  **Форма вызова [`plm_demux_rewind`](../../docs/core_catalog/bindings/video.lm2#L3918):**

  ```lm2
  video\pl_mpeg\plm_demux_rewind(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1944)

  Источник: [pl_mpeg.h:632](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L632) · [pl_mpeg.h:634](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L634)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_0aa69290c982a0b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_demux_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L634)

- [`video\plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L4052)

  Уничтожьте instance plmpeg и освободите все данные.

  **Форма вызова [`plm_destroy`](../../docs/core_catalog/bindings/video.lm2#L4052):**

  ```lm2
  video\pl_mpeg\plm_destroy(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-954)

  Источник: [pl_mpeg.h:294](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L294) · [pl_mpeg.h:296](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_6922b3d0e9e7665f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L296)

- [`video\plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3964)

  Получите или установите, включено ли декодирование звука. По умолчанию TRUE.

  **Форма вызова [`plm_get_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3964):**

  ```lm2
  video\pl_mpeg\plm_get_audio_enabled(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-966)

  Источник: [pl_mpeg.h:346](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L346) · [pl_mpeg.h:348](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L348)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_86e01681d18ff23f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_audio_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L348)

- [`video\plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3931)

  Получите или установите время ожидания звука в секундах — время, в течение которого аудиосэмплы декодируются раньше (или позже) времени декодирования видео. Обычно это значение должно быть установлено на продолжительность buffer аудио API, который вы используете для вывода. Например. для SDL2: (SDL_AudioSpec. семплы/частота сэмплирования)

  **Форма вызова [`plm_get_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3931):**

  ```lm2
  video\pl_mpeg\plm_get_audio_lead_time(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1080)

  Источник: [pl_mpeg.h:367](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L367) · [pl_mpeg.h:372](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_d1cacc8d060b0758).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_audio_lead_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L372)

- [`video\plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3937)

  Получите продолжительность видео основного источника в секундах.

  **Форма вызова [`plm_get_duration`](../../docs/core_catalog/bindings/video.lm2#L3937):**

  ```lm2
  video\pl_mpeg\plm_get_duration(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1092)

  Источник: [pl_mpeg.h:381](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L381) · [pl_mpeg.h:383](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_aee552ab05c45083).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_duration](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L383)

- [`video\plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L3969)

  **Форма вызова [`plm_get_height`](../../docs/core_catalog/bindings/video.lm2#L3969):**

  ```lm2
  video\pl_mpeg\plm_get_height(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1052)

  Источник: [pl_mpeg.h:337](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_28bb0608cd62b4c5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_height](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L337)

- [`video\plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L3975)

  Получить или установить цикл. По умолчанию FALSE.

  **Форма вызова [`plm_get_loop`](../../docs/core_catalog/bindings/video.lm2#L3975):**

  ```lm2
  video\pl_mpeg\plm_get_loop(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1110)

  Источник: [pl_mpeg.h:391](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L391) · [pl_mpeg.h:393](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L393)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_86da7d4d60042602).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_loop](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L393)

- [`video\plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3981)

  Получите количество audio stream (0--4)  указано в шапке системы.

  **Форма вызова [`plm_get_num_audio_streams`](../../docs/core_catalog/bindings/video.lm2#L3981):**

  ```lm2
  video\pl_mpeg\plm_get_num_audio_streams(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1070)

  Источник: [pl_mpeg.h:352](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L352) · [pl_mpeg.h:354](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_860b1a429f673c19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_num_audio_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L354)

- [`video\plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3987)

  Получите количество видеопотоков (0--1)  указано в шапке системы.

  **Форма вызова [`plm_get_num_video_streams`](../../docs/core_catalog/bindings/video.lm2#L3987):**

  ```lm2
  video\pl_mpeg\plm_get_num_video_streams(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1042)

  Источник: [pl_mpeg.h:329](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L329) · [pl_mpeg.h:331](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ffb63fc99d8ef8fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_num_video_streams](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L331)

- [`video\plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3948)

  **Форма вызова [`plm_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L3948):**

  ```lm2
  video\pl_mpeg\plm_get_pixel_aspect_ratio(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1064)

  Источник: [pl_mpeg.h:338](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_90f78347d7f64958).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_pixel_aspect_ratio](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L338)

- [`video\plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3993)

  Получите частоту дискретизации audio stream в сэмплах в секунду.

  **Форма вызова [`plm_get_samplerate`](../../docs/core_catalog/bindings/video.lm2#L3993):**

  ```lm2
  video\pl_mpeg\plm_get_samplerate(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1074)

  Источник: [pl_mpeg.h:362](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L362) · [pl_mpeg.h:364](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_785bb36ad875df54).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_samplerate](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L364)

- [`video\plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L3954)

  Получите текущее внутреннее время в секундах.

  **Форма вызова [`plm_get_time`](../../docs/core_catalog/bindings/video.lm2#L3954):**

  ```lm2
  video\pl_mpeg\plm_get_time(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1088)

  Источник: [pl_mpeg.h:376](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L376) · [pl_mpeg.h:378](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_872744fe18a24380).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L378)

- [`video\plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3999)

  Получите или установите, включено ли декодирование видео. По умолчанию TRUE.

  **Форма вызова [`plm_get_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3999):**

  ```lm2
  video\pl_mpeg\plm_get_video_enabled(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1025)

  Источник: [pl_mpeg.h:323](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L323) · [pl_mpeg.h:325](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L325)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f52200e7db50ceb2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_video_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L325)

- [`video\plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L4005)

  Получите ширину/высоту отображения видеопотока.

  **Форма вызова [`plm_get_width`](../../docs/core_catalog/bindings/video.lm2#L4005):**

  ```lm2
  video\pl_mpeg\plm_get_width(input_self)
  ```

  <a id="worked-capi_8f743c3fad5bb492"></a>
  **Пример на LMX · `plm_get_width`**

  Сравним результат `plm_get_width` с порогом 16, включая саму границу.

  ```lm2
  int: measured video\pl_mpeg\plm_get_width(self)
  int: atLeast16 measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [pl_mpeg.h:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1046)

  Источник: [pl_mpeg.h:334](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L334) · [pl_mpeg.h:336](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L336)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_8f743c3fad5bb492).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_get_width](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L336)

- [`video\plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4011)

  Узнайте, закончился ли файл. Если цикл включен, он всегда будет возвращать FALSE.

  **Форма вызова [`plm_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4011):**

  ```lm2
  video\pl_mpeg\plm_has_ended(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1118)

  Источник: [pl_mpeg.h:397](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L397) · [pl_mpeg.h:400](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_e77be6bab6615cb1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L400)

- [`video\plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L4019)

  Узнайте, есть ли у нас заголовки для всех доступных stream, и мы можем сообщить количество видео/audio stream, размеры видео, частоту кадров и частоту дискретизации звука. Это возвращает FALSE, если файл не является файлом MPEG-PS  или — если файл не используется в качестве источника — когда доступно недостаточно данных.

  **Форма вызова [`plm_has_headers`](../../docs/core_catalog/bindings/video.lm2#L4019):**

  ```lm2
  video\pl_mpeg\plm_has_headers(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-970)

  Источник: [pl_mpeg.h:299](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L299) · [pl_mpeg.h:305](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c1b3a46a4f36eec3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_has_headers](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L305)

- [`video\plm_probe`](../../docs/core_catalog/bindings/video.lm2#L3563)

  Проверьте данные MPEG-PS , чтобы найти фактическое количество видео- и audio stream в buffer. Для некоторых файлов (например, VideoCD) это может быть более точным, чем просто чтение количества stream из заголовков. Это следует использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending.

  **Форма вызова [`plm_probe`](../../docs/core_catalog/bindings/video.lm2#L3563):**

  ```lm2
  video\pl_mpeg\plm_probe(input_self input_probesize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте данные MPEG-PS , чтобы найти фактическое количество видео- и audio stream в buffer. Для некоторых файлов (например, VideoCD) это может быть более точным, чем просто чтение количества stream из заголовков. Это следует использовать только тогда, когда базовый plm_buffer доступен для поиска, то есть для файлов, фиксированных buffer memory или buffer _for_appending.

  При использовании с buffer динамической memory декодирование размера зонда будет пропущено! Необходимый размер зонда зависит от файлов, которые вы собираетесь читать. Обычно нескольких сотен KB должно быть достаточно, чтобы найти все stream.

  После этого используйте plm_get_num_{audio|video}_streams(), чтобы получить количество stream в файле. Возвращает TRUE, если в пределах размера зонда обнаружены какие-либо stream.

  </details>

  **Реализация в заголовке:** [pl_mpeg.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-989)

  Источник: [pl_mpeg.h:308](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L308) · [pl_mpeg.h:320](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_7bc68a7c90d49306).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_probe](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L320)

- [`video\plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L4058)

  Перемотать все buffer обратно в начало.

  **Форма вызова [`plm_rewind`](../../docs/core_catalog/bindings/video.lm2#L4058):**

  ```lm2
  video\pl_mpeg\plm_rewind(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1096)

  Источник: [pl_mpeg.h:386](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L386) · [pl_mpeg.h:388](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f1c5281c45eeb337).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L388)

- [`video\plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3490)

  **Форма вызова [`plm_set_audio_enabled`](../../docs/core_catalog/bindings/video.lm2#L3490):**

  ```lm2
  video\pl_mpeg\plm_set_audio_enabled(input_self input_enabled)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1002)

  Источник: [pl_mpeg.h:349](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_1c202554890cedfe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_audio_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L349)

- [`video\plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3433)

  **Форма вызова [`plm_set_audio_lead_time`](../../docs/core_catalog/bindings/video.lm2#L3433):**

  ```lm2
  video\pl_mpeg\plm_set_audio_lead_time(input_self input_lead_time)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1084)

  Источник: [pl_mpeg.h:373](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_e2adb93da36f5a9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_audio_lead_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L373)

- [`video\plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L3517)

  Установите желаемый audio stream (0--3). Default 0.

  **Форма вызова [`plm_set_audio_stream`](../../docs/core_catalog/bindings/video.lm2#L3517):**

  ```lm2
  video\pl_mpeg\plm_set_audio_stream(input_self input_stream_index)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1015)

  Источник: [pl_mpeg.h:357](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L357) · [pl_mpeg.h:359](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L359)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_863a59573d2ce816).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_audio_stream](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L359)

- [`video\plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L3506)

  **Форма вызова [`plm_set_loop`](../../docs/core_catalog/bindings/video.lm2#L3506):**

  ```lm2
  video\pl_mpeg\plm_set_loop(input_self input_loop)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1114)

  Источник: [pl_mpeg.h:394](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L394)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_6244fb58bb4df129).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_loop](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L394)

- [`video\plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3496)

  **Форма вызова [`plm_set_video_enabled`](../../docs/core_catalog/bindings/video.lm2#L3496):**

  ```lm2
  video\pl_mpeg\plm_set_video_enabled(input_self input_enabled)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-1029)

  Источник: [pl_mpeg.h:326](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L326)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ae210cf1c115cc84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_set_video_enabled](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L326)

- [`video\plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3284)

  ---------------------------------------------------------------------------- plm_video public API Декодирование видеоданных MPEG1 ("mpeg1") в необработанные frame YCrCb

  **Форма вызова [`plm_video_create_with_buffer`](../../docs/core_catalog/bindings/video.lm2#L3284):**

  ```lm2
  video\pl_mpeg\plm_video_create_with_buffer(input_buffer input_destroy_when_done)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте видеодекодер с plm_buffer в качестве источника.

  </details>

  **Реализация в заголовке:** [pl_mpeg.h:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2779)

  Источник: [pl_mpeg.h:671](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L671) · [pl_mpeg.h:678](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L678)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_f49d2556caf8a110).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_create_with_buffer](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L678)

- [`video\plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L4127)

  Уничтожьте видеодекодер и освободите все данные.

  **Форма вызова [`plm_video_destroy`](../../docs/core_catalog/bindings/video.lm2#L4127):**

  ```lm2
  video\pl_mpeg\plm_video_destroy(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2794)

  Источник: [pl_mpeg.h:681](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L681) · [pl_mpeg.h:683](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L683)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_82a6cf1cf026f9fe).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_destroy](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L683)

- [`video\plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L4089)

  **Форма вызова [`plm_video_get_height`](../../docs/core_catalog/bindings/video.lm2#L4089):**

  ```lm2
  video\pl_mpeg\plm_video_get_height(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2824)

  Источник: [pl_mpeg.h:701](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L701)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_5b181c63126b1116).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_get_height](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L701)

- [`video\plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L4074)

  **Форма вызова [`plm_video_get_pixel_aspect_ratio`](../../docs/core_catalog/bindings/video.lm2#L4074):**

  ```lm2
  video\pl_mpeg\plm_video_get_pixel_aspect_ratio(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2812)

  Источник: [pl_mpeg.h:695](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L695)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_11c894d27c3636c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_get_pixel_aspect_ratio](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L695)

- [`video\plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L4080)

  Получите текущее внутреннее время в секундах.

  **Форма вызова [`plm_video_get_time`](../../docs/core_catalog/bindings/video.lm2#L4080):**

  ```lm2
  video\pl_mpeg\plm_video_get_time(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2834)

  Источник: [pl_mpeg.h:711](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L711) · [pl_mpeg.h:713](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L713)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c368a65c09b02a93).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_get_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L713)

- [`video\plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L4095)

  Получите ширину/высоту дисплея.

  **Форма вызова [`plm_video_get_width`](../../docs/core_catalog/bindings/video.lm2#L4095):**

  ```lm2
  video\pl_mpeg\plm_video_get_width(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2818)

  Источник: [pl_mpeg.h:698](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L698) · [pl_mpeg.h:700](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L700)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_5e7281fc5dd157e1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_get_width](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L700)

- [`video\plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4101)

  Узнайте, закончился ли файл. Это будет очищено при перемотке назад.

  **Форма вызова [`plm_video_has_ended`](../../docs/core_catalog/bindings/video.lm2#L4101):**

  ```lm2
  video\pl_mpeg\plm_video_has_ended(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2851)

  Источник: [pl_mpeg.h:728](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L728) · [pl_mpeg.h:730](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L730)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_dd869313f41fc605).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_has_ended](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L730)

- [`video\plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L4107)

  Узнайте, был ли найден заголовок последовательности, и мы сможем точно сообщить о размерах и частоте кадров.

  **Форма вызова [`plm_video_has_header`](../../docs/core_catalog/bindings/video.lm2#L4107):**

  ```lm2
  video\pl_mpeg\plm_video_has_header(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2921)

  Источник: [pl_mpeg.h:686](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L686) · [pl_mpeg.h:689](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L689)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_2ce0c28e8a03479c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_has_header](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L689)

- [`video\plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L4133)

  Перемотка внутреннего buffer. См. plm_buffer_rewind().

  **Форма вызова [`plm_video_rewind`](../../docs/core_catalog/bindings/video.lm2#L4133):**

  ```lm2
  video\pl_mpeg\plm_video_rewind(input_self)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2843)

  Источник: [pl_mpeg.h:723](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L723) · [pl_mpeg.h:725](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L725)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_42fd88dd5c232240).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_rewind](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L725)

- [`video\plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L3589)

  Установите режим "no delay". Если этот параметр включен, декодер предполагает, что видео *не* содержит B-frame. Это полезно для уменьшения задержки при потоковой передаче. По умолчанию — FALSE.

  **Форма вызова [`plm_video_set_no_delay`](../../docs/core_catalog/bindings/video.lm2#L3589):**

  ```lm2
  video\pl_mpeg\plm_video_set_no_delay(input_self input_no_delay)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2830)

  Источник: [pl_mpeg.h:704](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L704) · [pl_mpeg.h:708](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_ef8a04937f5a9069).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_set_no_delay](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L708)

- [`video\plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L3576)

  Установите текущее внутреннее время в секундах. Это полезно только в том случае, если вы манипулируете базовым видеобуфером и хотите установить правильные timestamp.

  **Форма вызова [`plm_video_set_time`](../../docs/core_catalog/bindings/video.lm2#L3576):**

  ```lm2
  video\pl_mpeg\plm_video_set_time(input_self input_time)
  ```

  **Реализация в заголовке:** [pl_mpeg.h:2838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpl_mpeg%2Fpl_mpeg.h&lang=ru#line-2838)

  Источник: [pl_mpeg.h:716](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L716) · [pl_mpeg.h:720](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L720)

  [Полная справка](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_564dbdba3f98aa0b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MPEG-1](https://ru.wikipedia.org/wiki/MPEG-1) · [Репозиторий: pl_mpeg: plm_video_set_time](https://github.com/phoboslab/pl_mpeg/blob/c871f2be022ece7ef4f64230b4fb8e1fb9eb6023/pl_mpeg.h#L720)

<a id="example-capi_4b1df25f0240a045"></a>
### Пример на LMX · `jo_write_mpeg`

Откроем новый двоичный файл для записи. Для чёрного кадра 16 × 16 подготовим 1024 нулевых байта, по четыре байта на пиксель RGBX. Зададим 30 кадров в секунду.

```lm2
BlackVideoFrame:
    @FILE: file
    const_uchar_ptr: pixels
    run:
        int: width 16
        int: height 16
        int: fps 30
        video\jo_mpeg\jo_write_mpeg(file pixels width height fps)
```

В файл попадает кадр MPEG. У функции нет возвращаемого значения, поэтому ошибки записи нужно проверять у самого потока.

[`jo_write_mpeg`](../../docs/core_catalog/bindings/help/media_jo_mpeg.ru.md#method-capi_4b1df25f0240a045) · [Исходные данные](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2#L75) · [Проверка вызова](../../docs/core_catalog/bindings/media_jo_mpeg.help.lm2#L116)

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
        size_t: remaining video\pl_mpeg\plm_buffer_get_remaining(buffer)
        return: remaining >= 4
```

Все четыре байта ещё доступны. Проверка длины разрешает чтение, а сами байты определяют значение кода.

[`plm_buffer_get_remaining`](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#method-capi_c159a44fbad96ea6) · [Исходные данные](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/media_pl_mpeg.help.lm2#L60)

**Практические примеры**

- [Преобразовать плоскости яркости и цвета в RGB](../../docs/core_catalog/bindings/help/media_pl_mpeg.ru.md#scenario-more_systems_plmpeg_yuv_rgb)

<a id="purpose-input"></a>
## Чтение и позиционирование

Потоковый буфер хранит ещё не обработанные байты. Для чтения из файла или пользовательского источника используются разные способы заполнения; позиционирование согласуется с возможностями источника.

**Аргументы:** `context` — Контекст nestegg: `read_reset` возвращает парсер к последнему корректному состоянию перед ошибкой `read_packet`.

- [`video\nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L3038)

  Сбросьте состояние синтаксического анализатора до последнего допустимого состояния перед сбоем nestegg_read_packet.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_read_reset`](../../docs/core_catalog/bindings/video.lm2#L3038):**

  ```lm2
  video\nestegg\nestegg_read_reset(input_context)
  ```

  <a id="worked-capi_e6da36f56a9a2c5a"></a>
  **Пример на LMX · `nestegg_read_reset`**

  Сверим ответ `nestegg_read_reset` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed video\nestegg\nestegg_read_reset(context)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [nestegg.c:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3437)

  Источник: [nestegg.h:386](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L386) · [nestegg.h:390](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L390)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e6da36f56a9a2c5a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_read_reset](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L390)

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

- [`video\H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2441)

  Инициализировать сеанс кодирования

  **Результат:** -ноль в случае успеха
  -error code (H264E_STATUS_*), в случае неудачи

  **Форма вызова [`H264E_init`](../../docs/core_catalog/bindings/video.lm2#L2441):**

  ```lm2
  video\minih264\H264E_init(input_enc input_param)
  ```

  **Реализация в заголовке:** [minih264e.h:11182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11182)

  Источник: [minih264e.h:270](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L270) · [minih264e.h:277](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_2f2d699135e1cf63).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: minih264: H264E_init](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L277)

- [`video\H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2405)

  Это function "hack" для установки внутреннего состояния управления скоростью. Обратите внимание, что кодер позволяет приложению полностью игнорировать управление скоростью, поэтому эту function следует использовать только ленивым программистам, которые просто хотят изменить размер VBV, не реализуя пользовательское управление скоростью.

  **Форма вызова [`H264E_set_vbv_state`](../../docs/core_catalog/bindings/video.lm2#L2405):**

  ```lm2
  video\minih264\H264E_set_vbv_state(input_enc input_vbv_size_bytes input_vbv_fullness_bytes)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что уровень H.264 определяется размером VBV при инициализации.

  </details>

  **Реализация в заголовке:** [minih264e.h:11708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11708)

  Источник: [minih264e.h:300](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L300) · [minih264e.h:308](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_27a199f78f570bbc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: minih264: H264E_set_vbv_state](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L308)

- [`video\H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L2460)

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

  **Форма вызова [`H264E_sizeof`](../../docs/core_catalog/bindings/video.lm2#L2460):**

  ```lm2
  video\minih264\H264E_sizeof(input_param input_sizeof_persist input_sizeof_scratch)
  ```

  **Реализация в заголовке:** [minih264e.h:11678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminih264%2Fminih264e.h&lang=ru#line-11678)

  Источник: [minih264e.h:242](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L242) · [minih264e.h:264](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_456860c95259f83f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: minih264: H264E_sizeof](https://github.com/lieff/minih264/blob/207dee34b6996cc51570ca3b92f2f98c76176749/minih264e.h#L264)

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
          int: persistentSize 0
          int: scratchSize 0
          Standard\assert(video\minih264\H264E_sizeof(@config @persistentSize @scratchSize) = Minih264Native\H264E_STATUS_SUCCESS())
          @video\minih264\H264E_persist_t: encoder Standard\malloc(persistentSize)
          @video\minih264\H264E_scratch_t: scratch Standard\malloc(scratchSize)
          @uchar: pixels Standard\malloc(384)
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
          @uchar: encoded 0
          int: size 0
          int: sps 0
          int: pps 0
          int: idr 0
          Standard\assert(video\minih264\H264E_encode(encoder scratch @options @frame @encoded @size) = Minih264Native\H264E_STATUS_SUCCESS())
          Standard\assert(encoded != 0 && size > 8)
          int: i 0
          while: i + 3 < size
              if: encoded[i] = 0 && encoded[i + 1] = 0 && encoded[i + 2] = 1
                  int: kind encoded[i + 3] & 31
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

- [`video\abs`](../../docs/core_catalog/bindings/video.lm2#L96)

  **Форма вызова [`abs`](../../docs/core_catalog/bindings/video.lm2#L96):**

  ```lm2
  video\h264bsd\abs(input_a)
  ```

  Источник: [h264bsd_util.h:178](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_964cfbb9c1c94a4c).

  **По теме:** [DevDocs: abs (связанная операция C)](https://devdocs.io/c/numeric/math/abs) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\clip`](../../docs/core_catalog/bindings/video.lm2#L109)

  **Форма вызова [`clip`](../../docs/core_catalog/bindings/video.lm2#L109):**

  ```lm2
  video\h264bsd\clip(input_x input_y input_z)
  ```

  Источник: [h264bsd_util.h:179](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_cd69c1cba3d2e1c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L838)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK несуществующая или неверная комбинация наборов параметров, попытка изменить SPS с изображением, отличным от IDR MEMORY_ALLOCATION_ERROR сбой при memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdActivateParamSets`](../../docs/core_catalog/bindings/video.lm2#L838):**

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

  Источник: [h264bsd_storage.c:265](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L265) · [h264bsd_storage.h:164](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L164)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_30389ad9f77b4304).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L928)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка, неверные данные stream PARAM_SET_ERROR использование неверного набора параметров

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckAccessUnitBoundary`](../../docs/core_catalog/bindings/video.lm2#L928):**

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

  Источник: [h264bsd_storage.c:591](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L591) · [h264bsd_storage.h:168](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_579f9a88f15a1e05).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L1017)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckDeltaPicOrderCnt`](../../docs/core_catalog/bindings/video.lm2#L1017):**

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

  Источник: [h264bsd_slice_header.c:1132](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1132) · [h264bsd_slice_header.h:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_0db8ed298694531d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L977)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckDeltaPicOrderCntBottom`](../../docs/core_catalog/bindings/video.lm2#L977):**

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

  Источник: [h264bsd_slice_header.c:1027](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1027) · [h264bsd_slice_header.h:160](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_1174148e5fbc6891).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L1215)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckIdrPicId`](../../docs/core_catalog/bindings/video.lm2#L1215):**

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

  Источник: [h264bsd_slice_header.c:842](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L842) · [h264bsd_slice_header.h:148](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6db9ea50442da3cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L996)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckPicOrderCntLsb`](../../docs/core_catalog/bindings/video.lm2#L996):**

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

  Источник: [h264bsd_slice_header.c:927](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L927) · [h264bsd_slice_header.h:154](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e9dd66b725dd4ab7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L1110)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckPpsId`](../../docs/core_catalog/bindings/video.lm2#L1110):**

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

  Источник: [h264bsd_slice_header.c:709](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L709) · [h264bsd_slice_header.h:141](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_cf139f0a061b16fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L1251)

  lint -e715 отключить информацию о lint nalUnitType не упоминается

  **Форма вызова [`h264bsdCheckPriorPicsFlag`](../../docs/core_catalog/bindings/video.lm2#L1251):**

  ```lm2
  video\h264bsd\h264bsdCheckPriorPicsFlag(input_noOutputOfPriorPicsFlag input_pStrmData input_pSeqParamSet input_pPicParamSet input_nalUnitType)
  ```

  **Реализация C:** [h264bsd_slice_header.c:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_slice_header.c&lang=ru#line-1400)

  Источник: [h264bsd_slice_header.c:1399](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1399) · [h264bsd_slice_header.h:180](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_fefd7a42662d0e33).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L1038)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неверные данные stream

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCheckRedundantPicCnt`](../../docs/core_catalog/bindings/video.lm2#L1038):**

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

  Источник: [h264bsd_slice_header.c:1237](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.c#L1237) · [h264bsd_slice_header.h:173](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_header.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7b562c93a5e8138e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L433)

  **Форма вызова [`h264bsdClearMbLayer`](../../docs/core_catalog/bindings/video.lm2#L433):**

  ```lm2
  video\h264bsd\h264bsdClearMbLayer(input_pMbLayer input_size)
  ```

  Источник: [h264bsd_macroblock_layer.h:208](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6088d056e53aaeea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L1784)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCompareSeqParamSets`](../../docs/core_catalog/bindings/video.lm2#L1784):**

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

  Источник: [h264bsd_seq_param_set.c:492](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.c#L492) · [h264bsd_seq_param_set.h:84](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_seq_param_set.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6bc174804c2ab2a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L820)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdComputeSliceGroupMap`](../../docs/core_catalog/bindings/video.lm2#L820):**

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

  Источник: [h264bsd_storage.c:556](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L556) · [h264bsd_storage.h:165](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c7d4a661db36e98d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L635)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdConceal`](../../docs/core_catalog/bindings/video.lm2#L635):**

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

  Источник: [h264bsd_conceal.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_conceal.c#L61) · [h264bsd_conceal.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_conceal.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_01075c0dd3ed3069).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L2088)

  ------------------------------------------------------------------------------

  **Результат:** количество ведущих нулей в кодовом слове

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/video.lm2#L2088):**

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

  Источник: [h264bsd_util.c:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L61) · [h264bsd_util.h:166](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d95083c99fbd0633).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L1457)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFillBlock`](../../docs/core_catalog/bindings/video.lm2#L1457):**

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

  Источник: [h264bsd_reconstruct.c:2222](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L2222) · [h264bsd_reconstruct.h:72](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7a04e6c7054e3e58).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdFillBlock](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L72)

- [`video\h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L1331)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFillRow7`](../../docs/core_catalog/bindings/video.lm2#L1331):**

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

  Источник: [h264bsd_reconstruct.c:2174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L2174) · [h264bsd_reconstruct.h:203](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_69a14b56f2011420).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdFillRow7](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L203)

- [`video\h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L1743)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFlushDpb`](../../docs/core_catalog/bindings/video.lm2#L1743):**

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

  Источник: [h264bsd_dpb.c:1489](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1489) · [h264bsd_dpb.h:145](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_acc63da2101fb572).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdFlushDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L145)

- [`video\h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L1749)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdFreeDpb`](../../docs/core_catalog/bindings/video.lm2#L1749):**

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

  Источник: [h264bsd_dpb.c:1515](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1515) · [h264bsd_dpb.h:147](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6c972a1f804afe88).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdFreeDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L147)

- [`video\h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L448)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседний макроблок NULL, если недоступен

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdGetNeighbourMb`](../../docs/core_catalog/bindings/video.lm2#L448):**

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

  Источник: [h264bsd_neighbour.c:178](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L178) · [h264bsd_neighbour.h:69](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_fdbe85514e459fad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L391)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdGetNeighbourPels`](../../docs/core_catalog/bindings/video.lm2#L391):**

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

  Источник: [h264bsd_intra_prediction.c:535](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L535) · [h264bsd_intra_prediction.h:64](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_687c36def289e346).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L257)

  ------------------------------------------------------------------------------

  **Результат:** pointer на желаемые данные эталонного изображения NULL, если указан неверный index или несуществующее изображение

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdGetRefPicData`](../../docs/core_catalog/bindings/video.lm2#L257):**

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

  Источник: [h264bsd_dpb.c:833](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L833) · [h264bsd_dpb.h:122](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_dfcb44ba833de815).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdGetRefPicData](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L122)

- [`video\h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L300)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR, если memory allocation не удалось

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInitDpb`](../../docs/core_catalog/bindings/video.lm2#L300):**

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

  Источник: [h264bsd_dpb.c:951](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L951) · [h264bsd_dpb.h:102](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_ad7b814ea506c5d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInitDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L102)

- [`video\h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L601)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInitMbNeighbours`](../../docs/core_catalog/bindings/video.lm2#L601):**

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

  Источник: [h264bsd_neighbour.c:104](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L104) · [h264bsd_neighbour.h:66](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_22238c7504f53c6d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L1756)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInitRefPicList`](../../docs/core_catalog/bindings/video.lm2#L1756):**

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

  Источник: [h264bsd_dpb.c:1084](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1084) · [h264bsd_dpb.h:118](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_72a3187b4728ae36).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInitRefPicList](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L118)

- [`video\h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L1878)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInitStorage`](../../docs/core_catalog/bindings/video.lm2#L1878):**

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

  Источник: [h264bsd_storage.c:68](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L68) · [h264bsd_storage.h:158](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_43ea02b036cd194e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L471)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка в прогнозировании вектора движения

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterPrediction`](../../docs/core_catalog/bindings/video.lm2#L471):**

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

  Источник: [h264bsd_inter_prediction.c:171](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_inter_prediction.c#L171) · [h264bsd_inter_prediction.h:53](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_inter_prediction.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_28e37bd1f0987b97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L1407)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateChromaHor`](../../docs/core_catalog/bindings/video.lm2#L1407):**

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

  Источник: [h264bsd_reconstruct.c:86](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L86) · [h264bsd_reconstruct.h:83](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_292820b9aef5ab22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateChromaHor](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L83)

- [`video\h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L1583)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateChromaHorVer`](../../docs/core_catalog/bindings/video.lm2#L1583):**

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

  Источник: [h264bsd_reconstruct.c:289](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L289) · [h264bsd_reconstruct.h:105](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8a07b90eb85010f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateChromaHorVer](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L105)

- [`video\h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L1432)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateChromaVer`](../../docs/core_catalog/bindings/video.lm2#L1432):**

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

  Источник: [h264bsd_reconstruct.c:193](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L193) · [h264bsd_reconstruct.h:94](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L94)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_abc96977cdd27008).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateChromaVer](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L94)

- [`video\h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L1355)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateHorHalf`](../../docs/core_catalog/bindings/video.lm2#L1355):**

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

  Источник: [h264bsd_reconstruct.c:730](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L730) · [h264bsd_reconstruct.h:138](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_329ffed4f5c73b8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateHorHalf](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L138)

- [`video\h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1481)

  **Форма вызова [`h264bsdInterpolateHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1481):**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
  ```

  **Реализация C:** [h264bsd_reconstruct.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-865)

  Источник: [h264bsd_reconstruct.h:148](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_df782ee064db3416).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateHorQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L148)

- [`video\h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1518)

  **Форма вызова [`h264bsdInterpolateHorVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1518):**

  ```lm2
  video\h264bsd\h264bsdInterpolateHorVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horVerOffset)
  ```

  **Реализация C:** [h264bsd_reconstruct.c:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1003)

  Источник: [h264bsd_reconstruct.h:159](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c8d1cabd6db659b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateHorVerQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L159)

- [`video\h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L1368)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateMidHalf`](../../docs/core_catalog/bindings/video.lm2#L1368):**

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

  Источник: [h264bsd_reconstruct.c:1197](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L1197) · [h264bsd_reconstruct.h:170](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_20e234fad4438fd9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateMidHalf](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L170)

- [`video\h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1494)

  **Форма вызова [`h264bsdInterpolateMidHorQuarter`](../../docs/core_catalog/bindings/video.lm2#L1494):**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidHorQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_horOffset)
  ```

  **Реализация C:** [h264bsd_reconstruct.c:1599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1599)

  Источник: [h264bsd_reconstruct.h:191](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L191)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_cfa505135aa089d3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateMidHorQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L191)

- [`video\h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1542)

  **Форма вызова [`h264bsdInterpolateMidVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1542):**

  ```lm2
  video\h264bsd\h264bsdInterpolateMidVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
  ```

  **Реализация C:** [h264bsd_reconstruct.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-1395)

  Источник: [h264bsd_reconstruct.h:180](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_17d2cec8eb918880).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateMidVerQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L180)

- [`video\h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L1381)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdInterpolateVerHalf`](../../docs/core_catalog/bindings/video.lm2#L1381):**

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

  Источник: [h264bsd_reconstruct.c:478](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.c#L478) · [h264bsd_reconstruct.h:117](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_b712f13b26b16e2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateVerHalf](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L117)

- [`video\h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1555)

  **Форма вызова [`h264bsdInterpolateVerQuarter`](../../docs/core_catalog/bindings/video.lm2#L1555):**

  ```lm2
  video\h264bsd\h264bsdInterpolateVerQuarter(input_ref input_mb input_x0 input_y0 input_width input_height input_partWidth input_partHeight input_verOffset)
  ```

  **Реализация C:** [h264bsd_reconstruct.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh264bsd%2Fsrc%2Fh264bsd_reconstruct.c&lang=ru#line-608)

  Источник: [h264bsd_reconstruct.h:127](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_ef7fc9fd00a72f6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdInterpolateVerQuarter](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_reconstruct.h#L127)

- [`video\h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L542)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIntra16x16Prediction`](../../docs/core_catalog/bindings/video.lm2#L542):**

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

  Источник: [h264bsd_intra_prediction.c:616](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L616) · [h264bsd_intra_prediction.h:58](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_446275260a8f3a01).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L586)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIntra4x4Prediction`](../../docs/core_catalog/bindings/video.lm2#L586):**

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

  Источник: [h264bsd_intra_prediction.c:689](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L689) · [h264bsd_intra_prediction.h:55](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_3ba0fd1fdcdb8fbf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L565)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIntraChromaPrediction`](../../docs/core_catalog/bindings/video.lm2#L565):**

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

  Источник: [h264bsd_intra_prediction.c:835](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L835) · [h264bsd_intra_prediction.h:61](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4b894d0350c67b9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L521)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK ошибка во внутреннем прогнозировании

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIntraPrediction`](../../docs/core_catalog/bindings/video.lm2#L521):**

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

  Источник: [h264bsd_intra_prediction.c:450](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.c#L450) · [h264bsd_intra_prediction.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_intra_prediction.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d905bc8433842a0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L1771)

  ------------------------------------------------------------------------------

  **Результат:** Сосед TRUE доступен Сосед FALSE недоступен

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdIsNeighbourAvailable`](../../docs/core_catalog/bindings/video.lm2#L1771):**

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

  Источник: [h264bsd_neighbour.c:348](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L348) · [h264bsd_neighbour.h:71](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4ca6aeee957e07bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L223)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK неудача

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdMarkDecRefPic`](../../docs/core_catalog/bindings/video.lm2#L223):**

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

  Источник: [h264bsd_dpb.c:596](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L596) · [h264bsd_dpb.h:130](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d0a5348bd356ca82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdMarkDecRefPic](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L130)

- [`video\h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L795)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdMarkSliceCorrupted`](../../docs/core_catalog/bindings/video.lm2#L795):**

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

  Источник: [h264bsd_slice_data.c:275](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.c#L275) · [h264bsd_slice_data.h:57](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_slice_data.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4def623b1bb73491).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L180)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdMbPartPredMode`](../../docs/core_catalog/bindings/video.lm2#L180):**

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

  Источник: [h264bsd_macroblock_layer.c:245](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L245) · [h264bsd_macroblock_layer.h:206](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_a460881b55ccd7a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L1928)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_TRUE данных больше HANTRO_FALSE данных больше нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdMoreRbspData`](../../docs/core_catalog/bindings/video.lm2#L1928):**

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

  Источник: [h264bsd_util.c:150](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L150) · [h264bsd_util.h:172](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_2e010c3bc7e85ca7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L2050)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNeighbour4x4BlockA`](../../docs/core_catalog/bindings/video.lm2#L2050):**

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

  Источник: [h264bsd_neighbour.c:224](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L224) · [h264bsd_neighbour.h:73](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7077fa7d821a036d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L2058)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNeighbour4x4BlockB`](../../docs/core_catalog/bindings/video.lm2#L2058):**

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

  Источник: [h264bsd_neighbour.c:255](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L255) · [h264bsd_neighbour.h:74](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_441e5a3b61c0859f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L2066)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNeighbour4x4BlockC`](../../docs/core_catalog/bindings/video.lm2#L2066):**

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

  Источник: [h264bsd_neighbour.c:286](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L286) · [h264bsd_neighbour.h:75](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_da7708e07403da08).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L2074)

  ------------------------------------------------------------------------------

  **Результат:** pointer на соседнюю structure

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNeighbour4x4BlockD`](../../docs/core_catalog/bindings/video.lm2#L2074):**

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

  Источник: [h264bsd_neighbour.c:317](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.c#L317) · [h264bsd_neighbour.h:76](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_neighbour.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7d5e1c50547e4214).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L1287)

  ------------------------------------------------------------------------------

  **Результат:** адрес следующего макроблока 0, если ни один из следующих макроблоков не принадлежит той же группе слайсов, что и currMbAddr

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNextMbAddress`](../../docs/core_catalog/bindings/video.lm2#L1287):**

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

  Источник: [h264bsd_util.c:197](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L197) · [h264bsd_util.h:174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_5126d8296006af97).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L190)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNumMbPart`](../../docs/core_catalog/bindings/video.lm2#L190):**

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

  Источник: [h264bsd_macroblock_layer.c:273](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L273) · [h264bsd_macroblock_layer.h:195](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_8c122af9a1d95035).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L2027)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdNumSubMbPart`](../../docs/core_catalog/bindings/video.lm2#L2027):**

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

  Источник: [h264bsd_macroblock_layer.c:309](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L309) · [h264bsd_macroblock_layer.h:196](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4d9d9dcc53e87aab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L196)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdPredModeIntra16x16`](../../docs/core_catalog/bindings/video.lm2#L196):**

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

  Источник: [h264bsd_macroblock_layer.c:910](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L910) · [h264bsd_macroblock_layer.h:204](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_dc0ed52d2cdfae7c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L351)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успешно обработанные данные HANTRO_NOK находятся за пределами допустимого диапазона [-512, 511]

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdProcessBlock`](../../docs/core_catalog/bindings/video.lm2#L351):**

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

  Источник: [h264bsd_transform.c:73](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L73) · [h264bsd_transform.h:50](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_7601d609de7ec625).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L324)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdProcessChromaDc`](../../docs/core_catalog/bindings/video.lm2#L324):**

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

  Источник: [h264bsd_transform.c:340](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L340) · [h264bsd_transform.h:52](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_3d41c472e7d9f2f5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L332)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdProcessLumaDc`](../../docs/core_catalog/bindings/video.lm2#L332):**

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

  Источник: [h264bsd_transform.c:236](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.c#L236) · [h264bsd_transform.h:51](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_transform.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c41a555846e8967f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L1936)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK      RBSP обнаружены конечные bit HANTRO_NOK в противном случае

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdRbspTrailingBits`](../../docs/core_catalog/bindings/video.lm2#L1936):**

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

  Источник: [h264bsd_util.c:102](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.c#L102) · [h264bsd_util.h:170](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_util.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_caa7d5da9a81d948).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L242)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех HANTRO_NOK, если в командах изменения порядка указаны несуществующие изображения.

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdReorderRefPicList`](../../docs/core_catalog/bindings/video.lm2#L242):**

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

  Источник: [h264bsd_dpb.c:199](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L199) · [h264bsd_dpb.h:124](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_72f3c6d65475bb8e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdReorderRefPicList](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L124)

- [`video\h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L311)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdResetDpb`](../../docs/core_catalog/bindings/video.lm2#L311):**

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

  Источник: [h264bsd_dpb.c:1048](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.c#L1048) · [h264bsd_dpb.h:110](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_c1d16e32da79d3d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd: h264bsdResetDpb](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_dpb.h#L110)

- [`video\h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L1885)

  ------------------------------------------------------------------------------

  **Результат:** нет

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdResetStorage`](../../docs/core_catalog/bindings/video.lm2#L1885):**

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

  Источник: [h264bsd_storage.c:421](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L421) · [h264bsd_storage.h:159](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_6045a21513f85652).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L650)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR ошибка при memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdStorePicParamSet`](../../docs/core_catalog/bindings/video.lm2#L650):**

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

  Источник: [h264bsd_storage.c:188](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L188) · [h264bsd_storage.h:163](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_4c539e78770fd624).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L665)

  ------------------------------------------------------------------------------

  **Результат:** HANTRO_OK успех MEMORY_ALLOCATION_ERROR ошибка при memory allocation

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdStoreSeqParamSet`](../../docs/core_catalog/bindings/video.lm2#L665):**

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

  Источник: [h264bsd_storage.c:104](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L104) · [h264bsd_storage.h:162](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_09fdf163378b50fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L2017)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdSubMbPartMode`](../../docs/core_catalog/bindings/video.lm2#L2017):**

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

  Источник: [h264bsd_macroblock_layer.c:1424](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.c#L1424) · [h264bsd_macroblock_layer.h:198](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_macroblock_layer.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_e48290d94100ed56).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1847)

  ------------------------------------------------------------------------------

  **Форма вызова [`h264bsdValidParamSets`](../../docs/core_catalog/bindings/video.lm2#L1847):**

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

  Источник: [h264bsd_storage.c:843](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.c#L843) · [h264bsd_storage.h:174](https://github.com/oneam/h264bsd/blob/42bcb5d753ad86d84903354bf3c68423c28adb7b/src/h264bsd_storage.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_88a711d626c8030a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: H.264](https://ru.wikipedia.org/wiki/H.264) · [Репозиторий: h264bsd](https://github.com/oneam/h264bsd)

- [`video\nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L3047)

  Уничтожьте context гнезда и освободите связанную memory.

  **Форма вызова [`nestegg_destroy`](../../docs/core_catalog/bindings/video.lm2#L3047):**

  ```lm2
  video\nestegg\nestegg_destroy(input_context)
  ```

  **Реализация C:** [nestegg.c:2755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2755)

  Источник: [nestegg.h:231](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L231) · [nestegg.h:233](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_bf627c39be5dfc64).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_destroy](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L233)

- [`video\nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2704)

  Запросите продолжительность медиапотока в наносекундах.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_duration`](../../docs/core_catalog/bindings/video.lm2#L2704):**

  ```lm2
  video\nestegg\nestegg_duration(input_context input_duration)
  ```

  **Реализация C:** [nestegg.c:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2765)

  Источник: [nestegg.h:235](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L235) · [nestegg.h:240](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_bf4e76c6c116bd73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_duration](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L240)

- [`video\nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2821)

  Запросите начальное и конечное offset для определенного кластера.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_get_cue_point`](../../docs/core_catalog/bindings/video.lm2#L2821):**

  ```lm2
  video\nestegg\nestegg_get_cue_point(input_context input_cluster_num input_max_offset input_start_pos input_end_pos input_tstamp)
  ```

  **Реализация C:** [nestegg.c:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2803)

  Источник: [nestegg.h:258](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L258) · [nestegg.h:268](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_9d7e3bfa6b458193).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_get_cue_point](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L268)

- [`video\nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L3031)

  Запросите наличие подсказок.

  **Результат:** 0 В СМИ нет никаких намеков.
  1 В СМИ есть подсказки.

  **Форма вызова [`nestegg_has_cues`](../../docs/core_catalog/bindings/video.lm2#L3031):**

  ```lm2
  video\nestegg\nestegg_has_cues(input_context)
  ```

  **Реализация C:** [nestegg.c:3953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3953)

  Источник: [nestegg.h:548](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L548) · [nestegg.h:552](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_17acc50677033048).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_has_cues](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L552)

- [`video\nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2959)

  Инициализируйте context Nesteg. Во время инициализации анализатор будет считывать в stream обработки все элементы до тех пор, пока не будет достигнут первый блок мультимедиа. На этом этапе все метаданные трека обработаны.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_init`](../../docs/core_catalog/bindings/video.lm2#L2959):**

  ```lm2
  video\nestegg\nestegg_init(input_context input_io input_callback input_max_offset)
  ```

  **Реализация C:** [nestegg.c:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2675)

  Источник: [nestegg.h:220](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L220) · [nestegg.h:229](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e5ab1d9446f52ebb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_init](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L229)

- [`video\nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2483)

  Попробуйте определить, похож ли buffer на начало файла Mkv.

  **Результат:** 0 Этот файл не является файлом MKV.
  1 Файл имеет формат Mkv Mkv.

  **Форма вызова [`nestegg_sniff_mkv`](../../docs/core_catalog/bindings/video.lm2#L2483):**

  ```lm2
  video\nestegg\nestegg_sniff_mkv(input_buffer input_length)
  ```

  **Реализация C:** [nestegg.c:3981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3981)

  Источник: [nestegg.h:561](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L561) · [nestegg.h:566](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_66f52b7e9b1664f1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_sniff_mkv](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L566)

- [`video\nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2491)

  Попробуйте определить, похож ли buffer на начало файла WebM.

  **Результат:** 0 Этот файл не является файлом WebM.
  1 Это файл WebM.

  **Форма вызова [`nestegg_sniff_webm`](../../docs/core_catalog/bindings/video.lm2#L2491):**

  ```lm2
  video\nestegg\nestegg_sniff_webm(input_buffer input_length)
  ```

  **Реализация C:** [nestegg.c:3976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-3976)

  Источник: [nestegg.h:554](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L554) · [nestegg.h:559](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_10edd758cdb5fa82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_sniff_webm](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L559)

  <a id="scenario-more_systems_webm_signature"></a>
  **Отличить WebM по заголовку EBML**

  EBML хранит поля с идентификатором и длиной; поле DocType сообщает тип контейнера. Передадим минимальный заголовок с DocType=webm.

  ```lm3
  include: "../bindings/video.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsWebmSignature:
      return: int
      run:
          []uchar: header [0x1a 0x45 0xdf 0xa3 0x87 0x42 0x82 0x84 119 101 98 109]
          Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 12) = 1)
          Standard\assert(video\nestegg\nestegg_sniff_mkv(@header[0] 12) = 0)
          Standard\assert(video\nestegg\nestegg_sniff_webm(@header[0] 4) = 0)
          Standard\puts("EBML DocType: WebM accepted, Matroska rejected")
          return: 0
  ```

  Проверка WebM принимает заголовок, проверка Matroska его не принимает. Обрезанный до четырёх байтов ввод также не распознаётся как WebM.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webm_signature.lm3&lang=ru&ref=main#line-1)

- [`video\nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2731)

  Запросите масштаб tstamp медиапотока в наносекундах.

  **Результат:** 0 Успех.
  Ошибка -1.

  **Форма вызова [`nestegg_tstamp_scale`](../../docs/core_catalog/bindings/video.lm2#L2731):**

  ```lm2
  video\nestegg\nestegg_tstamp_scale(input_context input_scale)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. timestamp, представленные negtegg, масштабируются на это значение перед представлением вызывающему объекту.

  </details>

  **Реализация C:** [nestegg.c:2787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnestegg%2Fsrc%2Fnestegg.c&lang=ru#line-2787)

  Источник: [nestegg.h:242](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L242) · [nestegg.h:249](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_e8192bcbe59db5ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebM](https://ru.wikipedia.org/wiki/WebM) · [Репозиторий: nestegg: nestegg_tstamp_scale](https://github.com/kinetiknz/nestegg/blob/767aab25013acefbdcc6d68a2a7a2c9081303e3f/include/nestegg/nestegg.h#L249)

<a id="example-capi_456860c95259f83f"></a>
### Пример на LMX · `H264E_sizeof`

В параметрах кодировщика H.264 зададим ширину 15 и высоту 16, включим `const_input_flag` и выберем один слой. Подготовим два поля для размеров памяти.

```lm2
OddFrameWidth:
    @video\minih264\const_H264E_create_param_t: options
    @int: stateSize
    @int: scratchSize
    return: int
    run:
        return: video\minih264\H264E_sizeof(options stateSize scratchSize)
```

Код 5 указывает на нечётную ширину. Размеры ещё не рассчитаны. Повторим запрос с чётной шириной до выделения памяти.

[`H264E_sizeof`](../../docs/core_catalog/bindings/help/media_minih264.ru.md#method-capi_456860c95259f83f) · [Исходные данные](../../docs/core_catalog/bindings/media_minih264.help.lm2#L60) · [Проверка вызова](../../docs/core_catalog/bindings/media_minih264.help.lm2#L87)

**Практические примеры**

- [Закодировать ключевой кадр H.264](../../docs/core_catalog/bindings/help/media_minih264.ru.md#scenario-more_systems_h264_key_frame)

<a id="example-capi_d95083c99fbd0633"></a>
### Пример на LMX · `h264bsdCountLeadingZeros`

Прочитаем восьмибитное кодовое слово `00000001`. В функцию передадим его значение 1 и длину 8, чтобы сохранить информацию о старших нулях.

```lm2
LeadingZeros:
    return: video\h264bsd\u32
    run:
        video\h264bsd\u32: word 1
        video\h264bsd\u32: bitCount 8
        return: video\h264bsd\h264bsdCountLeadingZeros(word bitCount)
```

До первой единицы расположены семь нулей. Та же единица в четырёхбитном слове дала бы три нуля.

[`h264bsdCountLeadingZeros`](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#method-capi_d95083c99fbd0633) · [Исходные данные](../../docs/core_catalog/bindings/media_h264bsd.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/media_h264bsd.help.lm2#L67)

**Практические примеры**

- [Прочитать три числа из битового потока H.264](../../docs/core_catalog/bindings/help/media_h264bsd.ru.md#scenario-more_systems_h264_golomb)

<a id="example-capi_10edd758cdb5fa82"></a>
### Пример на LMX · `nestegg_sniff_webm`

Проверим, могут ли четыре нулевых байта начинать запись WebM.

```lm2
DetectWebm:
    const_uchar_ptr: header
    return: int
    run:
        size_t: length 4
        return: video\nestegg\nestegg_sniff_webm(header length)
```

Результат 0 означает отсутствие обязательного заголовка EBML, с которого начинается файл WebM.

[`nestegg_sniff_webm`](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#method-capi_10edd758cdb5fa82) · [Исходные данные](../../docs/core_catalog/bindings/media_nestegg.help.lm2#L51) · [Проверка вызова](../../docs/core_catalog/bindings/media_nestegg.help.lm2#L65)

**Практические примеры**

- [Отличить WebM по заголовку EBML](../../docs/core_catalog/bindings/help/media_nestegg.ru.md#scenario-more_systems_webm_signature)
