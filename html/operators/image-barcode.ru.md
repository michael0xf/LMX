# Штрихкоды

Штрихкоды — библиотека libdmtx.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\barcode`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libdmtx | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L31) | Кодирование и декодирование Data Matrix и вспомогательные операции двумерной геометрии. |

## Содержание

- [Создание кода](#purpose-encoding)
- [Распознавание кода](#purpose-decoding)
- [Данные и результат распознавания](#purpose-results)
- [Изображения, параметры и ресурсы](#purpose-configuration)

<a id="purpose-encoding"></a>
## Создание кода

Создание Data Matrix начинается с контекста кодера и входных байтов. Параметры задают форму и размер символа; результат хранится в изображении, связанном с контекстом.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `enc`, `dec`, `img`, `reg` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `pxl`, `width`, `height`, `pack`, `bitsPerChannel`, `channelStart`, `totalBytes` | Пиксельная память, размеры и раскладка каналов; totalBytes ограничивает доступный массив. |
| `s`, `n` | Входные байты сообщения и их количество при кодировании. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `scale`, `sizeIdx`, `symbolFormat`, `bReaderProgramming`, `headerBytes`, `style` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

- [`image\barcode\dmtxDecodeCreate`](../../docs/core_catalog/bindings/image.lm2#L798)

  dmtxdecode.c

  **Результат:** Инициализированная структура DmtxDecode

  **Форма вызова [`dmtxDecodeCreate`](../../docs/core_catalog/bindings/image.lm2#L798):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeCreate(input_img input_scale)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать структуру декодирования со значениями по умолчанию

  </details>

  **Реализация C:** [dmtxdecode.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-28)

  Источник: [dmtxdecode.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-19) · [dmtx.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-570) · [Адаптер LMX: image.lm2:789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-789)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a7225e271e8875c8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:571 (libdmtx: dmtxDecodeCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-571) · [Адаптер LMX: image.lm2:789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-789)

- [`image\barcode\dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/image.lm2#L695)

  **Форма вызова [`dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/image.lm2#L695):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeCreateDiagnostic(input_dec input_totalBytes input_headerBytes input_style)
  ```

  **Реализация C:** [dmtxdecode.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-492)

  Источник: [dmtx.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-580) · [Адаптер LMX: image.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-684) · [dmtx.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-580) · [Адаптер LMX: image.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-684)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_237c9a7a3cd8cfe4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:580 (libdmtx: dmtxDecodeCreateDiagnostic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-580) · [Адаптер LMX: image.lm2:684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-684)

- [`image\barcode\dmtxDecodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L548)

  Установить свойство поведения декодирования

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова [`dmtxDecodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L548):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeSetProp(input_dec input_prop input_value)
  ```

  **Реализация C:** [dmtxdecode.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-96)

  Источник: [dmtxdecode.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-88) · [dmtx.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-573) · [Адаптер LMX: image.lm2:538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-538)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_4f66f7892ad1395e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:573 (libdmtx: dmtxDecodeSetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-573) · [Адаптер LMX: image.lm2:538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-538)

- [`image\barcode\dmtxEncodeCreate`](../../docs/core_catalog/bindings/image.lm2#L1084)

  dmtxencode.c

  **Результат:** Инициализированная структура DmtxEncode

  **Форма вызова [`dmtxEncodeCreate`](../../docs/core_catalog/bindings/image.lm2#L1084):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeCreate()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать структуру кодирования со значениями по умолчанию

  </details>

  **Реализация C:** [dmtxencode.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-29)

  Источник: [dmtxencode.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-24) · [dmtx.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-558) · [Адаптер LMX: image.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1077)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_45263ec6cfa2e18e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:559 (libdmtx: dmtxEncodeCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:1077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1077)

- [`image\barcode\dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/image.lm2#L756)

  **Форма вызова [`dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/image.lm2#L756):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDataMatrix(input_enc input_n input_s input_bReaderProgramming)
  ```

  Источник: [dmtx.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-745) · [dmtx.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-745)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_15a8f4fbedf8fb5c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:564 (libdmtx: dmtxEncodeDataMatrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-745)

  <a id="scenario-more_data_dmtx_roundtrip"></a>
  **Восстановить данные из штрихкода Data Matrix**

  Закодируем строку box-42 в двумерный штрихкод Data Matrix, затем найдём его область в созданном изображении. Поиск получает ограничение времени две секунды.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/knowledge_extra_libdmtx.lm2"

  DmtxRoundtrip:
      return: int
      run:
          []char: input := "box-42\0"
          @image\barcode\libdmtx\DmtxEncode: encoder := image\barcode\dmtxEncodeCreate()
          Standard\assert(encoder != 0)
          Standard\assert(image\barcode\dmtxEncodeDataMatrix(encoder, 6, (cast: (@uchar) @input[0]), DmtxNative\DmtxFalse()) = DmtxNative\DmtxPass())
          @image\barcode\libdmtx\DmtxDecode: decoder := image\barcode\dmtxDecodeCreate(encoder\image, 1)
          Standard\assert(decoder != 0)
          image\barcode\libdmtx\DmtxTime: limit := image\barcode\dmtxTimeAdd(image\barcode\dmtxTimeNow(), 2000)
          @image\barcode\libdmtx\DmtxRegion: region := image\barcode\dmtxRegionFindNext(decoder, @limit)
          Standard\assert(region != 0)
          @image\barcode\libdmtx\DmtxMessage: message := image\barcode\dmtxDecodeMatrixRegion(decoder, region, DmtxNative\DmtxUndefined())
          Standard\assert(message != 0 && message\outputIdx = 6 && Standard\memcmp(message\output, @input[0], 6) = 0)
          Standard\assert(image\barcode\dmtxMessageDestroy(@message) = DmtxNative\DmtxPass())
          Standard\assert(image\barcode\dmtxRegionDestroy(@region) = DmtxNative\DmtxPass())
          Standard\assert(image\barcode\dmtxDecodeDestroy(@decoder) = DmtxNative\DmtxPass())
          Standard\assert(image\barcode\dmtxEncodeDestroy(@encoder) = DmtxNative\DmtxPass())
          Standard\puts("Data Matrix: box-42")
          return: 0
  ```

  Декодирование возвращает ровно шесть исходных байтов. Сообщение, область и декодер освобождаем до кодировщика, которому принадлежит изображение.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dmtx_roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dmtx_roundtrip.lm3&lang=ru&ref=main#line-1)

- [`image\barcode\dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/image.lm2#L740)

  Преобразование сообщения в изображение мозаики данных

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова [`dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/image.lm2#L740):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDataMosaic(input_enc input_n input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1) подсчитайте, сколько кодовых слов потребуется для кодирования всего этого 2) возьмите максимальное количество N количества кодовых слов, разделенное на 3
  3) , используя минимальный размер символа, который может вместить N кодовых слов:
  4) создайте несколько штрих-кодов с итерациями увеличения количества входных кодовых слов, пока не зайдете слишком далеко. 5) если кодовые слова остаются после заполнения штрих-кодов R, G и B, вернитесь к 3 и попробуйте использовать следующий больший размер 6) возьмите 3 разные созданные вами изображения и запишите новый штрих-код

  </details>

  **Реализация C:** [dmtxencode.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-282)

  Источник: [dmtxencode.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-263) · [dmtx.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-568) · [Адаптер LMX: image.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-729)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_01b5a759f523a2c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:568 (libdmtx: dmtxEncodeDataMosaic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-568) · [Адаптер LMX: image.lm2:729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-729)

- [`image\barcode\dmtxEncodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1186)

  Деинициализация структуры кодирования

  **Результат:** void

  **Форма вызова [`dmtxEncodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1186):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeDestroy(input_enc)
  ```

  **Реализация C:** [dmtxencode.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-67)

  Источник: [dmtxencode.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-61) · [dmtx.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1179)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_4aa440bacc989740).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:560 (libdmtx: dmtxEncodeDestroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1179)

- [`image\barcode\dmtxEncodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L709)

  Получить свойство поведения кодирования

  **Результат:** ценность

  **Форма вызова [`dmtxEncodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L709):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeGetProp(input_enc input_prop)
  ```

  <a id="worked-capi_95e595b61076b3d5"></a>
  **Пример на LMX · `dmtxEncodeGetProp`**

  Сверим ответ `dmtxEncodeGetProp` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image\barcode\libdmtx\dmtxEncodeGetProp(enc prop)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [dmtxencode.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-144)

  Источник: [dmtxencode.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-137) · [dmtx.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-562) · [Адаптер LMX: image.lm2:700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-700)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_95e595b61076b3d5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:562 (libdmtx: dmtxEncodeGetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-562) · [Адаптер LMX: image.lm2:700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-700)

- [`image\barcode\dmtxEncodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L724)

  Установить свойство поведения кодирования

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова [`dmtxEncodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L724):**

  ```lm2
  image\barcode\libdmtx\dmtxEncodeSetProp(input_enc input_prop input_value)
  ```

  **Реализация C:** [dmtxencode.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-96)

  Источник: [dmtxencode.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxencode.c&lang=ru#line-88) · [dmtx.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-714)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_488b76f6bd9ac52d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:561 (libdmtx: dmtxEncodeSetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-714)

- [`image\barcode\dmtxImageCreate`](../../docs/core_catalog/bindings/image.lm2#L1056)

  dmtximage.c

  **Результат:** XXX

  **Форма вызова [`dmtxImageCreate`](../../docs/core_catalog/bindings/image.lm2#L1056):**

  ```lm2
  image\barcode\libdmtx\dmtxImageCreate(input_pxl input_width input_height input_pack)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  XXX

  </details>

  **Реализация C:** [dmtximage.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-63)

  Источник: [dmtximage.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-57) · [dmtx.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-596) · [Адаптер LMX: image.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1045)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_947bfe090bc035c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:597 (libdmtx: dmtxImageCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-597) · [Адаптер LMX: image.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1045)

- [`image\barcode\dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/image.lm2#L839)

  Возвращает offset пикселей для изображения

  **Результат:** offset пикселей в byte

  **Форма вызова [`dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/image.lm2#L839):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetByteOffset(input_img input_x input_y)
  ```

  **Реализация C:** [dmtximage.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-255)

  Источник: [dmtximage.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-247) · [dmtx.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-602) · [Адаптер LMX: image.lm2:829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-829)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a5d2a99909236144).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:602 (libdmtx: dmtxImageGetByteOffset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-602) · [Адаптер LMX: image.lm2:829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-829)

- [`image\barcode\dmtxImageSetChannel`](../../docs/core_catalog/bindings/image.lm2#L811)

  **Форма вызова [`dmtxImageSetChannel`](../../docs/core_catalog/bindings/image.lm2#L811):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetChannel(input_img input_channelStart input_bitsPerChannel)
  ```

  **Реализация C:** [dmtximage.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-168)

  Источник: [dmtx.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-803) · [dmtx.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-803)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_9bc446ebcad97666).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:599 (libdmtx: dmtxImageSetChannel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-803)

- [`image\barcode\dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L870)

  **Форма вызова [`dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L870):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetPixelValue(input_img input_x input_y input_channel input_value)
  ```

  **Реализация C:** [dmtximage.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-319)

  Источник: [dmtx.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-604) · [Адаптер LMX: image.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-860) · [dmtx.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-604) · [Адаптер LMX: image.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-860)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_f573d7f515c0e254).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:604 (libdmtx: dmtxImageSetPixelValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-604) · [Адаптер LMX: image.lm2:860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-860)

- [`image\barcode\dmtxImageSetProp`](../../docs/core_catalog/bindings/image.lm2#L825)

  Установить свойство изображения

  **Результат:** ширина изображения

  **Форма вызова [`dmtxImageSetProp`](../../docs/core_catalog/bindings/image.lm2#L825):**

  ```lm2
  image\barcode\libdmtx\dmtxImageSetProp(input_img input_prop input_value)
  ```

  **Реализация C:** [dmtximage.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-190)

  Источник: [dmtximage.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-184) · [dmtx.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-600) · [Адаптер LMX: image.lm2:815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-815)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_4ca0dafc5897e3fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:600 (libdmtx: dmtxImageSetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-600) · [Адаптер LMX: image.lm2:815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-815)

- [`image\barcode\dmtxMessageCreate`](../../docs/core_catalog/bindings/image.lm2#L308)

  dmtxmessage.c

  **Результат:** Адрес выделенной memory

  **Форма вызова [`dmtxMessageCreate`](../../docs/core_catalog/bindings/image.lm2#L308):**

  ```lm2
  image\barcode\libdmtx\dmtxMessageCreate(input_sizeIdx input_symbolFormat)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделить memory для сообщения

  </details>

  **Реализация C:** [dmtxmessage.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-24)

  Источник: [dmtxmessage.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-17) · [dmtx.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-592) · [Адаптер LMX: image.lm2:300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-300)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_c93e7f2e99869a44).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:593 (libdmtx: dmtxMessageCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-593) · [Адаптер LMX: image.lm2:300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-300)

- [`image\barcode\dmtxRegionCreate`](../../docs/core_catalog/bindings/image.lm2#L1126)

  dmtxregion.c

  **Результат:** Инициализированная структура DmtxRegion

  **Форма вызова [`dmtxRegionCreate`](../../docs/core_catalog/bindings/image.lm2#L1126):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionCreate(input_reg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создать копию существующей структуры региона

  </details>

  **Реализация C:** [dmtxregion.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-26)

  Источник: [dmtxregion.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-20) · [dmtx.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-582) · [Адаптер LMX: image.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1119)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d4855e518f2adc86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:583 (libdmtx: dmtxRegionCreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-583) · [Адаптер LMX: image.lm2:1119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1119)

<a id="purpose-decoding"></a>
## Распознавание кода

Распознавание ищет область кода на изображении, определяет её геометрию и декодирует данные. Изображение должно сохраняться на всё время работы декодера и найденных областей.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `dec`, `reg`, `msg` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `sizeIdx`, `fix` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

- [`image\barcode\dmtxDecodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1174)

  Деинициализация структуры декодирования

  **Результат:** void

  **Форма вызова [`dmtxDecodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L1174):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeDestroy(input_dec)
  ```

  **Реализация C:** [dmtxdecode.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-73)

  Источник: [dmtxdecode.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-67) · [dmtx.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-572) · [Адаптер LMX: image.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1167)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d1c1dbd849b3b6ff).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:572 (libdmtx: dmtxDecodeDestroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-572) · [Адаптер LMX: image.lm2:1167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1167)

- [`image\barcode\dmtxDecodeGetCache`](../../docs/core_catalog/bindings/image.lm2#L576)

  Возвращает ххх

  **Результат:** Масштабированное offset пикселей

  **Форма вызова [`dmtxDecodeGetCache`](../../docs/core_catalog/bindings/image.lm2#L576):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetCache(input_dec input_x input_y)
  ```

  **Реализация C:** [dmtxdecode.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-205)

  Источник: [dmtxdecode.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-197) · [dmtx.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-566)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_34ad71dea0863802).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:575 (libdmtx: dmtxDecodeGetCache)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-575) · [Адаптер LMX: image.lm2:566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-566)

- [`image\barcode\dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L592)

  **Форма вызова [`dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L592):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetPixelValue(input_dec input_x input_y input_channel input_value)
  ```

  **Реализация C:** [dmtxdecode.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-228)

  Источник: [dmtx.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-581) · [dmtx.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-581)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_68c8e11bf2195c81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:576 (libdmtx: dmtxDecodeGetPixelValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-581)

- [`image\barcode\dmtxDecodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L533)

  Получить свойство поведения декодирования

  **Результат:** ценность

  **Форма вызова [`dmtxDecodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L533):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeGetProp(input_dec input_prop)
  ```

  <a id="worked-capi_13f85e5700306751"></a>
  **Пример на LMX · `dmtxDecodeGetProp`**

  Сверим ответ `dmtxDecodeGetProp` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image\barcode\libdmtx\dmtxDecodeGetProp(dec prop)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [dmtxdecode.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-159)

  Источник: [dmtxdecode.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-152) · [dmtx.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-574) · [Адаптер LMX: image.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-524)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_13f85e5700306751).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:574 (libdmtx: dmtxDecodeGetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-574) · [Адаптер LMX: image.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-524)

- [`image\barcode\dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/image.lm2#L638)

  Преобразование подходящей области Data Matrix в декодированное сообщение.

  **Результат:** Раскодированное сообщение

  **Форма вызова [`dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/image.lm2#L638):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeMatrixRegion(input_dec input_reg input_fix)
  ```

  **Реализация C:** [dmtxdecode.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-331)

  Источник: [dmtxdecode.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-323) · [dmtx.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-577) · [Адаптер LMX: image.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-626)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_eda68b000bd64755).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:577 (libdmtx: dmtxDecodeMatrixRegion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-577) · [Адаптер LMX: image.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-626)

- [`image\barcode\dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/image.lm2#L648)

  Преобразование подходящей области мозаики данных в декодированное сообщение.

  **Результат:** Раскодированное сообщение

  **Форма вызова [`dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/image.lm2#L648):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodeMosaicRegion(input_dec input_reg input_fix)
  ```

  **Реализация C:** [dmtxdecode.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-428)

  Источник: [dmtxdecode.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-420) · [dmtx.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-626)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_1773d0f0bb1828b5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:579 (libdmtx: dmtxDecodeMosaicRegion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-579) · [Адаптер LMX: image.lm2:626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-626)

- [`image\barcode\dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/image.lm2#L442)

  Удалена часть function dmtxDecodeMatrixRegion для анализа собственного array.

  **Результат:** Декодированное сообщение (pointer msg) или NULL в случае сбоя.

  **Форма вызова [`dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/image.lm2#L442):**

  ```lm2
  image\barcode\libdmtx\dmtxDecodePopulatedArray(input_sizeIdx input_msg input_fix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Вам следует повторно воздействовать на сообщение с результатом этого вызова, поскольку результат NULL означает, что сообщение освобождается и больше не должно использоваться.
  пример: сообщение = dmtxDecodePopulatedArray (sizeidx, сообщение, исправление);

  </details>

  **Реализация C:** [dmtxdecode.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-382)

  Источник: [dmtxdecode.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxdecode.c&lang=ru#line-371) · [dmtx.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-578) · [Адаптер LMX: image.lm2:430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-430)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_50075891edf00b90).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:578 (libdmtx: dmtxDecodePopulatedArray)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-578) · [Адаптер LMX: image.lm2:430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-430)

- [`image\barcode\dmtxRegionScanPixel`](../../docs/core_catalog/bindings/image.lm2#L562)

  Сканируйте отдельный пиксель на наличие края штрих-кода

  **Результат:** Обнаруженный регион (если есть)

  **Форма вызова [`dmtxRegionScanPixel`](../../docs/core_catalog/bindings/image.lm2#L562):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionScanPixel(input_dec input_x input_y)
  ```

  **Реализация C:** [dmtxregion.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-147)

  Источник: [dmtxregion.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-140) · [dmtx.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-552)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a9b465d6566b0973).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:587 (libdmtx: dmtxRegionScanPixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-587) · [Адаптер LMX: image.lm2:552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-552)

<a id="purpose-results"></a>
## Данные и результат распознавания

Сообщение содержит декодированные байты, а область — положение и геометрию найденного символа. Читайте результат до освобождения соответствующего объекта.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `sizeIdx`, `attribute`, `blockIdx` | Размер символа, запрашиваемый атрибут и номер блока данных. |
| `mapping`, `row`, `col`, `rows`, `cols` | Карта модулей символа, координаты модуля и размеры карты. |

- [`image\barcode\dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/image.lm2#L296)

  Получить размер данных для определенного размера символа и номера блока

  **Результат:** Значение атрибута

  **Форма вызова [`dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/image.lm2#L296):**

  ```lm2
  image\barcode\libdmtx\dmtxGetBlockDataSize(input_sizeIdx input_blockIdx)
  ```

  <a id="worked-capi_1ae0e69ff7a5d2c0"></a>
  **Пример на LMX · `dmtxGetBlockDataSize`**

  Сравним результат `dmtxGetBlockDataSize` с порогом 16, включая саму границу.

  ```lm2
  int:
      measured := image\barcode\libdmtx\dmtxGetBlockDataSize(sizeIdx blockIdx)
      atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [dmtxsymbol.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-148)

  Источник: [dmtxsymbol.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-141) · [dmtx.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-644) · [Адаптер LMX: image.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-288)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_1ae0e69ff7a5d2c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:644 (libdmtx: dmtxGetBlockDataSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-644) · [Адаптер LMX: image.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-288)

- [`image\barcode\dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/image.lm2#L272)

  Получить свойство на основе размера символа

  **Результат:** Значение атрибута

  **Форма вызова [`dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/image.lm2#L272):**

  ```lm2
  image\barcode\libdmtx\dmtxGetSymbolAttribute(input_attribute input_sizeIdx)
  ```

  **Реализация C:** [dmtxsymbol.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-47)

  Источник: [dmtxsymbol.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-40) · [dmtx.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-643) · [Адаптер LMX: image.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-264)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_331e3a548b20198f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:643 (libdmtx: dmtxGetSymbolAttribute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-643) · [Адаптер LMX: image.lm2:264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-264)

- [`image\barcode\dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/image.lm2#L901)

  dmtxsymbol.c

  **Форма вызова [`dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/image.lm2#L901):**

  ```lm2
  image\barcode\libdmtx\dmtxSymbolModuleStatus(input_mapping input_sizeIdx input_row input_col)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получает строку символа и столбец и возвращает статус. DmtxModuleOn / !DmtxModuleOn (DmtxModuleOff) DmtxModuleAssigned DmtxModuleVisited DmtxModuleData / !DmtxModuleData (DmtxModuleAlignment) строка и столбец выражаются в координатах символа, поэтому (0,0)  — пересечение "L"

  </details>

  **Реализация C:** [dmtxplacemod.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=ru#line-26)

  Источник: [dmtxplacemod.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxplacemod.c&lang=ru#line-17) · [dmtx.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-641) · [Адаптер LMX: image.lm2:891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-891)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_c04bec1efa55465d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:642 (libdmtx: dmtxSymbolModuleStatus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-642) · [Адаптер LMX: image.lm2:891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-891)

- [`image\barcode\getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/image.lm2#L284)

  Получить index символа из строк и столбцов

  **Результат:** Значение sizeIdx

  **Форма вызова [`getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/image.lm2#L284):**

  ```lm2
  image\barcode\libdmtx\getSizeIdxFromSymbolDimension(input_rows input_cols)
  ```

  **Реализация C:** [dmtxsymbol.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-26)

  Источник: [dmtxsymbol.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxsymbol.c&lang=ru#line-19) · [dmtx.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-645) · [Адаптер LMX: image.lm2:276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-276)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_b51ca44463021d88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:645 (libdmtx: getSizeIdxFromSymbolDimension)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-645) · [Адаптер LMX: image.lm2:276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-276)

<a id="purpose-configuration"></a>
## Изображения, параметры и ресурсы

Изображение задаётся памятью пикселей, размерами и порядком каналов. Геометрические помощники работают с векторами, лучами и матрицами, которые нужны при поиске и преобразовании области кода.

<a id="family-configuration-vectors"></a>
### Векторы и расстояния

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `v`, `v1`, `v2` | Вектор либо пара входных векторов. Нормализация изменяет переданный вектор. |
| `vOut` | Вектор назначения для арифметического результата. |
| `s` | Скалярный множитель вектора. |

- [`image\barcode\dmtxVector2Add`](../../docs/core_catalog/bindings/image.lm2#L1015)

  **Форма вызова [`dmtxVector2Add`](../../docs/core_catalog/bindings/image.lm2#L1015):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Add(input_vOut input_v1 input_v2)
  ```

  **Реализация C:** [dmtxvector2.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-35)

  Источник: [dmtx.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-610) · [Адаптер LMX: image.lm2:1007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007) · [dmtx.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-610) · [Адаптер LMX: image.lm2:1007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_452f2bfc5acdc409).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:610 (libdmtx: dmtxVector2Add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-610) · [Адаптер LMX: image.lm2:1007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007)

- [`image\barcode\dmtxVector2AddTo`](../../docs/core_catalog/bindings/image.lm2#L982)

  dmtxvector2.c

  **Форма вызова [`dmtxVector2AddTo`](../../docs/core_catalog/bindings/image.lm2#L982):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2AddTo(input_v1 input_v2)
  ```

  **Реализация C:** [dmtxvector2.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-22)

  Источник: [dmtx.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-608) · [Адаптер LMX: image.lm2:974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974) · [dmtx.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-609) · [Адаптер LMX: image.lm2:974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_91c7ef2a7ef6cfcf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:609 (libdmtx: dmtxVector2AddTo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-609) · [Адаптер LMX: image.lm2:974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974)

- [`image\barcode\dmtxVector2Cross`](../../docs/core_catalog/bindings/image.lm2#L1147)

  **Форма вызова [`dmtxVector2Cross`](../../docs/core_catalog/bindings/image.lm2#L1147):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Cross(input_v1 input_v2)
  ```

  **Реализация C:** [dmtxvector2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-97)

  Источник: [dmtx.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-615) · [Адаптер LMX: image.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141) · [dmtx.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-615) · [Адаптер LMX: image.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_c7c79190f6c24956).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:615 (libdmtx: dmtxVector2Cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-615) · [Адаптер LMX: image.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141)

- [`image\barcode\dmtxVector2Dot`](../../docs/core_catalog/bindings/image.lm2#L1153)

  **Форма вызова [`dmtxVector2Dot`](../../docs/core_catalog/bindings/image.lm2#L1153):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Dot(input_v1 input_v2)
  ```

  **Реализация C:** [dmtxvector2.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-126)

  Источник: [dmtx.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-617) · [Адаптер LMX: image.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141) · [dmtx.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-617) · [Адаптер LMX: image.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_0bf5c967c78049b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:617 (libdmtx: dmtxVector2Dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-617) · [Адаптер LMX: image.lm2:1141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1141)

- [`image\barcode\dmtxVector2Mag`](../../docs/core_catalog/bindings/image.lm2#L1162)

  **Форма вызова [`dmtxVector2Mag`](../../docs/core_catalog/bindings/image.lm2#L1162):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Mag(input_v)
  ```

  **Реализация C:** [dmtxvector2.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-136)

  Источник: [dmtx.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-618) · [Адаптер LMX: image.lm2:1157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1157) · [dmtx.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-618) · [Адаптер LMX: image.lm2:1157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1157)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_8ce0865f63ab68ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:618 (libdmtx: dmtxVector2Mag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-618) · [Адаптер LMX: image.lm2:1157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1157)

- [`image\barcode\dmtxVector2Norm`](../../docs/core_catalog/bindings/image.lm2#L1136)

  **Форма вызова [`dmtxVector2Norm`](../../docs/core_catalog/bindings/image.lm2#L1136):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Norm(input_v)
  ```

  <a id="worked-capi_9dba7c51be2d0216"></a>
  **Пример на LMX · `dmtxVector2Norm`**

  Вектор edge идёт вдоль стороны штрихкода и имеет координаты 3 и 4. Приведём его длину к единице.

  ```lm2
  double: original := image\barcode\libdmtx\dmtxVector2Norm(edge)
  int: usable := original > 0.0
  ```

  Функция вернёт прежнюю длину 5. В самом векторе останутся координаты 0,6 и 0,8.

  **Реализация C:** [dmtxvector2.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-107)

  Источник: [dmtx.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-616) · [Адаптер LMX: image.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1131) · [dmtx.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-616) · [Адаптер LMX: image.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1131)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_9dba7c51be2d0216).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:616 (libdmtx: dmtxVector2Norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-616) · [Адаптер LMX: image.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1131)

- [`image\barcode\dmtxVector2Scale`](../../docs/core_catalog/bindings/image.lm2#L1002)

  **Форма вызова [`dmtxVector2Scale`](../../docs/core_catalog/bindings/image.lm2#L1002):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Scale(input_vOut input_v input_s)
  ```

  **Реализация C:** [dmtxvector2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-85)

  Источник: [dmtx.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-614) · [Адаптер LMX: image.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-993) · [dmtx.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-614) · [Адаптер LMX: image.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-993)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_665ebd17ac428e67).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:614 (libdmtx: dmtxVector2Scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-614) · [Адаптер LMX: image.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-993)

- [`image\barcode\dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/image.lm2#L927)

  **Форма вызова [`dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/image.lm2#L927):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2ScaleBy(input_v input_s)
  ```

  **Реализация C:** [dmtxvector2.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-72)

  Источник: [dmtx.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-613) · [Адаптер LMX: image.lm2:920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-920) · [dmtx.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-613) · [Адаптер LMX: image.lm2:920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-920)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_11042d47fc00b341).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:613 (libdmtx: dmtxVector2ScaleBy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-613) · [Адаптер LMX: image.lm2:920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-920)

- [`image\barcode\dmtxVector2Sub`](../../docs/core_catalog/bindings/image.lm2#L1022)

  **Форма вызова [`dmtxVector2Sub`](../../docs/core_catalog/bindings/image.lm2#L1022):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2Sub(input_vOut input_v1 input_v2)
  ```

  **Реализация C:** [dmtxvector2.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-60)

  Источник: [dmtx.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-612) · [Адаптер LMX: image.lm2:1007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007) · [dmtx.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-612) · [Адаптер LMX: image.lm2:1007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_695b6186a4d543bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:612 (libdmtx: dmtxVector2Sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-612) · [Адаптер LMX: image.lm2:1007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1007)

- [`image\barcode\dmtxVector2SubFrom`](../../docs/core_catalog/bindings/image.lm2#L988)

  **Форма вызова [`dmtxVector2SubFrom`](../../docs/core_catalog/bindings/image.lm2#L988):**

  ```lm2
  image\barcode\libdmtx\dmtxVector2SubFrom(input_v1 input_v2)
  ```

  **Реализация C:** [dmtxvector2.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-47)

  Источник: [dmtx.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-611) · [Адаптер LMX: image.lm2:974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974) · [dmtx.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-611) · [Адаптер LMX: image.lm2:974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_f50f96545e23eaa0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:611 (libdmtx: dmtxVector2SubFrom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-611) · [Адаптер LMX: image.lm2:974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-974)

<a id="example-capi_8ce0865f63ab68ef"></a>
#### Пример на LMX · `dmtxVector2Mag`

На изображении конец ребра смещён от начала на 3 пикселя вправо и на 4 вниз. Зададим этот вектор двумя компонентами.

```lm2
EdgeLength:
    const: @image\barcode\libdmtx\DmtxVector2: edge
    return: double
    run:
        return: image\barcode\libdmtx\dmtxVector2Mag(edge)
```

Длина ребра равна 5 пикселям. При таком измерении учитываются оба направления смещения.

[`dmtxVector2Mag`](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_8ce0865f63ab68ef) · [Исходные данные](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lm2#L66)

**Практические примеры**

- [Восстановить данные из штрихкода Data Matrix](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#scenario-more_data_dmtx_roundtrip)

<a id="family-configuration-matrices"></a>
### Матрицы и преобразования

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `m`, `m0`, `m1`, `mOut` | Матрицы преобразований; mOut — место произведения, m — матрица, заполняемая операцией построения. |
| `v`, `vIn`, `vOut` | Входной и выходной векторы преобразования. |
| `angle` | Угол поворота в радианах. |
| `tx`, `ty`, `sx`, `sy`, `shx`, `shy`, `b0`, `b1`, `sz` | Перенос, масштаб, сдвиг и коэффициенты перспективного преобразования. |

- [`image\barcode\dmtxMatrix3Copy`](../../docs/core_catalog/bindings/image.lm2#L125)

  dmtxmatrix3.c

  **Результат:** void

  **Форма вызова [`dmtxMatrix3Copy`](../../docs/core_catalog/bindings/image.lm2#L125):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Copy(input_m0 input_m1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Копировать содержимое матрицы

  </details>

  **Реализация C:** [dmtxmatrix3.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-24)

  Источник: [dmtxmatrix3.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-17) · [dmtx.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-624) · [Адаптер LMX: image.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_c03cec2705390606).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:625 (libdmtx: dmtxMatrix3Copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-625) · [Адаптер LMX: image.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-118)

- [`image\barcode\dmtxMatrix3Identity`](../../docs/core_catalog/bindings/image.lm2#L156)

  Сгенерируйте матрицу преобразования идентичности

  **Результат:** void

  | 1  0  0 |
  m = | 0  1  0 |
  | 0  0  1 |

  Transform "m" (ничего не меняет)
  |\ (0,1)  x----o +--+ \ (0,1)  x----o
  |    |     |     \ |    |
  |    |     |     / |    |
  +----* +--+ / +----* (0,0)     (1,0)      |/     (0,0)     (1,0)

  **Форма вызова [`dmtxMatrix3Identity`](../../docs/core_catalog/bindings/image.lm2#L156):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Identity(input_m)
  ```

  **Реализация C:** [dmtxmatrix3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-49)

  Источник: [dmtxmatrix3.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-29) · [dmtx.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-626) · [Адаптер LMX: image.lm2:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_63649bda649e8012).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:626 (libdmtx: dmtxMatrix3Identity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-626) · [Адаптер LMX: image.lm2:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-149)

- [`image\barcode\dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/image.lm2#L379)

  Создать преобразование перекоса боковой линии

  **Результат:** void

  **Форма вызова [`dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/image.lm2#L379):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewSide(input_m input_b0 input_b1 input_sz)
  ```

  **Реализация C:** [dmtxmatrix3.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-232)

  Источник: [dmtxmatrix3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-223) · [dmtx.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-633) · [Адаптер LMX: image.lm2:369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_15ca52e08d9342b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:633 (libdmtx: dmtxMatrix3LineSkewSide)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-633) · [Адаптер LMX: image.lm2:369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

- [`image\barcode\dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/image.lm2#L389)

  Создать преобразование перекоса боковой линии (обратное)

  **Результат:** void

  **Форма вызова [`dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/image.lm2#L389):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewSideInv(input_m input_b0 input_b1 input_sz)
  ```

  **Реализация C:** [dmtxmatrix3.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-251)

  Источник: [dmtxmatrix3.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-242) · [dmtx.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-634) · [Адаптер LMX: image.lm2:369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_f0facdc64d9636b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:634 (libdmtx: dmtxMatrix3LineSkewSideInv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-634) · [Адаптер LMX: image.lm2:369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

- [`image\barcode\dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/image.lm2#L401)

  Создать преобразование перекоса верхней линии

  **Результат:** void

  | b1/b0 0 (b1-b0)/(sz*b0) |
  м = |   0 sz/b0 0        |
  |   0      0           1        |

  (sz,b1) o /|    Преобразование "m"
  / |
  /  |        +--+
  /   |        |  |
  (0,b0) x |        |  |
  |    |      +-+ +-+ (0,sz) +----+ \ / (0,sz) x----o
  |    |        \ / |    |
  |    |         \/ |    |
  +----+ +----+ (0,0)    (sz,0)                (0,0)    (sz,0)

  **Форма вызова [`dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/image.lm2#L401):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewTop(input_m input_b0 input_b1 input_sz)
  ```

  **Реализация C:** [dmtxmatrix3.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-194)

  Источник: [dmtxmatrix3.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-167) · [dmtx.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-631) · [Адаптер LMX: image.lm2:369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d513c255d4a820c9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:631 (libdmtx: dmtxMatrix3LineSkewTop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-631) · [Адаптер LMX: image.lm2:369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

- [`image\barcode\dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/image.lm2#L411)

  Создать преобразование перекоса верхней строки (обратное)

  **Результат:** void

  **Форма вызова [`dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/image.lm2#L411):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3LineSkewTopInv(input_m input_b0 input_b1 input_sz)
  ```

  **Реализация C:** [dmtxmatrix3.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-213)

  Источник: [dmtxmatrix3.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-204) · [dmtx.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-632) · [Адаптер LMX: image.lm2:369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_dfe68026b2ed4295).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:632 (libdmtx: dmtxMatrix3LineSkewTopInv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-632) · [Адаптер LMX: image.lm2:369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-369)

- [`image\barcode\dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/image.lm2#L145)

  Умножьте две матрицы, чтобы создать третью

  **Результат:** void

  **Форма вызова [`dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/image.lm2#L145):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Multiply(input_mOut input_m0 input_m1)
  ```

  **Реализация C:** [dmtxmatrix3.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-269)

  Источник: [dmtxmatrix3.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-261) · [dmtx.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-635) · [Адаптер LMX: image.lm2:137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-137)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_3af9503dcb229e93).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:635 (libdmtx: dmtxMatrix3Multiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-635) · [Адаптер LMX: image.lm2:137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-137)

- [`image\barcode\dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L133)

  Умножьте две матрицы на месте

  **Результат:** void

  **Форма вызова [`dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L133):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3MultiplyBy(input_m0 input_m1)
  ```

  **Реализация C:** [dmtxmatrix3.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-292)

  Источник: [dmtxmatrix3.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-285) · [dmtx.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-636) · [Адаптер LMX: image.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_ee11bca1f4f5cc1b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:636 (libdmtx: dmtxMatrix3MultiplyBy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-636) · [Адаптер LMX: image.lm2:118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-118)

- [`image\barcode\dmtxMatrix3Print`](../../docs/core_catalog/bindings/image.lm2#L163)

  Распечатать содержимое матрицы в STDOUT

  **Результат:** void

  **Форма вызова [`dmtxMatrix3Print`](../../docs/core_catalog/bindings/image.lm2#L163):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Print(input_m)
  ```

  <a id="worked-capi_a127f70923637aac"></a>
  **Пример на LMX · `dmtxMatrix3Print`**

  Посчитаем вызовы `dmtxMatrix3Print` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\barcode\libdmtx\dmtxMatrix3Print(m)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [dmtxmatrix3.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-349)

  Источник: [dmtxmatrix3.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-343) · [dmtx.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-639) · [Адаптер LMX: image.lm2:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a127f70923637aac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:639 (libdmtx: dmtxMatrix3Print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-639) · [Адаптер LMX: image.lm2:149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-149)

- [`image\barcode\dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/image.lm2#L322)

  Создать преобразование поворота

  **Результат:** void

  |  потому что(а) грех(а) 0 |
  м = | -sin(a) cos(a) 0 |
  |  0       0       1 |
  o Преобразование "m" / ` ___ / ` (0,1)  x----o |/ \ x * (cos(a),sin(a))
  |    |      '-- |       ` /
  |    |        ___/ ` / a +----* `+ - - - - - - (0,0)     (1,0)                     (0,0)

  **Форма вызова [`dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/image.lm2#L322):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Rotate(input_m input_angle)
  ```

  **Реализация C:** [dmtxmatrix3.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-105)

  Источник: [dmtxmatrix3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-85) · [dmtx.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-628) · [Адаптер LMX: image.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_75bcf077e25771d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:628 (libdmtx: dmtxMatrix3Rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-628) · [Адаптер LMX: image.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-313)

- [`image\barcode\dmtxMatrix3Scale`](../../docs/core_catalog/bindings/image.lm2#L350)

  Сгенерируйте матрицу преобразования масштаба

  **Результат:** void

  | сх 0  0 |
  m = | 0 sy 0 |
  | 0  0  1 |

  Transform "m"
  _____     (0,sy) x-------o (sx,sy) \ |             |       |
  (0,1)  x----o / | (0,1)  +----+  |
  |    |      /  /\| | | |
  |    |      \ / |    |  |
  +----* ` +----+--* (0,0)     (1,0)                (0,0)            (sx,0)

  **Форма вызова [`dmtxMatrix3Scale`](../../docs/core_catalog/bindings/image.lm2#L350):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Scale(input_m input_sx input_sy)
  ```

  **Реализация C:** [dmtxmatrix3.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-141)

  Источник: [dmtxmatrix3.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-119) · [dmtx.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-629) · [Адаптер LMX: image.lm2:340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-340)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_43c2b81dd4cc312e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:629 (libdmtx: dmtxMatrix3Scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-629) · [Адаптер LMX: image.lm2:340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-340)

- [`image\barcode\dmtxMatrix3Shear`](../../docs/core_catalog/bindings/image.lm2#L336)

  Сгенерируйте матрицу преобразования сдвига

  **Результат:** void

  | 0    застенчивый 0 |
  м = | шх 0    0 |
  | 0    0    1 |

  **Форма вызова [`dmtxMatrix3Shear`](../../docs/core_catalog/bindings/image.lm2#L336):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Shear(input_m input_shx input_shy)
  ```

  **Реализация C:** [dmtxmatrix3.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-160)

  Источник: [dmtxmatrix3.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-148) · [dmtx.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-630) · [Адаптер LMX: image.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_68ed74521f21ea13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:630 (libdmtx: dmtxMatrix3Shear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-630) · [Адаптер LMX: image.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-327)

- [`image\barcode\dmtxMatrix3Translate`](../../docs/core_catalog/bindings/image.lm2#L364)

  Сгенерируйте матрицу преобразования перевода

  **Результат:** void

  | 1  0  0 |
  m = | 0  1  0 |
  | tx ty 1 |

  Преобразование "m"
  _____    (tx,1+ty) x----o (1+tx,1+ty) \ |               |    |
  (0,1)  x----o / | (0,1)  +-|--+ |
  |    |      /  /\| | +----* (1+tx,ty)
  |    |      \ / |    |
  +----* ` +----+ (0,0)     (1,0)                (0,0)     (1,0)

  **Форма вызова [`dmtxMatrix3Translate`](../../docs/core_catalog/bindings/image.lm2#L364):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3Translate(input_m input_tx input_ty)
  ```

  **Реализация C:** [dmtxmatrix3.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-78)

  Источник: [dmtxmatrix3.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-57) · [dmtx.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-627) · [Адаптер LMX: image.lm2:354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-354)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_36d1c3c63166b090).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:627 (libdmtx: dmtxMatrix3Translate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-627) · [Адаптер LMX: image.lm2:354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-354)

- [`image\barcode\dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/image.lm2#L942)

  Умножьте вектор и матрицу

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова [`dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/image.lm2#L942):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3VMultiply(input_vOut input_vIn input_m)
  ```

  **Реализация C:** [dmtxmatrix3.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-308)

  Источник: [dmtxmatrix3.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-300) · [dmtx.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-637) · [Адаптер LMX: image.lm2:932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-932)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_74bde690f89d3b5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:637 (libdmtx: dmtxMatrix3VMultiply)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-637) · [Адаптер LMX: image.lm2:932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-932)

- [`image\barcode\dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L915)

  Умножьте вектор и матрицу на месте

  **Результат:** DmtxPass | DmtxFail

  **Форма вызова [`dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L915):**

  ```lm2
  image\barcode\libdmtx\dmtxMatrix3VMultiplyBy(input_v input_m)
  ```

  **Реализация C:** [dmtxmatrix3.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-332)

  Источник: [dmtxmatrix3.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmatrix3.c&lang=ru#line-325) · [dmtx.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-638) · [Адаптер LMX: image.lm2:906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-906)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_f8603487c9610a5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:638 (libdmtx: dmtxMatrix3VMultiplyBy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-638) · [Адаптер LMX: image.lm2:906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-906)

<a id="family-configuration-time"></a>
### Ограничение времени поиска

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `t`, `msec` | Исходный момент и добавляемое число миллисекунд. |
| `timeout` | Предельный момент завершения поиска. |

- [`image\barcode\dmtxTimeAdd`](../../docs/core_catalog/bindings/image.lm2#L425)

  Добавьте миллисекунды ко времени t

  **Результат:** Скорректированное время

  **Форма вызова [`dmtxTimeAdd`](../../docs/core_catalog/bindings/image.lm2#L425):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeAdd(input_t input_msec)
  ```

  **Реализация C:** [dmtxtime.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-109)

  Источник: [dmtxtime.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-102) · [dmtx.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-555) · [Адаптер LMX: image.lm2:416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-416)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_47222952ff8675e3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:555 (libdmtx: dmtxTimeAdd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-555) · [Адаптер LMX: image.lm2:416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-416)

- [`image\barcode\dmtxTimeExceeded`](../../docs/core_catalog/bindings/image.lm2#L247)

  Определить, превышен ли полученный timeout

  **Результат:** 1 (правда) | 0 (ложь)

  **Форма вызова [`dmtxTimeExceeded`](../../docs/core_catalog/bindings/image.lm2#L247):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeExceeded(input_timeout)
  ```

  <a id="worked-capi_349fde8f40c73756"></a>
  **Пример на LMX · `dmtxTimeExceeded`**

  Сверим ответ `dmtxTimeExceeded` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image\barcode\libdmtx\dmtxTimeExceeded(timeout)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [dmtxtime.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-138)

  Источник: [dmtxtime.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-132) · [dmtx.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-240)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_349fde8f40c73756).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:556 (libdmtx: dmtxTimeExceeded)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-240)

- [`image\barcode\dmtxTimeNow`](../../docs/core_catalog/bindings/image.lm2#L1074)

  dmtxtime.c

  **Форма вызова [`dmtxTimeNow`](../../docs/core_catalog/bindings/image.lm2#L1074):**

  ```lm2
  image\barcode\libdmtx\dmtxTimeNow()
  ```

  **Реализация C — варианты исходников:** [dmtxtime.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-30) · [dmtxtime.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-56) · [dmtxtime.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxtime.c&lang=ru#line-85)

  Источник: [dmtx.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-553) · [Адаптер LMX: image.lm2:1068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1068) · [dmtx.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:1068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1068)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_df5e28a86cfddacc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:554 (libdmtx: dmtxTimeNow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:1068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1068)

<a id="family-configuration-image"></a>
### Пиксели и параметры изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `img` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `margin` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

- [`image\barcode\dmtxImageContainsFloat`](../../docs/core_catalog/bindings/image.lm2#L771)

  Проверьте, содержит ли изображение координату, выраженную в числах с плавающей запятой.

  **Результат:** DmtxTrue | DmtxFalse

  **Форма вызова [`dmtxImageContainsFloat`](../../docs/core_catalog/bindings/image.lm2#L771):**

  ```lm2
  image\barcode\libdmtx\dmtxImageContainsFloat(input_img input_x input_y)
  ```

  **Реализация C:** [dmtximage.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-387)

  Источник: [dmtximage.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-379) · [dmtx.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-606) · [Адаптер LMX: image.lm2:761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-761)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_c4f56e7c95ae3a32).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:606 (libdmtx: dmtxImageContainsFloat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-606) · [Адаптер LMX: image.lm2:761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-761)

- [`image\barcode\dmtxImageContainsInt`](../../docs/core_catalog/bindings/image.lm2#L855)

  Проверьте, содержит ли изображение координату, выраженную в integer.

  **Результат:** DmtxTrue | DmtxFalse

  **Форма вызова [`dmtxImageContainsInt`](../../docs/core_catalog/bindings/image.lm2#L855):**

  ```lm2
  image\barcode\libdmtx\dmtxImageContainsInt(input_img input_margin input_x input_y)
  ```

  **Реализация C:** [dmtximage.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-368)

  Источник: [dmtximage.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-359) · [dmtx.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-605) · [Адаптер LMX: image.lm2:844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-844)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d4821525b82c4228).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:605 (libdmtx: dmtxImageContainsInt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-605) · [Адаптер LMX: image.lm2:844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-844)

- [`image\barcode\dmtxImageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1198)

  Бесплатная memory изображений libdmtx

  **Результат:** DmtxFail | DmtxPass

  **Форма вызова [`dmtxImageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1198):**

  ```lm2
  image\barcode\libdmtx\dmtxImageDestroy(input_img)
  ```

  **Реализация C:** [dmtximage.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-151)

  Источник: [dmtximage.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-145) · [dmtx.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:1191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1191)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_b4b66f24e900201d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:598 (libdmtx: dmtxImageDestroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-598) · [Адаптер LMX: image.lm2:1191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1191)

- [`image\barcode\dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L886)

  **Форма вызова [`dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L886):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetPixelValue(input_img input_x input_y input_channel input_value)
  ```

  **Реализация C:** [dmtximage.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-274)

  Источник: [dmtx.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-603) · [Адаптер LMX: image.lm2:875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-875) · [dmtx.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-603) · [Адаптер LMX: image.lm2:875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-875)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d9b8083b7747732c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:603 (libdmtx: dmtxImageGetPixelValue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-603) · [Адаптер LMX: image.lm2:875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-875)

- [`image\barcode\dmtxImageGetProp`](../../docs/core_catalog/bindings/image.lm2#L785)

  Получить ширину изображения

  **Результат:** ширина изображения

  **Форма вызова [`dmtxImageGetProp`](../../docs/core_catalog/bindings/image.lm2#L785):**

  ```lm2
  image\barcode\libdmtx\dmtxImageGetProp(input_img input_prop)
  ```

  <a id="worked-capi_dbf5a3fce9eee00e"></a>
  **Пример на LMX · `dmtxImageGetProp`**

  Сверим ответ `dmtxImageGetProp` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image\barcode\libdmtx\dmtxImageGetProp(img prop)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [dmtximage.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-216)

  Источник: [dmtximage.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtximage.c&lang=ru#line-210) · [dmtx.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-601) · [Адаптер LMX: image.lm2:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-776)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_dbf5a3fce9eee00e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:601 (libdmtx: dmtxImageGetProp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-601) · [Адаптер LMX: image.lm2:776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-776)

<a id="family-configuration-bytes"></a>
### Последовательности байтов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `list`, `src`, `dst`, `storage`, `capacity` | Список байтов, исходный и целевой списки, рабочее хранилище и его ёмкость. |
| `length`, `value` | Число используемых байтов и добавляемый байт. |
| `passFail`, `prefix` | Место для признака успеха и префикс диагностической печати. |

- [`image\barcode\dmtxByteListBuild`](../../docs/core_catalog/bindings/image.lm2#L519)

  dmtxbytelist.c

  **Форма вызова [`dmtxByteListBuild`](../../docs/core_catalog/bindings/image.lm2#L519):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListBuild(input_storage input_capacity)
  ```

  **Реализация C:** [dmtxbytelist.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-21)

  Источник: [dmtx.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-647) · [Адаптер LMX: image.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-511) · [dmtx.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-648) · [Адаптер LMX: image.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-511)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_b9ab17455496c1f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:648 (libdmtx: dmtxByteListBuild)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-648) · [Адаптер LMX: image.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-511)

- [`image\barcode\dmtxByteListClear`](../../docs/core_catalog/bindings/image.lm2#L1114)

  **Форма вызова [`dmtxByteListClear`](../../docs/core_catalog/bindings/image.lm2#L1114):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListClear(input_list)
  ```

  **Реализация C:** [dmtxbytelist.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-56)

  Источник: [dmtx.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-650) · [Адаптер LMX: image.lm2:1110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1110) · [dmtx.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-650) · [Адаптер LMX: image.lm2:1110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1110)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_3e15c70ff2d76e68).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:650 (libdmtx: dmtxByteListClear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-650) · [Адаптер LMX: image.lm2:1110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1110)

- [`image\barcode\dmtxByteListCopy`](../../docs/core_catalog/bindings/image.lm2#L506)

  **Форма вызова [`dmtxByteListCopy`](../../docs/core_catalog/bindings/image.lm2#L506):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListCopy(input_dst input_src input_passFail)
  ```

  **Реализация C:** [dmtxbytelist.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-77)

  Источник: [dmtx.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-652) · [Адаптер LMX: image.lm2:498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-498) · [dmtx.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-652) · [Адаптер LMX: image.lm2:498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_1ed4ffd5c707fce5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:652 (libdmtx: dmtxByteListCopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-652) · [Адаптер LMX: image.lm2:498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-498)

- [`image\barcode\dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/image.lm2#L1106)

  **Форма вызова [`dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/image.lm2#L1106):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListHasCapacity(input_list)
  ```

  <a id="worked-capi_be0ed761f58da80f"></a>
  **Пример на LMX · `dmtxByteListHasCapacity`**

  Соберём входные данные для `dmtxByteListHasCapacity` в одном описании метода.

  ```lm2
  ReadDmtxByteListHasCapacity:
      @image\barcode\libdmtx\DmtxByteList: list
      return: image\barcode\libdmtx\DmtxBoolean
      run:
          return: image\barcode\libdmtx\dmtxByteListHasCapacity(list)
  ```

  При вызове `run` получим значение типа `DmtxBoolean`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [dmtxbytelist.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-67)

  Источник: [dmtx.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-651) · [Адаптер LMX: image.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1101) · [dmtx.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-651) · [Адаптер LMX: image.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_be0ed761f58da80f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:651 (libdmtx: dmtxByteListHasCapacity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-651) · [Адаптер LMX: image.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1101)

- [`image\barcode\dmtxByteListInit`](../../docs/core_catalog/bindings/image.lm2#L470)

  **Форма вызова [`dmtxByteListInit`](../../docs/core_catalog/bindings/image.lm2#L470):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListInit(input_list input_length input_value input_passFail)
  ```

  **Реализация C:** [dmtxbytelist.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-37)

  Источник: [dmtx.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-649) · [Адаптер LMX: image.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-460) · [dmtx.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-649) · [Адаптер LMX: image.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-460)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_3e7ebe8bdf05fd6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:649 (libdmtx: dmtxByteListInit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-649) · [Адаптер LMX: image.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-460)

- [`image\barcode\dmtxByteListPop`](../../docs/core_catalog/bindings/image.lm2#L482)

  **Форма вызова [`dmtxByteListPop`](../../docs/core_catalog/bindings/image.lm2#L482):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPop(input_list input_passFail)
  ```

  **Реализация C:** [dmtxbytelist.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-119)

  Источник: [dmtx.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-654) · [Адаптер LMX: image.lm2:475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-475) · [dmtx.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-654) · [Адаптер LMX: image.lm2:475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-475)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a6566c49f31763b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:654 (libdmtx: dmtxByteListPop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-654) · [Адаптер LMX: image.lm2:475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-475)

- [`image\barcode\dmtxByteListPrint`](../../docs/core_catalog/bindings/image.lm2#L493)

  **Форма вызова [`dmtxByteListPrint`](../../docs/core_catalog/bindings/image.lm2#L493):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPrint(input_list input_prefix)
  ```

  **Реализация C:** [dmtxbytelist.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-131)

  Источник: [dmtx.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-655) · [Адаптер LMX: image.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-487) · [dmtx.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-655) · [Адаптер LMX: image.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-487)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_ae9ccc1d5c893b30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:655 (libdmtx: dmtxByteListPrint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-655) · [Адаптер LMX: image.lm2:487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-487)

- [`image\barcode\dmtxByteListPush`](../../docs/core_catalog/bindings/image.lm2#L455)

  **Форма вызова [`dmtxByteListPush`](../../docs/core_catalog/bindings/image.lm2#L455):**

  ```lm2
  image\barcode\libdmtx\dmtxByteListPush(input_list input_value input_passFail)
  ```

  **Реализация C:** [dmtxbytelist.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxbytelist.c&lang=ru#line-101)

  Источник: [dmtx.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-653) · [Адаптер LMX: image.lm2:447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-447) · [dmtx.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-653) · [Адаптер LMX: image.lm2:447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_92b20e13cda773b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:653 (libdmtx: dmtxByteListPush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-653) · [Адаптер LMX: image.lm2:447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-447)

<a id="family-configuration-rays"></a>
### Лучи и расстояния

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `r`, `p0`, `p1` | Луч и два луча для поиска пересечения. |
| `q`, `point` | Точка, относительно которой измеряется расстояние, или выходная точка на луче. |
| `t` | Параметр положения вдоль луча. |

- [`image\barcode\dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L1034)

  **Форма вызова [`dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L1034):**

  ```lm2
  image\barcode\libdmtx\dmtxDistanceAlongRay2(input_r input_q)
  ```

  **Реализация C:** [dmtxvector2.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-161)

  Источник: [dmtx.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-620) · [Адаптер LMX: image.lm2:1027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027) · [dmtx.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-620) · [Адаптер LMX: image.lm2:1027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_61cb6c7fffd4bddf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:620 (libdmtx: dmtxDistanceAlongRay2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-620) · [Адаптер LMX: image.lm2:1027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027)

- [`image\barcode\dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/image.lm2#L1040)

  **Форма вызова [`dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/image.lm2#L1040):**

  ```lm2
  image\barcode\libdmtx\dmtxDistanceFromRay2(input_r input_q)
  ```

  <a id="worked-capi_9bf6be919f125d2d"></a>
  **Пример на LMX · `dmtxDistanceFromRay2`**

  Измерим отклонение результата `dmtxDistanceFromRay2` от опорного значения `reference`.

  ```lm2
  double:
      observed := image\barcode\libdmtx\dmtxDistanceFromRay2(r q)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [dmtxvector2.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-146)

  Источник: [dmtx.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:1027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027) · [dmtx.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:1027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_9bf6be919f125d2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:619 (libdmtx: dmtxDistanceFromRay2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:1027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1027)

- [`image\barcode\dmtxPointAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L956)

  **Форма вызова [`dmtxPointAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L956):**

  ```lm2
  image\barcode\libdmtx\dmtxPointAlongRay2(input_point input_r input_t)
  ```

  **Реализация C:** [dmtxvector2.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-200)

  Источник: [dmtx.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-622) · [Адаптер LMX: image.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-947) · [dmtx.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-622) · [Адаптер LMX: image.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-947)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_9606d7e6aba6cb83).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:622 (libdmtx: dmtxPointAlongRay2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-622) · [Адаптер LMX: image.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-947)

- [`image\barcode\dmtxRay2Intersect`](../../docs/core_catalog/bindings/image.lm2#L969)

  **Форма вызова [`dmtxRay2Intersect`](../../docs/core_catalog/bindings/image.lm2#L969):**

  ```lm2
  image\barcode\libdmtx\dmtxRay2Intersect(input_point input_p0 input_p1)
  ```

  **Реализация C:** [dmtxvector2.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxvector2.c&lang=ru#line-180)

  Источник: [dmtx.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-621) · [Адаптер LMX: image.lm2:961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-961) · [dmtx.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-621) · [Адаптер LMX: image.lm2:961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-961)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_d4a228293a0a310b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:621 (libdmtx: dmtxRay2Intersect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-621) · [Адаптер LMX: image.lm2:961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-961)

<a id="family-configuration-regions"></a>
### Поиск и геометрия области кода

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `dec`, `reg` | Декодер и найденная область. |
| `p00`, `p01`, `p10`, `p11` | Четыре угла области для обновления её геометрии. |
| `timeout`, `constraint` | Ограничение времени либо детерминированное ограничение объёма поиска. |

- [`image\barcode\dmtxRegionDestroy`](../../docs/core_catalog/bindings/image.lm2#L1222)

  Уничтожить структуру региона

  **Результат:** void

  **Форма вызова [`dmtxRegionDestroy`](../../docs/core_catalog/bindings/image.lm2#L1222):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionDestroy(input_reg)
  ```

  <a id="worked-capi_447baded7695bb22"></a>
  **Пример на LMX · `dmtxRegionDestroy`**

  Соберём входные данные для `dmtxRegionDestroy` в одном описании метода.

  ```lm2
  ReadDmtxRegionDestroy:
      @@image\barcode\libdmtx\DmtxRegion: reg
      return: image\barcode\libdmtx\DmtxPassFail
      run:
          return: image\barcode\libdmtx\dmtxRegionDestroy(reg)
  ```

  При вызове `run` получим значение типа `DmtxPassFail`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [dmtxregion.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-45)

  Источник: [dmtxregion.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-39) · [dmtx.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-584) · [Адаптер LMX: image.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1215)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_447baded7695bb22).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:584 (libdmtx: dmtxRegionDestroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-584) · [Адаптер LMX: image.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1215)

- [`image\barcode\dmtxRegionFindNext`](../../docs/core_catalog/bindings/image.lm2#L679)

  Найти следующий регион штрих-кода

  **Результат:** Обнаруженный регион (если найден)

  **Форма вызова [`dmtxRegionFindNext`](../../docs/core_catalog/bindings/image.lm2#L679):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionFindNext(input_dec input_timeout)
  ```

  **Реализация C:** [dmtxregion.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-64)

  Источник: [dmtxregion.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-57) · [dmtx.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-585) · [Адаптер LMX: image.lm2:670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-670)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_ef01c140b85f1eb8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:585 (libdmtx: dmtxRegionFindNext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-585) · [Адаптер LMX: image.lm2:670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-670)

- [`image\barcode\dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/image.lm2#L665)

  Найти следующий регион штрих-кода

  **Результат:** Обнаруженный регион (если найден)

  **Форма вызова [`dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/image.lm2#L665):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionFindNextDeterministic(input_dec input_constraint)
  ```

  **Реализация C:** [dmtxregion.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-94)

  Источник: [dmtxregion.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-81) · [dmtx.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-586) · [Адаптер LMX: image.lm2:653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-653)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_259cd10453e5291b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:586 (libdmtx: dmtxRegionFindNextDeterministic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-586) · [Адаптер LMX: image.lm2:653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-653)

- [`image\barcode\dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/image.lm2#L621)

  **Форма вызова [`dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/image.lm2#L621):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionUpdateCorners(input_dec input_reg input_p00 input_p10 input_p11 input_p01)
  ```

  **Реализация C:** [dmtxregion.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-427)

  Источник: [dmtx.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-609) · [dmtx.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-609)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_a703e3047da0d579).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:588 (libdmtx: dmtxRegionUpdateCorners)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-609)

- [`image\barcode\dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/image.lm2#L604)

  **Форма вызова [`dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/image.lm2#L604):**

  ```lm2
  image\barcode\libdmtx\dmtxRegionUpdateXfrms(input_dec input_reg)
  ```

  **Реализация C:** [dmtxregion.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxregion.c&lang=ru#line-530)

  Источник: [dmtx.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-590) · [Адаптер LMX: image.lm2:597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-597) · [dmtx.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-590) · [Адаптер LMX: image.lm2:597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-597)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_e00a28cafb3bb6ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:590 (libdmtx: dmtxRegionUpdateXfrms)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-590) · [Адаптер LMX: image.lm2:597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-597)

<a id="family-configuration-message"></a>
### Память сообщения и свойства декодера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `msg` | Сообщение Data Matrix для освобождения или проверки признака программирования считывателя. Запрос версии не принимает аргументов. |

- [`image\barcode\dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/image.lm2#L1065)

  **Форма вызова [`dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/image.lm2#L1065):**

  ```lm2
  image\barcode\libdmtx\dmtxHasReaderProgramming()
  ```

  **Реализация C:** [dmtx.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-95)

  Источник: [dmtx.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-658) · [Адаптер LMX: image.lm2:1060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1060)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_42365e4ea50f203a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:658 (libdmtx: dmtxHasReaderProgramming)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-658) · [Адаптер LMX: image.lm2:1060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1060)

- [`image\barcode\dmtxMessageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1210)

  Свободная memory, ранее выделенная для сообщения

  **Результат:** void

  **Форма вызова [`dmtxMessageDestroy`](../../docs/core_catalog/bindings/image.lm2#L1210):**

  ```lm2
  image\barcode\libdmtx\dmtxMessageDestroy(input_msg)
  ```

  **Реализация C:** [dmtxmessage.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-81)

  Источник: [dmtxmessage.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtxmessage.c&lang=ru#line-75) · [dmtx.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:1203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1203)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_927a26ee470651e3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:594 (libdmtx: dmtxMessageDestroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:1203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1203)

- [`image\barcode\dmtxVersion`](../../docs/core_catalog/bindings/image.lm2#L1096)

  Используйте #include, чтобы объединить отдельные исходные файлы .c в один объединенный файл во время предварительной обработки. Это позволяет организовать проект в файлах с одинаковой функциональностью, сохраняя при этом чистое namespace. В частности, внутренние function могут быть статическими без потери возможности доступа к ним "externally" из других исходных файлов в этом списке.

  **Форма вызова [`dmtxVersion`](../../docs/core_catalog/bindings/image.lm2#L1096):**

  ```lm2
  image\barcode\libdmtx\dmtxVersion()
  ```

  <a id="worked-capi_55b1ffb777e83f32"></a>
  **Пример на LMX · `dmtxVersion`**

  Сохраним адрес, возвращённый `dmtxVersion`, и проверим его перед обращением к данным.

  ```lm2
  @char: address := image\barcode\libdmtx\dmtxVersion()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [dmtx.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-89)

  Источник: [dmtx.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.c&lang=ru#line-55) · [dmtx.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-657) · [Адаптер LMX: image.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1087)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_libdmtx.ru.md#method-capi_55b1ffb777e83f32).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Data Matrix](https://ru.wikipedia.org/wiki/Data_Matrix) · [Исходник C: dmtx.h:657 (libdmtx: dmtxVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdmtx%2Fdmtx.h&lang=ru#line-657) · [Адаптер LMX: image.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-1087)

[Все группы операторов](../operators.ru.md)
