# Словари и параметры потока

Словари и параметры потока — библиотеки LZ4, LZMA SDK, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3175) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L13612) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_zlib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12020) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L968) | Быстрое сжатие блоков без потерь. |

<a id="purpose-dictionaries"></a>
## Словари и параметры потока

Словарь подготавливают для выбранного формата, затем передают кодеру или декодеру. Параметры кадра, уровень сжатия и контекст задаются отдельно; результат проверяют по правилам соответствующего семейства.

### Обучение и идентификация словаря

| Аргументы | Назначение и использование |
| --- | --- |
| `samplesBuffer`, `samplesSizes`, `nbSamples` | Обучающие образцы лежат подряд в `samplesBuffer`. `samplesSizes` хранит длину каждого образца в байтах, `nbSamples` — число образцов. |
| `dictBuffer`, `dictBufferCapacity` | В `trainFromBuffer*` буфер принимает обученный словарь, ёмкость задаётся в байтах. В `getDictID`/`getDictHeaderSize` тот же параметр обозначает готовый входной словарь. |
| `dstDictBuffer`, `maxDictSize`, `dictContent`, `dictContentSize` | `finalizeDictionary` читает подготовленные байты `dictContent` и записывает готовый словарь в `dstDictBuffer`. Размер содержимого и выходная ёмкость измеряются в байтах; `addEntropyTablesFromBuffer` дополняет словарь в самом `dictBuffer`. |
| `parameters` | Параметры выбранного алгоритма обучения. В `optimizeTrainFromBuffer*` передаётся изменяемая структура: в неё также записываются подобранные настройки. |
| `dict`, `dictSize`, `cdict`, `ddict` | Запрос ID читает словарь из `dict`/`dictBuffer` с длиной `dictSize` либо из подготовленного объекта `cdict`/`ddict`. |
| `src`, `srcSize`, `errorCode` | `src` и `srcSize` задают кадр и его доступную длину для чтения ID словаря. `errorCode` — возвращённый результат, проверяемый через `ZDICT_isError` или преобразуемый в текст ошибки. |

- [`archive\ZDICT_addEntropyTablesFromBuffer`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cef05ddcb09d3baa)

  **Форма вызова `ZDICT_addEntropyTablesFromBuffer`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:53853](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53853)

  Источник: [zdict.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-474) · [Описание LMX: archives_zstd.lmx:57](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-57)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_cef05ddcb09d3baa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:474 (zstd: ZDICT_addEntropyTablesFromBuffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-474) · [Описание LMX: archives_zstd.lmx:57](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-57)

- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15661)

  Учитывая пользовательский контент в качестве основы для словаря и набор образцов, доработайте словарь, добавив заголовки и статистику в соответствии с format словаря zstd.

  **Форма вызова [`ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15661):**

  ```lm2
  archive\zstd\ZDICT_finalizeDictionary(input_dstDictBuffer input_maxDictSize input_dictContent input_dictContentSize input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выборки должны храниться объединенными в плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Выборки используются для построения статистики, поэтому они должны быть репрезентативными для того, что вы будете сжимать с помощью этого словаря.

  Уровень сжатия можно установить в `parameters`. Вам следует передать уровень сжатия, который вы планируете использовать в производстве. Статистика для каждого уровня сжатия различается, поэтому настройка словаря для уровня сжатия может существенно помочь.

  Вы можете установить явный словарь ID в `parameters` или позволить нам выбрать для вас случайный словарь ID, но мы не можем гарантировать отсутствие коллизий.

  dstDictBuffer и dictContent могут перекрываться, и содержимое будет добавлено в конец заголовка. Если заголовок + содержимое не помещается в maxDictSize, начало содержимого обрезается, чтобы освободить место, поскольку предполагается, что наиболее прибыльный контент находится в конце словаря, поскольку на него дешевле всего ссылаться.

  `maxDictSize` должно быть >= max(dictContentSize, ZDICT_DICTSIZE_MIN).

  </details>

  **Реализация C:** [zstd.c:53586](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53586)

  Источник: [zdict.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-227) · [Адаптер LMX: archive.lm2:15637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15637) · [zdict.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-262) · [Адаптер LMX: archive.lm2:15637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15637)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b18c051e098d0327).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:262 (zstd: ZDICT_finalizeDictionary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-262) · [Адаптер LMX: archive.lm2:15637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15637)

- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14128)

  Возвращает размер заголовка словаря; при ошибке возвращает error code ZSTD.

  **Форма вызова [`ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14128):**

  ```lm2
  archive\zstd\ZDICT_getDictHeaderSize(input_dictBuffer input_dictSize)
  ```

  <a id="worked-capi_6db03808d7ca41c3"></a>
  **Пример на LMX · `ZDICT_getDictHeaderSize`**

  В словаре Zstandard заголовок предшествует содержимому. Вычислим размер данных после заголовка.

  ```lm2
  size_t: headerBytes := archive\zstd\ZDICT_getDictHeaderSize(dictionary dictionaryBytes)
  uint: failed := archive\zstd\ZDICT_isError(headerBytes)
  if: failed = 0
      size_t: contentBytes := dictionaryBytes - headerBytes
  ```

  Вычитаем длину заголовка только после проверки. Например, при размере словаря 4096 байт и заголовке в 128 байт останется 3968 байт.

  **Реализация C:** [zstd.c:52833](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52833)

  Источник: [zdict.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-270) · [Адаптер LMX: archive.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14120)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6db03808d7ca41c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:270 (zstd: ZDICT_getDictHeaderSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-270) · [Адаптер LMX: archive.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14120)

- [`archive\ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L14140)

  < извлекает dictID; @return ноль, если ошибка (неправильный словарь)

  **Форма вызова [`ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L14140):**

  ```lm2
  archive\zstd\ZDICT_getDictID(input_dictBuffer input_dictSize)
  ```

  **Реализация C:** [zstd.c:52826](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52826)

  Источник: [zdict.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:14132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14132)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_04d3c199196dab74).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:269 (zstd: ZDICT_getDictID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-269) · [Адаптер LMX: archive.lm2:14132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14132)

- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16189)

  **Форма вызова [`ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16189):**

  ```lm2
  archive\zstd\ZDICT_getErrorName(input_errorCode)
  ```

  **Реализация C:** [zstd.c:52824](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52824)

  Источник: [zdict.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-272) · [Адаптер LMX: archive.lm2:16184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16184)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9a6a17c6da99e008).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:272 (zstd: ZDICT_getErrorName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-272) · [Адаптер LMX: archive.lm2:16184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16184)

- [`archive\ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L16198)

  **Форма вызова [`ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L16198):**

  ```lm2
  archive\zstd\ZDICT_isError(input_errorCode)
  ```

  **Реализация C:** [zstd.c:52822](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52822)

  Источник: [zdict.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-271) · [Адаптер LMX: archive.lm2:16193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16193)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b3a9cb40516483b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:271 (zstd: ZDICT_isError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-271) · [Адаптер LMX: archive.lm2:16193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16193)

- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15536)

  Те же требования, что и выше, справедливы для всех parameter, кроме `parameters`. Эта function пробует множество комбинаций parameter и выбирает лучшие parameter. `*parameters` заполняется лучшими найденными parameter, словарь, созданный с использованием этих parameter, сохраняется в `dictBuffer`.

  **Форма вызова [`ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15536):**

  ```lm2
  archive\zstd\ZDICT_optimizeTrainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все parameter d, k, шаги являются необязательными.
  Если d не равно нулю, мы не проверяем несколько значений d, в противном случае мы проверяем d = {6, 8}.
  если шаги равны нулю, по умолчанию используется значение по умолчанию.
  Если k не равно нулю, мы не проверяем несколько значений k, в противном случае мы проверяем значения шагов в [50, 2000].

  </details>

  **Реализация C:** [zstd.c:49839](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-49839)

  Источник: [zdict.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-357) · [Адаптер LMX: archive.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15516) · [zdict.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-374) · [Адаптер LMX: archive.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15516)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_94bd8f06bee54e81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:374 (zstd: ZDICT_optimizeTrainFromBuffer_cover)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-374) · [Адаптер LMX: archive.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15516)

- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15562)

  Те же требования, что и выше, справедливы для всех parameter, кроме `parameters`. Эта function пробует множество комбинаций parameter (в частности, комбинации k и d) и выбирает лучшие parameter. `*parameters` заполняется лучшими найденными parameter, словарь, созданный с использованием этих parameter, сохраняется в `dictBuffer`. Все parameter d, k, шаги, f и ускорение являются необязательными.

  **Форма вызова [`ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15562):**

  ```lm2
  archive\zstd\ZDICT_optimizeTrainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Те же требования, что и выше, справедливы для всех parameter, кроме `parameters`. Эта function пробует множество комбинаций parameter (в частности, комбинации k и d) и выбирает лучшие parameter. `*parameters` заполняется лучшими найденными parameter, словарь, созданный с использованием этих parameter, сохраняется в `dictBuffer`. Все parameter d, k, шаги, f и ускорение являются необязательными.

  Если d не равно нулю, мы не проверяем несколько значений d, в противном случае мы проверяем d = {6, 8}. если шаги равны нулю, по умолчанию используется значение по умолчанию. Если k не равно нулю, мы не проверяем несколько значений k, в противном случае мы проверяем значения шагов в [50, 2000]. . Если f равно нулю, используется значение по умолчанию 20.

  Если ускорение равно нулю, используется значение по умолчанию 1.

  </details>

  **Реализация C:** [zstd.c:52573](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52573)

  Источник: [zdict.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-400) · [Адаптер LMX: archive.lm2:15541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15541) · [zdict.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-418) · [Адаптер LMX: archive.lm2:15541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15541)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a95b7bf003875787).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:418 (zstd: ZDICT_optimizeTrainFromBuffer_fastCover)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-418) · [Адаптер LMX: archive.lm2:15541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15541)

- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L15435)

  Обучите словарь из array образцов. Перенаправление на однопоточный ZDICT_optimizeTrainFromBuffer_fastCover() с d=8, Steps=4, f=20 и Accel=1. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Полученный словарь будет сохранен в `dictBuffer`.

  **Форма вызова [`ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L15435):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples)
  ```

  **Реализация C:** [zstd.c:53835](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53835)

  Источник: [zdict.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-190) · [Адаптер LMX: archive.lm2:15417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15417) · [zdict.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-210) · [Адаптер LMX: archive.lm2:15417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15417)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6b3f975322b406cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:210 (zstd: ZDICT_trainFromBuffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-210) · [Адаптер LMX: archive.lm2:15417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15417)

- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15460)

  Обучите словарь из array выборок с помощью алгоритма COVER. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Полученный словарь будет сохранен в `dictBuffer`.

  **Форма вызова [`ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15460):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  **Реализация C:** [zstd.c:49452](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-49452)

  Источник: [zdict.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-338) · [Адаптер LMX: archive.lm2:15440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15440) · [zdict.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-352) · [Адаптер LMX: archive.lm2:15440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15440)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_ea0c70926df0a9f3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:352 (zstd: ZDICT_trainFromBuffer_cover)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-352) · [Адаптер LMX: archive.lm2:15440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15440)

- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15485)

  Обучите словарь из array выборок, используя модифицированную версию алгоритма COVER. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. d и k обязательны. Все остальные parameter являются необязательными, если они не указаны, будут использоваться значения по умолчанию. Результирующий словарь будет сохранен в `dictBuffer`.

  **Форма вызова [`ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15485):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  **Реализация C:** [zstd.c:52505](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52505)

  Источник: [zdict.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-379) · [Адаптер LMX: archive.lm2:15465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15465) · [zdict.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-395) · [Адаптер LMX: archive.lm2:15465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15465)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_adcd988bc86cb263).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:395 (zstd: ZDICT_trainFromBuffer_fastCover)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-395) · [Адаптер LMX: archive.lm2:15465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15465)

- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L15511)

  Обучите словарь из array образцов. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Результирующий словарь будет сохранен в `dictBuffer`. `parameters`  (это необязательно), и ему могут быть присвоены значения, установленные в 0, что означает "default".

  **Форма вызова [`ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L15511):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_legacy(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  **Реализация C:** [zstd.c:53812](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53812)

  Источник: [zdict.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-428) · [Адаптер LMX: archive.lm2:15490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15490) · [zdict.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-443) · [Адаптер LMX: archive.lm2:15490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15490)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6252951d0241d27c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zdict.h:443 (zstd: ZDICT_trainFromBuffer_legacy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=ru#line-443) · [Адаптер LMX: archive.lm2:15490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15490)

- [`archive\getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L16127)

  Требуется версия 1.5.0+. Предоставляет dictID словаря, загруженного в `cdict`. Если @return == 0, словарь не соответствует спецификации Zstandard или пуст. Несовместимые словари по-прежнему можно загружать, но как словари только по содержанию.

  **Форма вызова [`ZSTD_getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L16127):**

  ```lm2
  archive\zstd\getDictID_fromCDict(input_cdict)
  ```

  **Реализация C:** [zstd.c:29406](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29406)

  Источник: [zstd.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1094) · [Адаптер LMX: archive.lm2:16119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16119) · [zstd.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1098) · [Адаптер LMX: archive.lm2:16119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16119)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_1a6f075cf11d4ffb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1098 (zstd: ZSTD_getDictID_fromCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1098) · [Адаптер LMX: archive.lm2:16119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16119)

- [`archive\getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L16169)

  Требуется версия 1.4.0+. Предоставляет dictID словаря, загруженного в `ddict`. Если @return == 0, словарь не соответствует спецификации Zstandard или пуст. Несовместимые словари по-прежнему можно загружать, но как словари только по содержанию.

  **Фрагмент исходного примера:**

  ```c
  /* Check that the dictionary ID matches.
   * If a non-zstd dictionary is used, then both will be zero.
   * By default zstd always writes the dictionary ID into the frame.
   * Zstd will check if there is a dictionary ID mismatch as well.
   */
  unsigned const expectedDictID = ZSTD_getDictID_fromDDict(ddict);
  unsigned const actualDictID = ZSTD_getDictID_fromFrame(cBuff, cSize);
  CHECK(actualDictID == expectedDictID,
        "DictID mismatch: expected %u got %u",
        expectedDictID,
        actualDictID);

  /* Decompress using the dictionary.
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L16169):**

  ```lm2
  archive\zstd\getDictID_fromDDict(input_ddict)
  ```

  **Реализация C:** [zstd.c:43048](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43048)

  Источник: [zstd.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1100) · [Адаптер LMX: archive.lm2:16161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16161) · [zstd.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1104) · [Адаптер LMX: archive.lm2:16161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16161)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6ae584679becb71d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1104 (zstd: ZSTD_getDictID_fromDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1104) · [Адаптер LMX: archive.lm2:16161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16161)

- [`archive\getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L14153)

  Требуется версия 1.4.0+. Предоставляет dictID, хранящийся в словаре. если @return == 0, словарь не соответствует спецификации Zstandard. Его по-прежнему можно загрузить, но как словарь только для содержимого.

  **Форма вызова [`ZSTD_getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L14153):**

  ```lm2
  archive\zstd\getDictID_fromDict(input_dict input_dictSize)
  ```

  **Реализация C:** [zstd.c:44819](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44819)

  Источник: [zstd.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1088) · [Адаптер LMX: archive.lm2:14144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14144) · [zstd.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1092) · [Адаптер LMX: archive.lm2:14144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14144)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_041813f41e26ad9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1092 (zstd: ZSTD_getDictID_fromDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1092) · [Адаптер LMX: archive.lm2:14144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14144)

- [`archive\getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14210)

  Требуется версия 1.4.0+. Предоставляет dictID, необходимый для распаковки frame, хранящегося в `src`. Если @return == 0, dictID не может быть декодирован.

  **Фрагмент исходного примера:**

  ```c
   * If a non-zstd dictionary is used, then both will be zero.
   * By default zstd always writes the dictionary ID into the frame.
   * Zstd will check if there is a dictionary ID mismatch as well.
   */
  unsigned const expectedDictID = ZSTD_getDictID_fromDDict(ddict);
  unsigned const actualDictID = ZSTD_getDictID_fromFrame(cBuff, cSize);
  CHECK(actualDictID == expectedDictID,
        "DictID mismatch: expected %u got %u",
        expectedDictID,
        actualDictID);

  /* Decompress using the dictionary.
   * If you need to control the decompression parameters, then use the
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14210):**

  ```lm2
  archive\zstd\getDictID_fromFrame(input_src input_srcSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Требуется версия 1.4.0+. Предоставляет dictID, необходимый для распаковки frame, хранящегося в `src`. Если @return == 0, dictID не может быть декодирован.

  Это может произойти по одной из следующих причин: - Для декодирования frame не требуется словарь (наиболее распространенный случай). - Рама была построена без намеренного удаления dictID. Какой бы словарь ни был необходим, это скрытая часть информации. Примечание.

  Этот вариант использования также имеет место при использовании несовместимого словаря. - `srcSize` слишком мал, и в результате заголовок frame не удалось декодировать (возможно только при `srcSize < ZSTD_FRAMEHEADERSIZE_MAX`). - Это не фрейм Zstandard. При определении точной причины сбоя можно использовать ZSTD_getFrameHeader(), который предоставит более точный error code.

  </details>

  **Реализация C:** [zstd.c:44839](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44839)

  Источник: [zstd.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1106) · [Адаптер LMX: archive.lm2:14199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14199) · [zstd.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1116) · [Адаптер LMX: archive.lm2:14199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14199)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c5e192fbf915632c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1116 (zstd: ZSTD_getDictID_fromFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1116) · [Адаптер LMX: archive.lm2:14199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14199)

### Подготовка и подключение словаря

| Аргументы | Назначение и использование |
| --- | --- |
| `cctx`, `dctx`, `cdict`, `ddict`, `streamPtr`, `zcs`, `streamHCPtr`, `zds` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dictSize`, `dict`, `dictBuffer`, `dictionary` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `customMem` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |
| `dictLoadMethod`, `dictContentType`, `workspace`, `workspaceSize`, `safeBuffer`, `maxDictSize` | Режим загрузки различает копирование и ссылку; тип содержимого — готовый словарь и сырые байты. workspace и safeBuffer предоставляют память с явно заданной ёмкостью. |

- [`archive\LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L1520)

  стабильно с версии 1.10. При сжатии нескольких сообщений/блоков с использованием одного и того же словаря рекомендуется инициализировать его только один раз. LZ4_createCDict() создаст обработанный словарь, готовый к запуску будущих операций сжатия без задержки запуска. LZ4_CDict может быть создан один раз и использоваться несколькими thread одновременно, поскольку его использование доступно read-only. может быть выпущен после создания LZ4_CDict, поскольку его содержимое копируется в CDict.

  **Результат:** : обработанный словарь для сжатия или NULL в случае неудачи.

  **Форма вызова [`LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L1520):**

  ```lm2
  archive\lz4\LZ4F_createCDict(input_dictBuffer input_dictSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LZ4F_createCDict() :
  При сжатии нескольких messages / blocks с одним dictionary рекомендуется загрузить его только один раз.
  LZ4F_createCDict() создаёт подготовленный dictionary, позволяющий начинать последующие операции сжатия без задержки на подготовку.
  LZ4F_CDict можно создать один раз и одновременно использовать из нескольких threads, поскольку доступ к нему — read-only.
  Можно освободить после создания LZ4F_CDict, поскольку его содержимое копируется в CDict

  </details>

  **Реализация C:** [lz4frame.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-742)

  Источник: [lz4frame.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-736) · [lz4frame.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-703) · [Адаптер LMX: archive.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1508)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_3f7c1ab22daa31ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:708 (lz4: LZ4F_createCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-708) · [Адаптер LMX: archive.lm2:1508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1508)

- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1275)

  -*************************************************** Сжатие словаря ***************************************************

  **Форма вызова [`LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1275):**

  ```lm2
  archive\lz4\LZ4F_createCDict_advanced(input_customMem input_dictBuffer input_dictSize)
  ```

  **Реализация C:** [lz4frame.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-699)

  Источник: [lz4frame.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-694) · [lz4frame.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-900) · [Адаптер LMX: archive.lm2:1263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1263)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2189444d6c02c9db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:900 (lz4: LZ4F_createCDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-900) · [Адаптер LMX: archive.lm2:1263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1263)

- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L2757)

  **Форма вызова [`LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L2757):**

  ```lm2
  archive\lz4\LZ4F_freeCDict(input_CDict)
  ```

  **Реализация C:** [lz4frame.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-748)

  Источник: [lz4frame.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-709) · [Адаптер LMX: archive.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2753)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_87a1ab23603124d8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:709 (lz4: LZ4F_freeCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-709) · [Адаптер LMX: archive.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2753)

- [`archive\attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2107)

  стабилен с версии 1.10.0. Этот API позволяет эффективно повторно использовать статический словарь много раз.

  **Форма вызова [`LZ4_attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2107):**

  ```lm2
  archive\lz4\attach_HC_dictionary(input_working_stream input_dictionary_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вместо повторной загрузки buffer словаря в рабочий context перед каждым сжатием или копирования LZ4_streamHC_t предварительно загруженного словаря в рабочий LZ4_streamHC_t, эта function вводит механизм настройки без копирования, в котором рабочий stream ссылается на stream словаря на месте.

  Сделано несколько предположений о состоянии словарного stream.
  В настоящее время ожидается, что будут работать только stream, подготовленные с помощью LZ4_loadDictHC().

  Альтернативно, предоставленный pointer stream словаря может быть NULL, и в этом случае любой существующий stream словаря не устанавливается.

  Словарь следует присоединять только к stream без какой-либо истории (т. е. к stream, который только что был сброшен).

  Словарь останется прикрепленным к рабочему stream только для текущего сеанса stream. Вызовы LZ4_resetStreamHC_fast() или LZ4_initStreamHC() удалят ассоциацию context словаря из рабочего stream. stream словаря (и исходный buffer) должен оставаться на месте/доступным/неизменным в течение всего времени существования сеанса stream.

  </details>

  **Реализация C:** [lz4hc.c:1763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1763)

  Источник: [lz4hc.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-191) · [Адаптер LMX: archive.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2098) · [lz4hc.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-216) · [Адаптер LMX: archive.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2098)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_827d28a166c98c79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2201)

  стабильно начиная с версии 1.10.0

  **Форма вызова [`LZ4_attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2201):**

  ```lm2
  archive\lz4\attach_dictionary(input_workingStream input_dictionaryStream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это позволяет эффективно повторно использовать статический словарь несколько раз.

  Вместо повторной загрузки buffer словаря в рабочий context перед каждым сжатием или копирования LZ4_stream_t предварительно загруженного словаря в рабочий LZ4_stream_t, эта function вводит механизм настройки без копирования, в котором рабочий stream ссылается на @dictionaryStream на месте.

  Сделано несколько предположений о состоянии @dictionaryStream.
  В настоящее время следует ожидать, что будут работать только состояния, подготовленные с помощью LZ4_loadDict() или LZ4_loadDictSlow().

  Альтернативно, предоставленный @dictionaryStream может быть NULL, и в этом случае любой существующий stream словаря не установлен.

  Если предоставляется словарь, он заменяет любую ранее существовавшую историю stream.
  Содержимое словаря — единственная история, на которую можно ссылаться, и которая логически непосредственно предшествует данным, сжатым при первом последующем вызове сжатия.

  Словарь останется подключенным к рабочему stream только при первом вызове сжатия, в конце которого он очищается.
  stream (и исходный buffer) должен оставаться на месте/доступным/неизменным до завершения сеанса сжатия.

  Примечание. На стороне декомпрессии не существует эквивалентного method LZ4_attach_*(), поскольку нет затрат на инициализацию, а значит, нет необходимости распределять затраты между несколькими сеансами.
  Чтобы распаковать блоки LZ4 с использованием словаря, прикрепленного или нет, просто используйте обычный LZ4_setStreamDecode() для потоковой передачи или LZ4_decompress_safe_usingDict() без сохранения состояния для однократной декомпрессии.

  </details>

  **Реализация C:** [lz4.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1790)

  Источник: [lz4.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-391) · [Адаптер LMX: archive.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2193) · [lz4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-424) · [Адаптер LMX: archive.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2193)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_dffbd32229c9d603).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:424 (lz4: LZ4_attach_dictionary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-424) · [Адаптер LMX: archive.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2193)

- [`archive\loadDict`](../../docs/core_catalog/bindings/archive.lm2#L2126)

  Используйте эту function для ссылки на статический словарь в LZ4_stream_t.

  **Результат:** : размер загруженного словаря в byte (примечание: загружается только последний 64 KB a)

  **Форма вызова [`LZ4_loadDict`](../../docs/core_catalog/bindings/archive.lm2#L2126):**

  ```lm2
  archive\lz4\loadDict(input_streamPtr input_dictionary input_dictSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте эту function для ссылки на статический словарь в LZ4_stream_t. Словарь должен оставаться доступным во время сжатия. LZ4_loadDict() запускает сброс, поэтому все предыдущие данные будут забыты. Тот же словарь должен быть загружен на стороне распаковки для успешного декодирования. Словарь полезен для лучшего сжатия небольших данных (диапазон KB). Хотя LZ4 сам принимает любые входные данные в качестве словаря, эффективность словаря также является предметом обсуждения. Если у вас есть сомнения, воспользуйтесь конструктором словарей Zstandard. Загрузка размера 0 разрешена и аналогична сбросу.

  </details>

  **Реализация C:** [lz4.c:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1780)

  Источник: [lz4.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-369) · [Адаптер LMX: archive.lm2:2112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2112) · [lz4.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-380) · [Адаптер LMX: archive.lm2:2112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2112)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_b474b88fc128f4f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:380 (lz4: LZ4_loadDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-380) · [Адаптер LMX: archive.lm2:2112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2112)

- [`archive\loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L1986)

  Предполагается, что LZ4_streamHCPtr инициализирован правильно.

  **Форма вызова [`LZ4_loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L1986):**

  ```lm2
  archive\lz4\loadDictHC(input_streamHCPtr input_dictionary input_dictSize)
  ```

  **Реализация C:** [lz4hc.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1732)

  Источник: [lz4hc.c:1730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1730) · [lz4hc.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-161) · [Адаптер LMX: archive.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1975)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_b136e0761dcffdad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L2137)

  v1.10.0+ То же, что LZ4_loadDict(), но использует немного больше процессора для более тщательного обращения к содержимому словаря. Ожидается, что это немного улучшит степень сжатия. Дополнительные затраты на процессор, вероятно, окупятся, если словарь будет повторно использоваться в нескольких сеансах.

  **Результат:** : размер загруженного словаря в byte (примечание: загружается только последний 64 KB a)

  **Форма вызова [`LZ4_loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L2137):**

  ```lm2
  archive\lz4\loadDictSlow(input_streamPtr input_dictionary input_dictSize)
  ```

  **Реализация C:** [lz4.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1785)

  Источник: [lz4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-382) · [Адаптер LMX: archive.lm2:2112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2112) · [lz4.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-389) · [Адаптер LMX: archive.lm2:2112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2112)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_21664c960e7bcfe3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:389 (lz4: LZ4_loadDictSlow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-389) · [Адаптер LMX: archive.lm2:2112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2112)

- [`archive\saveDict`](../../docs/core_catalog/bindings/archive.lm2#L2188)

  Если нельзя гарантировать, что последние 64 КБ останутся доступными в текущем месте memory, сохраните их в более безопасном месте (char* safeBuffer). ). Это схематически эквивалентно memcpy(), за которым следует LZ4_loadDict(), но это намного быстрее, поскольку LZ4_saveDict() не требует перестроения таблиц.

  **Результат:** : размер сохраненного словаря в byte (обязательно <= maxDictSize) или 0 в случае ошибки.

  : размер сохраненного словаря в byte (обязательно <= dictSize) или 0 в случае ошибки.

  **Форма вызова [`LZ4_saveDict`](../../docs/core_catalog/bindings/archive.lm2#L2188):**

  ```lm2
  archive\lz4\saveDict(input_streamPtr input_safeBuffer input_maxDictSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LZ4_saveDict() :
  Если нет гарантии, что ранее сжатый data block останется доступен по своему адресу в memory,
  сохраните его в более надёжном месте (char* safeBuffer).

  Примечание: последующий call LZ4_loadDict() не требуется; dictionary сразу готов к использованию,
  поэтому сразу после этого можно вызвать LZ4_compress_fast_continue().

  </details>

  **Реализация C:** [lz4.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1965)

  Источник: [lz4.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1958) · [lz4.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-452) · [Адаптер LMX: archive.lm2:2174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2174)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_245644ee0e8808fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:459 (lz4: LZ4_saveDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-459) · [Адаптер LMX: archive.lm2:2174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2174)

- [`archive\saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2093)

  сохранить содержимое истории (до 64 KB)  в предоставленный пользователем buffer @param safeBuffer.

  **Результат:** value — это фактически сохраненный размер словаря (<= MIN(maxDictSize, 64 KB)).
  Эта function всегда успешна и ожидает, что ее argument будут действительными.
  С этой целью напомним, что (NULL,0)  допустим, а (NULL,!0) нет, и это приведет к сбою сегмента (или Assert() в зависимости от режима компиляции).

  **Форма вызова [`LZ4_saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2093):**

  ```lm2
  archive\lz4\saveDictHC(input_streamHCPtr input_safeBuffer input_maxDictSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LZ4_saveDictHC :
  сохраняет содержимое history
  в buffer, предоставленный пользователем,
  который затем используется для продолжения compression

  </details>

  **Реализация C:** [lz4hc.c:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1856)

  Источник: [lz4hc.c:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1851) · [lz4hc.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-181) · [Адаптер LMX: archive.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2079)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_6a54d0b127fd9d33).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14493)

  Требуется v1.4.0+ Создайте внутренний CDict из buffer `dict`. Для декомпрессии придется использовать тот же словарь.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()). Особенность: загрузка словаря размера NULL (или 0) делает недействительным предыдущий словарь, что означает "return to no-dictionary mode". Примечание 1: словарь закреплен, он будет использоваться для всех будущих сжатых frame до тех пор, пока parameter не будут сброшены, не будет загружен новый словарь или словарь не станет явно недействительным при загрузке словаря NULL.

  Примечание 2: Загрузка словаря включает в себя создание таблиц. Это также операция, потребляющая CPU, с существенным влиянием на задержку. Таблицы зависят от parameter сжатия, и по этой причине parameter сжатия больше нельзя изменить после загрузки словаря.

  Примечание. Содержимое 3 :`dict`  будет скопировано внутрь. Вместо этого используйте экспериментальный ZSTD_CCtx_loadDictionary_byReference() для ссылки на контент.

  В таком случае buffer словаря должен пережить своих пользователей. Примечание 4: используйте ZSTD_CCtx_loadDictionary_advanced(), чтобы точно выбрать, как следует интерпретировать содержимое словаря. Примечание 5: Этот method не использует LDM (режим междугородной связи).

  Если вы хотите использовать LDM для большого содержимого словаря, предпочитайте использовать ZSTD_CCtx_refPrefix(), описанный ниже.

  **Форма вызова [`ZSTD_CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14493):**

  ```lm2
  archive\zstd\CCtx_loadDictionary(input_cctx input_dict input_dictSize)
  ```

  **Реализация C:** [zstd.c:24911](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24911)

  Источник: [zstd.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1131) · [Адаптер LMX: archive.lm2:14472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14472) · [zstd.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1153) · [Адаптер LMX: archive.lm2:14472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14472)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_3f17413822328e60).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1153 (zstd: ZSTD_CCtx_loadDictionary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1153) · [Адаптер LMX: archive.lm2:14472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14472)

- [`archive\CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14568)

  Требуется v1.6.0+ То же, что и ZSTD_CCtx_loadDictionary(), но дает более точный контроль над тем, как загружать словарь (путем копирования? по ссылке?) и как его интерпретировать (автоматически? принудительный необработанный режим? только полный режим?)

  **Форма вызова [`ZSTD_CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14568):**

  ```lm2
  archive\zstd\CCtx_loadDictionary_advanced(input_cctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  **Реализация C:** [zstd.c:24873](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24873)

  Источник: [zstd.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1166) · [Адаптер LMX: archive.lm2:14551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14551) · [zstd.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1170) · [Адаптер LMX: archive.lm2:14551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14551)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_607374ecf6587de3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1170 (zstd: ZSTD_CCtx_loadDictionary_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1170) · [Адаптер LMX: archive.lm2:14551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14551)

- [`archive\CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L14900)

  Требуется v1.4.0+ Ссылка на подготовленный словарь, который будет использоваться для всех будущих сжатых frame. Обратите внимание, что parameter сжатия применяются внутри CDict и заменяют собой любые parameter сжатия, ранее установленные в CCtx. Игнорируемые parameter помечены как "superseded-by-cdict" в документации по перечислению ZSTD_cParameter. Игнорированные parameter будут использоваться снова, если CCtx будет возвращен в режим без словаря. Словарь останется действительным для будущих сжатых frame с использованием того же CCtx.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
  Специальное предложение: ссылка на NULL CDict означает "return to no-dictionary mode".
  Примечание 1: В настоящее время можно управлять только одним словарем.
  Ссылка на новый словарь эффективно "discards" на любой предыдущий.
  Примечание 2: CDict просто упоминается, срок его службы должен пережить его использование в CCtx.

  **Форма вызова [`ZSTD_CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L14900):**

  ```lm2
  archive\zstd\CCtx_refCDict(input_cctx input_cdict)
  ```

  **Реализация C:** [zstd.c:24918](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24918)

  Источник: [zstd.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1172) · [Адаптер LMX: archive.lm2:14885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14885) · [zstd.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1184) · [Адаптер LMX: archive.lm2:14885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14885)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_62bb525677bb6a1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1184 (zstd: ZSTD_CCtx_refCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1184) · [Адаптер LMX: archive.lm2:14885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14885)

- [`archive\DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15047)

  Требуется v1.4.0+ Создайте внутренний DDict из buffer dict, который будет использоваться для распаковки всех будущих frame. Словарь остается действительным для всех будущих frame до тех пор, пока он не будет явно недействителен или пока не будет загружен новый словарь.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()). Особенность: добавление словаря размера NULL (или 0) делает недействительным любой предыдущий словарь, то есть "return to no-dictionary mode". Загрузка любого словаря также удаляет справочную таблицу с несколькими DDict без отключения ZSTD_d_refMultipleDDicts.

  Примечание 1: Загрузка словаря включает в себя создание таблиц, что оказывает существенное влияние на использование CPU и задержку. Для компенсации стоимости рекомендуется использовать "load once, use many times". Примечание.

  Содержимое 2 :`dict`  будет скопировано внутри системы, поэтому `dict` можно будет освободить после загрузки. Вместо этого используйте ZSTD_DCtx_loadDictionary_byReference() для ссылки на содержимое словаря. Примечание 3: используйте ZSTD_DCtx_loadDictionary_advanced(), чтобы контролировать загрузку и интерпретацию содержимого словаря.

  **Форма вызова [`ZSTD_DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15047):**

  ```lm2
  archive\zstd\DCtx_loadDictionary(input_dctx input_dict input_dictSize)
  ```

  **Реализация C:** [zstd.c:44918](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44918)

  Источник: [zstd.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1208) · [Адаптер LMX: archive.lm2:15028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15028) · [zstd.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1225) · [Адаптер LMX: archive.lm2:15028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15028)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_cc837f674d445e3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1225 (zstd: ZSTD_DCtx_loadDictionary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1225) · [Адаптер LMX: archive.lm2:15028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15028)

- [`archive\DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15131)

  Требуется v1.6.0+ То же, что и ZSTD_DCtx_loadDictionary(), но дает прямой контроль над тем, как загружать словарь (путем копирования? по ссылке?) и как его интерпретировать (автоматически? принудительный необработанный режим? только полный режим?).

  **Форма вызова [`ZSTD_DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15131):**

  ```lm2
  archive\zstd\DCtx_loadDictionary_advanced(input_dctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  **Реализация C:** [zstd.c:44894](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44894)

  Источник: [zstd.h:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1227) · [Адаптер LMX: archive.lm2:15114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15114) · [zstd.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1232) · [Адаптер LMX: archive.lm2:15114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15114)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_7ce5520a8506281b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1232 (zstd: ZSTD_DCtx_loadDictionary_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1232) · [Адаптер LMX: archive.lm2:15114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15114)

- [`archive\DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L15253)

  Требуется v1.4.0+ Ссылка на подготовленный словарь, который будет использоваться для распаковки следующих frame. В режиме одиночного DDict словарь остается активным для распаковки будущих frame с использованием того же DCtx.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
  Специально: ссылка на NULL DDict означает "return to no-dictionary mode".
  Примечание. 2: DDict только что упоминается, срок его службы должен пережить его использование из DCtx.

  **Форма вызова [`ZSTD_DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L15253):**

  ```lm2
  archive\zstd\DCtx_refDDict(input_dctx input_ddict)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При вызове с включенным ZSTD_d_refMultipleDDicts повторные вызовы этой function будут сохранять ссылки DDict в таблице, а DDict, используемый для распаковки, будет определен во время распаковки в соответствии с dict ID в frame.
  memory для таблицы выделяется при первом вызове refDDict. Таблица освобождается с помощью ZSTD_DCtx_refDDict(dctx, NULL), ZSTD_DCtx_reset() с ZSTD_reset_parameters или ZSTD_reset_session_and_parameters, любым вызовом ZSTD_DCtx_loadDictionary() или ZSTD_DCtx_refPrefix(), отключением режима нескольких DDict и ZSTD_freeDCtx().

  Отключение режима Multiple-DDict освобождает все словарные ссылки из набора; ни один словарь из набора не сохраняется для последующей распаковки. Ссылка на DDict делает недействительным любой ранее загруженный словарь или префикс.

  При вызове с отключенным ZSTD_d_refMultipleDDicts (по умолчанию) будет управляться только один словарь и эффективно ссылаться на любой предыдущий словарь "discards".

  </details>

  **Реализация C:** [zstd.c:44978](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44978)

  Источник: [zstd.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1234) · [Адаптер LMX: archive.lm2:15241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15241) · [zstd.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1258) · [Адаптер LMX: archive.lm2:15241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15241)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_32a0586a4f99cba0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1258 (zstd: ZSTD_DCtx_refDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1258) · [Адаптер LMX: archive.lm2:15241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15241)

- [`archive\createCDict`](../../docs/core_catalog/bindings/archive.lm2#L14344)

  При сжатии нескольких сообщений или блоков с использованием одного и того же словаря рекомендуется обрабатывать словарь только один раз, поскольку это дорогостоящая операция. ZSTD_createCDict() создаст состояние на основе словаря. Полученное состояние можно использовать для будущих операций сжатия с очень ограниченными затратами на запуск.

  **Фрагмент исходного примера:**

  ```c
  static ZSTD_CDict* createCDict_orDie(const char* dictFileName, int cLevel)
  {
      size_t dictSize;
      printf("loading dictionary %s \n", dictFileName);
      void* const dictBuffer = mallocAndLoadFile_orDie(dictFileName, &dictSize);
      ZSTD_CDict* const cdict = ZSTD_createCDict(dictBuffer, dictSize, cLevel);
      CHECK(cdict != NULL, "ZSTD_createCDict() failed!");
      free(dictBuffer);
      return cdict;
  }


  static void compress(const char* fname, const char* oname, const ZSTD_CDict* cdict)
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L14344):**

  ```lm2
  archive\zstd\createCDict(input_dictBuffer input_dictSize input_compressionLevel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При сжатии нескольких сообщений или блоков с использованием одного и того же словаря рекомендуется обрабатывать словарь только один раз, поскольку это дорогостоящая операция. ZSTD_createCDict() создаст состояние на основе словаря. Полученное состояние можно использовать для будущих операций сжатия с очень ограниченными затратами на запуск.

  ZSTD_CDict может быть создан один раз и использоваться несколькими thread одновременно, поскольку его использование доступно read-only. может быть выпущен после создания ZSTD_CDict, поскольку его содержимое копируется в CDict. Примечание 1: рассмотрите экспериментальную function `ZSTD_createCDict_byReference()`, если вы предпочитаете не дублировать контент @dictBuffer. Примечание 2: ZSTD_CDict может быть создан из пустого @dictBuffer, и в этом случае единственное, что он транспортирует, — это @compressionLevel.

  Это может быть полезно в конвейере, использующем исключительно ZSTD_compress_usingCDict(), ожидающем parameter ZSTD_CDict с любыми данными, в том числе без известного словаря.

  </details>

  **Реализация C:** [zstd.c:29307](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29307)

  Источник: [zstd.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1022) · [Адаптер LMX: archive.lm2:14331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14331) · [zstd.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1034) · [Адаптер LMX: archive.lm2:14331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14331)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_06471215fc1afac5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1034 (zstd: ZSTD_createCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1034) · [Адаптер LMX: archive.lm2:14331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14331)

- [`archive\createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14306)

  **Форма вызова [`ZSTD_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14306):**

  ```lm2
  archive\zstd\createCDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams input_customMem)
  ```

  **Реализация C:** [zstd.c:29215](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29215)

  Источник: [zstd.h:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1965) · [Адаптер LMX: archive.lm2:14289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14289)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b6bcc1abbb1b473e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1965 (zstd: ZSTD_createCDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1965) · [Адаптер LMX: archive.lm2:14289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14289)

- [`archive\createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L14284)

  Этот API является временным и, как ожидается, изменится или исчезнет в будущем!

  **Форма вызова [`ZSTD_createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L14284):**

  ```lm2
  archive\zstd\createCDict_advanced2(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cctxParams input_customMem)
  ```

  **Реализация C:** [zstd.c:29292](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29292)

  Источник: [zstd.h:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1988) · [Адаптер LMX: archive.lm2:14266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14266) · [zstd.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1991) · [Адаптер LMX: archive.lm2:14266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14266)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_5af12ec3d6fa4b3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1991 (zstd: ZSTD_createCDict_advanced2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1991) · [Адаптер LMX: archive.lm2:14266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14266)

- [`archive\createDDict`](../../docs/core_catalog/bindings/archive.lm2#L14107)

  Создайте обработанный словарь, готовый начать операцию распаковки без задержки при запуске. dictBuffer можно освободить после создания DDict, поскольку его содержимое копируется внутри DDict.

  **Фрагмент исходного примера:**

  ```c
  static ZSTD_DDict* createDict_orDie(const char* dictFileName)
  {
      size_t dictSize;
      printf("loading dictionary %s \n", dictFileName);
      void* const dictBuffer = mallocAndLoadFile_orDie(dictFileName, &dictSize);
      ZSTD_DDict* const ddict = ZSTD_createDDict(dictBuffer, dictSize);
      CHECK(ddict != NULL, "ZSTD_createDDict() failed!");
      free(dictBuffer);
      return ddict;
  }

  static void decompress(const char* fname, const ZSTD_DDict* ddict)
  {
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_createDDict`](../../docs/core_catalog/bindings/archive.lm2#L14107):**

  ```lm2
  archive\zstd\createDDict(input_dictBuffer input_dictSize)
  ```

  **Реализация C:** [zstd.c:42976](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42976)

  Источник: [zstd.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1055) · [Адаптер LMX: archive.lm2:14098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14098) · [zstd.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1058) · [Адаптер LMX: archive.lm2:14098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14098)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6a8ab66afd95b092).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1058 (zstd: ZSTD_createDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1058) · [Адаптер LMX: archive.lm2:14098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14098)

- [`archive\createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14326)

  **Форма вызова [`ZSTD_createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14326):**

  ```lm2
  archive\zstd\createDDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_customMem)
  ```

  **Реализация C:** [zstd.c:42960](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42960)

  Источник: [zstd.h:1998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1998) · [Адаптер LMX: archive.lm2:14311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14311)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d7e3c880dff31b96).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1998 (zstd: ZSTD_createDDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1998) · [Адаптер LMX: archive.lm2:14311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14311)

- [`archive\estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15803)

  ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() будет делать ставку на то, что размер src равен "small", а содержимое копируется, например ZSTD_createCDict(). ZSTD_estimateCDictSize_advanced() , что позволяет точно контролировать parameter сжатия, например ZSTD_createCDict_advanced(). Эти оценки возвращают error code, если dictSize слишком велик. Проверьте результат с помощью ZSTD_isError(). Примечание. Словари, созданные по ссылке (`ZSTD_dlm_byRef`), логически меньше.

  **Форма вызова [`ZSTD_estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15803):**

  ```lm2
  archive\zstd\estimateCDictSize(input_dictSize input_compressionLevel)
  ```

  **Реализация C:** [zstd.c:29109](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29109)

  Источник: [zstd.h:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1884) · [Адаптер LMX: archive.lm2:15792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15792) · [zstd.h:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1891) · [Адаптер LMX: archive.lm2:15792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15792)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_7b98909dc81e2d4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1891 (zstd: ZSTD_estimateCDictSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1891) · [Адаптер LMX: archive.lm2:15792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15792)

- [`archive\estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15774)

  **Форма вызова [`ZSTD_estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15774):**

  ```lm2
  archive\zstd\estimateCDictSize_advanced(input_dictSize input_cParams input_dictLoadMethod)
  ```

  **Реализация C:** [zstd.c:29096](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29096)

  Источник: [zstd.h:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1892) · [Адаптер LMX: archive.lm2:15764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15764)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_5af7d6123f171e3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1892 (zstd: ZSTD_estimateCDictSize_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1892) · [Адаптер LMX: archive.lm2:15764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15764)

- [`archive\estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15787)

  **Форма вызова [`ZSTD_estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15787):**

  ```lm2
  archive\zstd\estimateDDictSize(input_dictSize input_dictLoadMethod)
  ```

  **Реализация C:** [zstd.c:43030](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43030)

  Источник: [zstd.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1893) · [Адаптер LMX: archive.lm2:15779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15779)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e774c65661fac9f3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1893 (zstd: ZSTD_estimateDDictSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1893) · [Адаптер LMX: archive.lm2:15779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15779)

- [`archive\freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L15982)

  function освобождает memory, выделенную ZSTD_createCDict(). Если передается pointer NULL, никакая операция не выполняется.

  **Фрагмент исходного примера:**

  ```c
          char* const outFilename = createOutFilename_orDie(inFilename);
          compress(inFilename, outFilename, dictPtr);
          free(outFilename);
      }

      ZSTD_freeCDict(dictPtr);
      printf("All %u files compressed. \n", argc-2);
      return 0;
  }
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L15982):**

  ```lm2
  archive\zstd\freeCDict(input_CDict)
  ```

  **Реализация C:** [zstd.c:29329](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29329)

  Источник: [zstd.h:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1037) · [Адаптер LMX: archive.lm2:15976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15976) · [zstd.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1040) · [Адаптер LMX: archive.lm2:15976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15976)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b8f26b19fb621e5a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1040 (zstd: ZSTD_freeCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1040) · [Адаптер LMX: archive.lm2:15976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15976)

- [`archive\freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L16038)

  function освобождает memory, выделенную с помощью ZSTD_createDDict(). Если передается pointer NULL, никакая операция не выполняется.

  **Фрагмент исходного примера:**

  ```c
      ZSTD_DDict* const dictPtr = createDict_orDie(dictName);

      int u;
      for (u=1; u<argc-1; u++) decompress(argv[u], dictPtr);

      ZSTD_freeDDict(dictPtr);
      printf("All %u files correctly decoded (in memory) \n", argc-2);
      return 0;
  }
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L16038):**

  ```lm2
  archive\zstd\freeDDict(input_ddict)
  ```

  **Реализация C:** [zstd.c:43017](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43017)

  Источник: [zstd.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1067) · [Адаптер LMX: archive.lm2:16032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16032) · [zstd.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1070) · [Адаптер LMX: archive.lm2:16032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16032)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8194a25f0ec8d847).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1070 (zstd: ZSTD_freeDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1070) · [Адаптер LMX: archive.lm2:16032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16032)

- [`archive\initCStream_usingCDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d73c0b39a455dd4a)

  **Форма вызова `ZSTD_initCStream_usingCDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29614](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29614)

  Источник: [zstd.h:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2765) · [Описание LMX: archives_zstd.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-215)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d73c0b39a455dd4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2765 (zstd: ZSTD_initCStream_usingCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2765) · [Описание LMX: archives_zstd.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-215)

- [`archive\initCStream_usingCDict_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a2f606ed3fcaf549)

  **Форма вызова `ZSTD_initCStream_usingCDict_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29600](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29600)

  Источник: [zstd.h:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2781) · [Описание LMX: archives_zstd.lmx:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-216)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a2f606ed3fcaf549).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2781 (zstd: ZSTD_initCStream_usingCDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2781) · [Описание LMX: archives_zstd.lmx:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-216)

- [`archive\initCStream_usingDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cc19338a9fd0065e)

  **Форма вызова `ZSTD_initCStream_usingDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29645](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29645)

  Источник: [zstd.h:2732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2732) · [Описание LMX: archives_zstd.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_cc19338a9fd0065e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2732 (zstd: ZSTD_initCStream_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2732) · [Описание LMX: archives_zstd.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-217)

- [`archive\initDStream_usingDDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_db92c717ae962271)

  **Форма вызова `ZSTD_initDStream_usingDDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:44959](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44959)

  Источник: [zstd.h:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2864) · [Описание LMX: archives_zstd.lmx:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-219)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_db92c717ae962271).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2864 (zstd: ZSTD_initDStream_usingDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2864) · [Описание LMX: archives_zstd.lmx:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-219)

- [`archive\initDStream_usingDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf58228fbdd4a13d)

  **Форма вызова `ZSTD_initDStream_usingDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:44939](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44939)

  Источник: [zstd.h:2853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2853) · [Описание LMX: archives_zstd.lmx:220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-220)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_bf58228fbdd4a13d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2853 (zstd: ZSTD_initDStream_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2853) · [Описание LMX: archives_zstd.lmx:220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-220)

- [`archive\initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L15610)

  **Форма вызова [`ZSTD_initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L15610):**

  ```lm2
  archive\zstd\initStaticCDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams)
  ```

  **Реализация C:** [zstd.c:29355](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29355)

  Источник: [zstd.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1925) · [Адаптер LMX: archive.lm2:15589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15589) · [zstd.c:29349](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29349)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fa5375ef900d0d39).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1925 (zstd: ZSTD_initStaticCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1925) · [Адаптер LMX: archive.lm2:15589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15589)

- [`archive\initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L15632)

  **Форма вызова [`ZSTD_initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L15632):**

  ```lm2
  archive\zstd\initStaticDDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  **Реализация C:** [zstd.c:42993](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42993)

  Источник: [zstd.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1932) · [Адаптер LMX: archive.lm2:15615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15615)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c4f5334b719e9e88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1932 (zstd: ZSTD_initStaticDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1932) · [Адаптер LMX: archive.lm2:15615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15615)

- [`archive\sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L16115)

  **Форма вызова [`ZSTD_sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L16115):**

  ```lm2
  archive\zstd\sizeof_CDict(input_cdict)
  ```

  <a id="worked-capi_8fe3f13389cb8466"></a>
  **Пример на LMX · `ZSTD_sizeof_CDict`**

  Сравним результат `sizeof_CDict` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := archive\zstd\sizeof_CDict(cdict)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [zstd.c:29115](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29115)

  Источник: [zstd.h:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1310) · [Адаптер LMX: archive.lm2:16110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16110)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8fe3f13389cb8466).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1310 (zstd: ZSTD_sizeof_CDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1310) · [Адаптер LMX: archive.lm2:16110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16110)

- [`archive\sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L16157)

  **Форма вызова [`ZSTD_sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L16157):**

  ```lm2
  archive\zstd\sizeof_DDict(input_ddict)
  ```

  **Реализация C:** [zstd.c:43038](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43038)

  Источник: [zstd.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1311) · [Адаптер LMX: archive.lm2:16152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16152)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_072bdc2ab5be510c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1311 (zstd: ZSTD_sizeof_DDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1311) · [Адаптер LMX: archive.lm2:16152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16152)

- [`archive\CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14502)

  То же, что ZSTD_CCtx_loadDictionary(), но используется ссылка на содержимое словаря, а не копирование в CCtx. Это экономит немного memory, но также требует, чтобы `dict` переживал свое использование в `cctx`.

  **Форма вызова [`ZSTD_CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14502):**

  ```lm2
  archive\zstd\CCtx_loadDictionary_byReference(input_cctx input_dict input_dictSize)
  ```

  **Реализация C:** [zstd.c:24904](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24904)

  Источник: [zstd.h:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2086) · [Адаптер LMX: archive.lm2:14472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14472) · [zstd.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2089) · [Адаптер LMX: archive.lm2:14472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14472)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a586a20ce5d40c8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2089 (zstd: ZSTD_CCtx_loadDictionary_byReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2089) · [Адаптер LMX: archive.lm2:14472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14472)

- [`archive\DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L15057)

  То же, что ZSTD_DCtx_loadDictionary(), но ссылается на содержимое `dict`, а не копирует его в `dctx`. Это экономит memory, если `dict` остается. Однако крайне важно, чтобы `dict` оставался доступным (и неизмененным) во время использования, поэтому он должен пережить распаковку.

  **Форма вызова [`ZSTD_DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L15057):**

  ```lm2
  archive\zstd\DCtx_loadDictionary_byReference(input_dctx input_dict input_dictSize)
  ```

  **Реализация C:** [zstd.c:44913](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44913)

  Источник: [zstd.h:2525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2525) · [Адаптер LMX: archive.lm2:15028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15028) · [zstd.h:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2530) · [Адаптер LMX: archive.lm2:15028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15028)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c96cee22f3ba266f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2530 (zstd: ZSTD_DCtx_loadDictionary_byReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2530) · [Адаптер LMX: archive.lm2:15028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15028)

- [`archive\createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14354)

  Создание обобщенного словаря для сжатия. Содержимое словаря просто ссылается на него, а не дублируется. Как следствие, `dictBuffer` **должен** пережить CDict, а его содержимое должно оставаться неизменным на протяжении всего времени существования CDict. примечание: эквивалент ZSTD_createCDict_advanced(), с dictLoadMethod==ZSTD_dlm_byRef

  **Форма вызова [`ZSTD_createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14354):**

  ```lm2
  archive\zstd\createCDict_byReference(input_dictBuffer input_dictSize input_compressionLevel)
  ```

  **Реализация C:** [zstd.c:29318](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29318)

  Источник: [zstd.h:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2009) · [Адаптер LMX: archive.lm2:14331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14331) · [zstd.h:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2015) · [Адаптер LMX: archive.lm2:14331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14331)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_64643ee7b93df014).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2015 (zstd: ZSTD_createCDict_byReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2015) · [Адаптер LMX: archive.lm2:14331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14331)

- [`archive\createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14116)

  Требуется v1.6.0+. Создайте готовый словарь, готовый начать операцию распаковки без задержки при запуске. Содержимое словаря имеет ссылку и поэтому остается в dictBuffer. Важно, чтобы dictBuffer переживал DDict, он должен оставаться доступным для чтения на протяжении всего времени существования DDict.

  **Форма вызова [`ZSTD_createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14116):**

  ```lm2
  archive\zstd\createDDict_byReference(input_dictBuffer input_dictSize)
  ```

  **Реализация C:** [zstd.c:42986](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42986)

  Источник: [zstd.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1060) · [Адаптер LMX: archive.lm2:14098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14098) · [zstd.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1065) · [Адаптер LMX: archive.lm2:14098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14098)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_5b939b11f335548d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1065 (zstd: ZSTD_createDDict_byReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1065) · [Адаптер LMX: archive.lm2:14098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14098)

### Описание кадра и блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcBuffer`, `inStream` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dstCapacity`, `dst`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `p`, `cctx`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `zfhPtr`, `magicVariant`, `frameInfoPtr`, `frameInfo`, `header`, `headerSizeRes`, `blockSizeID`, `format` | Описание кадра или заголовка, в которое читатель помещает параметры формата; идентификатор размера блока и вариант заголовка выбирают нужный режим. |

- [`archive\LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L1733)

  Когда данные необходимо сгенерировать и отправить немедленно, не дожидаясь полного заполнения блока, можно вызвать LZ4_flush(). Он немедленно сжимает любые данные, буферизованные в cctx. Каждый вызов заполняет dstBuffer или завершает сброс (v1.11.0+): хотя он возвращает dstCapacity, вывод может остаться: снова вызовите LZ4F_flush() с любым dstCapacity.

  **Результат:** : количество byte, записанных в dstBuffer (может быть равно нулю, если в cctx нет данных) или error code в случае сбоя (что можно проверить с помощью LZ4F_isError())
  dstCapacity == 0  отклонено (LZ4F_ERROR_dstCapacity_tooSmall), когда вывод остается без изменения frame.
  LZ4F_flush() требует наличия текущего frame.

  **Форма вызова [`LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L1733):**

  ```lm2
  archive\lz4\LZ4F_flush(input_cctx input_dstBuffer input_dstCapacity input_cOptPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда данные необходимо сгенерировать и отправить немедленно, не дожидаясь полного заполнения блока, можно вызвать LZ4_flush(). Он немедленно сжимает любые данные, буферизованные в cctx. Каждый вызов заполняет dstBuffer или завершает сброс (v1.11.0+): хотя он возвращает dstCapacity, вывод может остаться: снова вызовите LZ4F_flush() с любым dstCapacity.

  В однопоточном режиме один вызов завершает сброс, когда dstCapacity >= LZ4F_compressBound(0, prefsPtr). . Первый вызов сжимает буферизованный ввод: после его возврата ввод больше не читается (см. LZ4F_srcStableUntilFlush).

  LZ4F_compressUpdate()  может следовать за неполным сбросом: оставшийся вывод идет первым. `cOptPtr` не является обязательным: можно предоставить NULL, все параметры будут установлены по умолчанию.

  LZ4F_flush() :
  Если сжатые данные нужно отправить сразу, не ожидая заполнения block,
  вызовите LZ4F_flush(): он немедленно сожмёт оставшиеся данные в LZ4F_cctx. Call заполняет @dstBuffer либо завершает flush:
  пока он возвращает @dstCapacity, могут оставаться output data; вызовите LZ4F_flush() снова. Первый call задаёт flush point: входные данные, сохранённые в cctx, сжимаются (все jobs завершены).

  Результатом работы function является количество byte, записанных в dstBuffer. Оно может быть нулевым, это означает, что в LZ4F_cctx не осталось данных.
  function выводит error code в случае сбоя (можно проверить с помощью LZ4F_isError()). Один вызов завершает сброс, когда dstCapacity >= LZ4F_compressBound(0, preferencesPtr).
  dstCapacity == 0  отклонен (dstCapacity_tooSmall), когда есть что-то для сброса, без изменения frame.

  LZ4F_compressOptions_t* не является обязательным: NULL является допустимым argument.

  </details>

  **Реализация C:** [lz4frame.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2619)

  Источник: [lz4frame.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2606) · [lz4frame.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-434) · [Адаптер LMX: archive.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1696)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_ec3c95732054f619).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:448 (lz4: LZ4F_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-448) · [Адаптер LMX: archive.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1696)

- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L1008)

  **Результат:** , в скалярном format (size_t), максимальный размер блока, связанный с @blockSizeID, или error code (можно проверить с помощью LZ4F_isError()), если @blockSizeID недействителен.

  **Форма вызова [`LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L1008):**

  ```lm2
  archive\lz4\LZ4F_getBlockSize(input_blockSizeID)
  ```

  **Реализация C:** [lz4frame.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-411)

  Источник: [lz4frame.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-821) · [Адаптер LMX: archive.lm2:1001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1001) · [lz4frame.h:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-826) · [Адаптер LMX: archive.lm2:1001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1001)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_b5fdfcd9b267dfe1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:826 (lz4: LZ4F_getBlockSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-826) · [Адаптер LMX: archive.lm2:1001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1001)

- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L1784)

  Эта function извлекает parameter frame (макс. blockSize, dictID, etc.). Его использование не является обязательным: пользователь также может напрямую вызвать LZ4F_decompress().

  **Результат:** : подсказка о том, сколько byte srcSize ожидает LZ4F_decompress() для следующего вызова, или error code, который можно проверить с помощью LZ4F_isError().
  примечание 1: в случае ошибки dctx не изменяется. Операцию декодирования можно безопасно возобновить с самого начала.
  Примечание 2: parameter frame *копируются* в уже выделенную structure LZ4F_frameInfo_t.

  : подсказка о том, сколько byte srcSize ожидает LZ4F_decompress() для следующего вызова, или error code, который можно проверить с помощью LZ4F_isError(). Примечание 1 : в случае ошибки dctx не изменяется. Операции декодирования могут возобновиться с того места, где они были остановлены.
  Примечание 2: parameter frame *копируются* в уже выделенную structure LZ4F_frameInfo_t.

  **Форма вызова [`LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L1784):**

  ```lm2
  archive\lz4\LZ4F_getFrameInfo(input_dctx input_frameInfoPtr input_srcBuffer input_srcSizePtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Извлеченная информация заполнит существующую structure LZ4F_frameInfo_t.
  Это может быть полезно для целей выделения и идентификации словаря.

  LZ4F_getFrameInfo() может работать в следующих ситуациях:

  1) В начале нового frame, перед любым вызовом LZ4F_decompress().
  Он будет декодировать заголовок из `srcBuffer`, используя заголовок и запуская процесс декодирования.

  Размер ввода должен быть достаточно большим, чтобы вместить полный заголовок frame.
  Размер заголовка frame можно узнать заранее с помощью LZ4F_headerSize().
  Размер заголовка frame является переменным, но гарантированно составляет >= LZ4F_HEADER_SIZE_MIN byte и не более <= LZ4F_HEADER_SIZE_MAX byte.
  Следовательно, слепое предоставление byte LZ4F_HEADER_SIZE_MAX или более всегда будет работать.
  Разрешено предоставлять больше входных данных, чем размер заголовка, LZ4F_getFrameInfo() будет использовать только заголовок.

  Если размер входных данных недостаточно велик, то есть меньше размера заголовка, function завершится ошибкой и вернет error code.

  2) После начала декодирования можно в любое время вызвать LZ4F_getFrameInfo() для извлечения уже декодированных parameter frame, хранящихся в dctx.

  Обратите внимание: если декодирование едва началось и еще не прочитано достаточно информации для декодирования заголовка, LZ4F_getFrameInfo() завершится неудачей.

  Количество byte, использованных из srcBuffer, будет обновлено в *srcSizePtr (обязательно <= исходное значение).
  LZ4F_getFrameInfo() потребляет byte только тогда, когда декодирование еще не началось и когда декодирование заголовка прошло успешно.
  Затем декомпрессия должна возобновиться с (srcBuffer + *srcSizePtr).

  LZ4F_getFrameInfo() :
  . Эта function извлекает parameter frame (макс. blockSize, контрольную сумму frame и т. д.).
  Использование не является обязательным. Целью является предоставление соответствующей информации для целей распределения.
  Эта function работает в ситуациях 2:
  - В начале нового frame, в этом случае он декодирует эту информацию из `srcBuffer` и запустит процесс декодирования.
  Объем предоставленных входных данных должен быть достаточно большим для успешного декодирования заголовка frame.
  Размер заголовка является переменным, но гарантированно будет <= LZ4F_HEADER_SIZE_MAX byte. Можно предоставить больше входных данных, чем этот минимум.
  - После начала декодирования. В этом случае входные данные не считываются, parameter frame извлекаются из dctx.
  Количество byte, использованных из srcBuffer, будет обновлено в пределах *srcSizePtr (обязательно <= исходное значение).
  Декомпрессия должна возобновиться с (srcBuffer + *srcSizePtr).

  </details>

  **Реализация C:** [lz4frame.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2961)

  Источник: [lz4frame.c:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2946) · [lz4frame.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-523) · [Адаптер LMX: archive.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1762)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_81734c5f1e7c9f60).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:567 (lz4: LZ4F_getFrameInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-567) · [Адаптер LMX: archive.lm2:1762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1762)

- [`archive\LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L1536)

  v1.9.0+ Укажите размер заголовка frame, начинающийся с `src`. `srcSize` , который должен быть >= LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH, чего достаточно для декодирования длины заголовка.

  **Результат:** : размер заголовка frame или error code, который можно проверить с помощью LZ4F_isError(). Примечание. Размер заголовка frame является переменным, но гарантированно будет
  >= LZ4F_HEADER_SIZE_MIN byte и <= LZ4F_HEADER_SIZE_MAX byte.

  : размер заголовка frame или error code, который можно проверить с помощью LZ4F_isError().

  **Форма вызова [`LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L1536):**

  ```lm2
  archive\lz4\LZ4F_headerSize(input_src input_srcSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LZ4F_headerSize() :

  </details>

  **Реализация C:** [lz4frame.c:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2920)

  Источник: [lz4frame.c:2916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2916) · [lz4frame.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-512) · [Адаптер LMX: archive.lm2:1524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1524)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f89a1e927bcd6da3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:521 (lz4: LZ4F_headerSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-521) · [Адаптер LMX: archive.lm2:1524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1524)

- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L1873)

  v1.11.0+ Подготавливает @dctx к декодированию frame, начиная с одного из его блоков, а не с его начала. Типичным вариантом использования является произвольный доступ с использованием информации, записанной во время предыдущего прохода декодирования.

  **Результат:** : 0 или error code (можно проверить с помощью LZ4F_isError())

  **Форма вызова [`LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L1873):**

  ```lm2
  archive\lz4\LZ4F_resumeFrame(input_dctx input_frameInfo input_decodedPos input_dict input_dictSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  v1.11.0+ Подготавливает @dctx к декодированию frame, начиная с одного из его блоков, а не с его начала. Типичным вариантом использования является произвольный доступ с использованием информации, записанной во время предыдущего прохода декодирования.

  Начало блока можно определить, предоставив LZ4F_decompress() именно указанный объем входных данных: декодирование затем прекращается сразу после заголовка блока (блок начинается в начале этого заголовка). : parameter frame, предоставленные LZ4F_getFrameInfo(). : положение блока в декодированном содержимом frame. , @dictSize: данные, на которые может ссылаться блок, которые должны быть сохранены во время предыдущего прохода декодирования: - связанные блоки: копия (до) 64 KB , декодированная непосредственно перед блоком.

  Если декодировано меньше 64 KB , им должен предшествовать конец словаря frame, если таковой имеется. Сохранение 64 KB  за точку возобновления — это стоимость произвольного доступа внутри frame с использованием связанных блоков. - независимые блоки: словарь фрейма, если он есть, или NULL. Никакой истории не нужно. должен оставаться доступным до конца frame.

  Затем предоставьте LZ4F_decompress() сжатые данные, начиная с заголовка блока. Контрольные суммы блоков и размер содержимого остаются проверенными, но контрольная сумма содержимого, охватывающая весь frame, пропускается. Любое декодирование, выполняемое в @dctx, прекращается.

  LZ4F_resumeFrame() :
  см. lz4frame.h (раздел static)

  </details>

  **Реализация C:** [lz4frame.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-3600)

  Источник: [lz4frame.c:3598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-3598) · [lz4frame.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-850) · [Адаптер LMX: archive.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1852)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_50eaa9b6efe028c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:870 (lz4: LZ4F_resumeFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-870) · [Адаптер LMX: archive.lm2:1852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1852)

- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L7051)

  byte *MatchFinder_GetPointerToCurrentPos(CMatchFinder *p);

  **Форма вызова [`MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L7051):**

  ```lm2
  archive\lzma_sdk\MatchFinder_MoveBlock(input_p)
  ```

  Источник: [LzFind.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-68) · [Адаптер LMX: archive.lm2:7026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7026) · [LzFind.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-69) · [Адаптер LMX: archive.lm2:7026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7026)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2f61eaf6328d196d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L6003)

  **Форма вызова [`XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L6003):**

  ```lm2
  archive\lzma_sdk\XzBlock_Parse(input_p input_header)
  ```

  Источник: [Xz.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-58) · [Адаптер LMX: archive.lm2:5995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5995) · [Xz.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-51) · [Адаптер LMX: archive.lm2:5995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5995)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_384306a894335c5d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L5990)

  **Форма вызова [`XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L5990):**

  ```lm2
  archive\lzma_sdk\XzBlock_ReadHeader(input_p input_inStream input_isIndex input_headerSizeRes)
  ```

  Источник: [Xz.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-59) · [Адаптер LMX: archive.lm2:5978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5978) · [Xz.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-51) · [Адаптер LMX: archive.lm2:5978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5978)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b5a103ed4d363a4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L7536)

  **Форма вызова [`Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L7536):**

  ```lm2
  archive\lzma_sdk\Xzs_GetNumBlocks(input_p)
  ```

  Источник: [Xz.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-149) · [Адаптер LMX: archive.lm2:7530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7530) · [Xz.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-138) · [Адаптер LMX: archive.lm2:7530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7530)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b4022215fd42b336).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14174)

  **Форма вызова [`ZSTD_estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14174):**

  ```lm2
  archive\zstd\estimateDStreamSize_fromFrame(input_src input_srcSize)
  ```

  **Реализация C:** [zstd.c:45208](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45208)

  Источник: [zstd.h:1882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1882) · [Адаптер LMX: archive.lm2:14157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14157)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a522d9c627454efb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1882 (zstd: ZSTD_estimateDStreamSize_fromFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1882) · [Адаптер LMX: archive.lm2:14157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14157)

- [`archive\frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14195)

  srcSize должен быть достаточно большим, то есть >= ZSTD_FRAMEHEADERSIZE_PREFIX.

  **Результат:** : размер заголовка frame или error code (если srcSize слишком мал)

  **Форма вызова [`ZSTD_frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14195):**

  ```lm2
  archive\zstd\frameHeaderSize(input_src input_srcSize)
  ```

  <a id="worked-capi_d0600b77263e088d"></a>
  **Пример на LMX · `ZSTD_frameHeaderSize`**

  Перед разбором первого блока кадра Zstandard найдём смещение сразу за заголовком.

  ```lm2
  size_t: headerBytes := archive\zstd\frameHeaderSize(source sourceBytes)
  uint: failed := archive\zstd\isError(headerBytes)
  if: failed = 0
      size_t: firstBlockOffset := headerBytes
  ```

  Смещение отсчитывается от начала кадра. Если передано слишком мало байтов, функция вернёт код ошибки, который нельзя использовать как смещение.

  **Реализация C:** [zstd.c:43578](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43578)

  Источник: [zstd.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1594) · [Адаптер LMX: archive.lm2:14157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14157) · [zstd.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1598) · [Адаптер LMX: archive.lm2:14157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14157)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d0600b77263e088d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1598 (zstd: ZSTD_frameHeaderSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1598) · [Адаптер LMX: archive.lm2:14157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14157)

- [`archive\getBlockSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6d220f0cceac8118)

  **Форма вызова `ZSTD_getBlockSize`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:28410](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28410)

  Источник: [zstd.h:3283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3283) · [Описание LMX: archives_zstd.lmx:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-197)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6d220f0cceac8118).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3283 (zstd: ZSTD_getBlockSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3283) · [Описание LMX: archives_zstd.lmx:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-197)

- [`archive\getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L14261)

  Возвращает размер распакованного содержимого, хранящегося в заголовке frame ZSTD.

  **Результат:** Распакованный размер в byte, если значение доступно в заголовке frame.
  ZSTD_CONTENTSIZE_UNKNOWN frame не кодирует распакованный размер (типичный для потоковой передачи).
  ZSTD_CONTENTSIZE_ERROR Произошла ошибка (например, неверный магический номер, `srcSize` слишком мал).

  **Фрагмент исходного примера:**

  ```c
   * that it is always present. By default, zstd will write the content size
   * in the header when it is known. If you can't guarantee that the frame
   * content size is always written into the header, either use streaming
   * decompression, or ZSTD_decompressBound().
   */
  unsigned long long const rSize = ZSTD_getFrameContentSize(cBuff, cSize);
  CHECK(rSize != ZSTD_CONTENTSIZE_ERROR, "%s: not compressed by zstd!", fname);
  CHECK(rSize != ZSTD_CONTENTSIZE_UNKNOWN, "%s: original size unknown!", fname);

  void* const rBuff = malloc_orDie((size_t)rSize);

  /* Decompress.
   * If you are doing many decompressions, you may want to reuse the context
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L14261):**

  ```lm2
  archive\zstd\getFrameContentSize(input_src input_srcSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  начиная с: v1.3.0

  примечание: return value несовместимо с `ZSTD_isError()`. Примечание. return value 0 обозначает действительный, но пустой frame. frame с возможностью пропуска также сообщают 0. Примечание. field размера в распакованном виде является необязательным.

  Когда он отсутствует (function возвращает `ZSTD_CONTENTSIZE_UNKNOWN`), вызывающая сторона должна полагаться на потоковую распаковку или верхнюю границу, специфичную для приложения. Для `ZSTD_decompress()` требуется только верхняя граница, поэтому приложения могут применять свои собственные ограничения на блоки (например, 16 KB).
  примечание: распакованный размер гарантированно присутствует, когда сжатие выполнялось с помощью однопроходных API, таких как `ZSTD_compress()`, `ZSTD_compressCCtx()`, `ZSTD_compress_usingDict()`,  или `ZSTD_compress_usingCDict()`. Примечание.

  Размер распакованного файла представляет собой битовое значение 64 и может превышать адресное пространство системы. Используйте потоковую декомпрессию, когда значение слишком велико для материализации в непрерывной memory.
  предупреждение: при обработке ненадежных входных данных проверяйте возвращаемый размер на соответствие ограничениям приложения; злоумышленники могут подделать сколь угодно большую сумму.
  примечание: эта function заменяет `ZSTD_getDecompressedSize()`.

  </details>

  **Реализация C:** [zstd.c:43712](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43712)

  Источник: [zstd.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-179) · [Адаптер LMX: archive.lm2:14214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14214) · [zstd.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-205) · [Адаптер LMX: archive.lm2:14214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14214)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_13af5c9a3b508a69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:205 (zstd: ZSTD_getFrameContentSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-205) · [Адаптер LMX: archive.lm2:14214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14214)

  <a id="scenario-zstd-frame-size"></a>
  **Прочитать размер данных из кадра Zstandard**

  Сожмём 512 байтов, сохранив размер исходных данных в кадре. Перед распаковкой прочитаем его из заголовка.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"
  include: "../bindings/extensions/zstd.lm2"

  ZstdFrameSize:
      return: int
      run:
          [512]uchar: input
          [600]uchar: packed
          [512]uchar: restored
          size_t: i := 0
          while: i < 512
              input[i] := i % 17
              i += 1
          size_t: count := archive\zstd\compress(@packed[0] 600 @input[0] 512 3)
          if: archive\isError(count) != 0
              return: 1
          if: archive\getFrameContentSize(@packed[0] count) != 512
              return: 1
          if: archive\getFrameContentSize(@packed[0] 3) != ZstdNative\ZSTD_CONTENTSIZE_ERROR()
              return: 1
          size_t: decoded := archive\decompress(@restored[0] 512 @packed[0] count)
          if: archive\isError(decoded) != 0 || decoded != 512
              return: 1
          if: Standard\memcmp(@input[0] @restored[0] 512) != 0
              return: 1
          Standard\puts("zstd-frame-size: ok")
          return: 0
  ```

  Заголовок сообщает 512 байтов, а распакованный блок совпадает с исходным. Незавершённый заголовок распознаётся как ошибка, а не как нулевой размер.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-frame-size.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-frame-size.lm3&lang=ru&ref=main#line-1)

- [`archive\getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L15319)

  Требуется v1.6.0+ для декодирования заголовка frame в `zfhPtr` или требуется более крупный `srcSize`.

  **Результат:** : 0 => заголовок заполнен, `zfhPtr` заполнен правильно,
  >0 => `srcSize`  слишком мал, @return value — это желаемая сумма `srcSize`, `zfhPtr` не заполнен или error code, который можно проверить с помощью ZSTD_isError().

  **Форма вызова [`ZSTD_getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L15319):**

  ```lm2
  archive\zstd\getFrameHeader(input_zfhPtr input_src input_srcSize)
  ```

  **Реализация C:** [zstd.c:43702](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43702)

  Источник: [zstd.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-244) · [Адаптер LMX: archive.lm2:15306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15306) · [zstd.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-249) · [Адаптер LMX: archive.lm2:15306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15306)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a271e91beaeb99ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:249 (zstd: ZSTD_getFrameHeader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-249) · [Адаптер LMX: archive.lm2:15306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15306)

- [`archive\getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15337)

  то же, что ZSTD_getFrameHeader(), с добавленной возможностью выбора format (например, ZSTD_f_zstd1_magicless)

  **Форма вызова [`ZSTD_getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15337):**

  ```lm2
  archive\zstd\getFrameHeader_advanced(input_zfhPtr input_src input_srcSize input_format)
  ```

  **Реализация C:** [zstd.c:43590](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43590)

  Источник: [zstd.h:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1600) · [Адаптер LMX: archive.lm2:15324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15324) · [zstd.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1603) · [Адаптер LMX: archive.lm2:15324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15324)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_2346f1c391c9ea22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1603 (zstd: ZSTD_getFrameHeader_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1603) · [Адаптер LMX: archive.lm2:15324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15324)

- [`archive\getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L16079)

  сообщает, сколько данных было принято (прочитано из ввода), использовано (ввод фактически сжат) и произведено (выведено) для текущего frame. Примечание. (принято-потреблено) — это объем входных данных, буферизованных во внутренней буферизации, но еще не сжатых. Агрегирует прогресс внутри активных worker thread.

  **Форма вызова [`ZSTD_getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L16079):**

  ```lm2
  archive\zstd\getFrameProgression(input_cctx)
  ```

  **Реализация C:** [zstd.c:25481](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25481)

  Источник: [zstd.h:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2818) · [Адаптер LMX: archive.lm2:16071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16071) · [zstd.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2824) · [Адаптер LMX: archive.lm2:16071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16071)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_87f801e8240409ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2824 (zstd: ZSTD_getFrameProgression)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2824) · [Адаптер LMX: archive.lm2:16071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16071)

- [`archive\insertBlock`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_357cc420a044f45f)

  < вставить несжатый блок в историю `dctx`. Полезно для декомпрессии нескольких блоков.

  **Форма вызова `ZSTD_insertBlock`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:44029](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44029)

  Источник: [zstd.h:3289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3289) · [Описание LMX: archives_zstd.lmx:227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-227)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_357cc420a044f45f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3289 (zstd: ZSTD_insertBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3289) · [Описание LMX: archives_zstd.lmx:227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-227)

- [`archive\isFrame`](../../docs/core_catalog/bindings/archive.lm2#L14087)

  Сообщает, начинается ли содержимое `buffer` с допустимым идентификатором frame. Примечание. Идентификатор frame — это 4 byte. Если `size < 4`, @return всегда будет 0. Примечание 2: Идентификаторы устаревших frame считаются действительными только в том случае, если включена поддержка устаревших версий. Примечание 3: Идентификаторы frame с возможностью пропуска считаются действительными.

  **Форма вызова [`ZSTD_isFrame`](../../docs/core_catalog/bindings/archive.lm2#L14087):**

  ```lm2
  archive\zstd\isFrame(input_buffer input_size)
  ```

  **Реализация C:** [zstd.c:43528](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43528)

  Источник: [zstd.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2518) · [Адаптер LMX: archive.lm2:14077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14077) · [zstd.h:2523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2523) · [Адаптер LMX: archive.lm2:14077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14077)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e42cdb55c836df41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2523 (zstd: ZSTD_isFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2523) · [Адаптер LMX: archive.lm2:14077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14077)

- [`archive\isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14094)

  Сообщает, начинается ли содержимое `buffer` с допустимого идентификатора frame для пропускаемого frame.

  **Форма вызова [`ZSTD_isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14094):**

  ```lm2
  archive\zstd\isSkippableFrame(input_buffer input_size)
  ```

  **Реализация C:** [zstd.c:43545](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43545)

  Источник: [zstd.h:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1815) · [Адаптер LMX: archive.lm2:14077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14077) · [zstd.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1818) · [Адаптер LMX: archive.lm2:14077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14077)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9dad9af652a2116d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1818 (zstd: ZSTD_isSkippableFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1818) · [Адаптер LMX: archive.lm2:14077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14077)

- [`archive\mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L15353)

  Учитывая array ZSTD_Sequence, удалите все последовательности, которые представляют разделители блоков/последние литералы, объединив их с литералами следующей последовательности.

  **Результат:** : количество последовательностей, оставшихся после слияния

  **Форма вызова [`ZSTD_mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L15353):**

  ```lm2
  archive\zstd\mergeBlockDelimiters(input_sequences input_seqsSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Таким образом, окончательный сгенерированный результат не имеет явного представления границ блоков, а последний сегмент последних литералов не представлен в последовательностях.

  Вывод этой function можно передать в ZSTD_compressSequences() с настройкой CCtx для ZSTD_c_blockDelimiters как ZSTD_sf_noBlockDelimiters.

  </details>

  **Реализация C:** [zstd.c:27085](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-27085)

  Источник: [zstd.h:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1699) · [Адаптер LMX: archive.lm2:15342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15342) · [zstd.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1710) · [Адаптер LMX: archive.lm2:15342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15342)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_78817dc0b704ec5a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1710 (zstd: ZSTD_mergeBlockDelimiters)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1710) · [Адаптер LMX: archive.lm2:15342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15342)

- [`archive\readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15726)

  Извлекает содержимое пропускаемого frame zstd, начиная с @src, и записывает его в buffer @dst.

  **Результат:** : количество записанных byte или ошибка ZSTD.

  **Форма вызова [`ZSTD_readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15726):**

  ```lm2
  archive\zstd\readSkippableFrame(input_dst input_dstCapacity input_magicVariant input_src input_srcSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter @magicVariant получит magicVariant, который был предоставлен при записи frame, т. е. magicNumber - ZSTD_MAGIC_SKIPPABLE_START.
  . Это может быть NULL, если вызывающая сторона не заинтересована в magicVariant.

  Возвращает ошибку, если buffer назначения недостаточно велик или если frame нельзя пропустить.

  </details>

  **Реализация C:** [zstd.c:43757](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43757)

  Источник: [zstd.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1800) · [Адаптер LMX: archive.lm2:15709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15709) · [zstd.h:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1811) · [Адаптер LMX: archive.lm2:15709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15709)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c2bf796aa3e0957d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1811 (zstd: ZSTD_readSkippableFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1811) · [Адаптер LMX: archive.lm2:15709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15709)

- [`archive\writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15704)

  Генерирует пропускаемый frame zstd, содержащий данные, заданные src, и записывает его в buffer dst.

  **Результат:** : количество записанных byte или ошибка ZSTD.

  **Форма вызова [`ZSTD_writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15704):**

  ```lm2
  archive\zstd\writeSkippableFrame(input_dst input_dstCapacity input_src input_srcSize input_magicVariant)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пропускаемые frame начинаются с магического числа 4-byte. Существует 16 возможных вариантов выбора магического числа в диапазоне от ZSTD_MAGIC_SKIPPABLE_START до ZSTD_MAGIC_SKIPPABLE_START+15.
  . Например, parameter magicVariant контролирует точный используемый вариант магического номера frame с возможностью пропуска, поэтому используемое магическое число будет ZSTD_MAGIC_SKIPPABLE_START + magicVariant.

  Возвращает ошибку, если целевой buffer недостаточно велик, если исходный размер не может быть представлен с помощью 4-byte без знака int или если parameter magicVariant больше, чем 15 (и, следовательно, недействителен).

  </details>

  **Реализация C:** [zstd.c:28284](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28284)

  Источник: [zstd.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1783) · [Адаптер LMX: archive.lm2:15689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15689) · [zstd.h:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1796) · [Адаптер LMX: archive.lm2:15689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15689)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8e7ef085db6d9595).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1796 (zstd: ZSTD_writeSkippableFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1796) · [Адаптер LMX: archive.lm2:15689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15689)

### Коды и сообщения ошибок

| Аргументы | Назначение и использование |
| --- | --- |
| `code`, `functionResult` | Результат операции или выделенный код ошибки. Его проверяют либо преобразуют в имя ошибки тем же семейством LZ4/Zstandard. |

- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L2966)

  прежнее имя, сохранено для совместимости

  **Форма вызова [`LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L2966):**

  ```lm2
  archive\lz4\LZ4F_getErrorCode(input_functionResult)
  ```

  <a id="worked-capi_9d8371761afd7873"></a>
  **Пример на LMX · `LZ4F_getErrorCode`**

  Соберём входные данные для `LZ4F_getErrorCode` в одном описании метода.

  ```lm2
  ReadLZ4FGetErrorCode:
      size_t: functionResult
      return: archive\lz4\LZ4F_errorCodes
      run:
          return: archive\lz4\LZ4F_getErrorCode(functionResult)
  ```

  При вызове `run` получим значение типа `LZ4F_errorCodes`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [lz4frame.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-362)

  Источник: [lz4frame.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-812) · [Адаптер LMX: archive.lm2:2960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2960) · [lz4frame.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-815) · [Адаптер LMX: archive.lm2:2960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2960)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_9d8371761afd7873).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:815 (lz4: LZ4F_getErrorCode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-815) · [Адаптер LMX: archive.lm2:2960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2960)

- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L1069)

  < возвращаемая string error code; для отладки

  **Форма вызова [`LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L1069):**

  ```lm2
  archive\lz4\LZ4F_getErrorName(input_code)
  ```

  **Реализация C:** [lz4frame.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-355)

  Источник: [lz4frame.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-120) · [Адаптер LMX: archive.lm2:1063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1063)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_d0700752777414d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:120 (lz4: LZ4F_getErrorName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-120) · [Адаптер LMX: archive.lm2:1063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1063)

- [`archive\LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L1079)

  < сообщает, когда результатом function является error code

  **Форма вызова [`LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L1079):**

  ```lm2
  archive\lz4\LZ4F_isError(input_code)
  ```

  **Реализация C:** [lz4frame.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-350)

  Источник: [lz4frame.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-119) · [Адаптер LMX: archive.lm2:1073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1073)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_961ebc4ec0dc51a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:119 (lz4: LZ4F_isError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-119) · [Адаптер LMX: archive.lm2:1073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1073)

### Параметры, память и версии

| Аргументы | Назначение и использование |
| --- | --- |
| `srcSize` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `cctx`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `prefix`, `prefixSize`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `params`, `param`, `value`, `compressionLevel`, `cctxParams`, `cParams`, `cparams`, `fparams` | Набор параметров, идентификатор изменяемого параметра и его значение. Параметры сжатия, кадра и декодирования имеют разные типы. |

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2889)

  Проверка размера context: v1.11.0+ Эти function возвращают общий объем memory, занимаемый предоставленным context.

  **Форма вызова [`LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2889):**

  ```lm2
  archive\lz4\LZ4F_cctx_size(input_cctx)
  ```

  <a id="worked-capi_90399fc52058e896"></a>
  **Пример на LMX · `LZ4F_cctx_size`**

  Сравним результат `LZ4F_cctx_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := archive\lz4\LZ4F_cctx_size(cctx)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [lz4frame.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-905)

  Источник: [lz4frame.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-902) · [Адаптер LMX: archive.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2882) · [lz4frame.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-905) · [Адаптер LMX: archive.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2882)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_90399fc52058e896).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:905 (lz4: LZ4F_cctx_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-905) · [Адаптер LMX: archive.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2882)

- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2900)

  **Форма вызова [`LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2900):**

  ```lm2
  archive\lz4\LZ4F_dctx_size(input_dctx)
  ```

  **Реализация C:** [lz4frame.c:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2795)

  Источник: [lz4frame.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-906) · [Адаптер LMX: archive.lm2:2894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2894)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_19025645f5c9748a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:906 (lz4: LZ4F_dctx_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-906) · [Адаптер LMX: archive.lm2:2894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2894)

- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L2737)

  v1.11.0+ (экспериментальная, см. LZ4F_preferences_t.nbWorkers)

  **Результат:** : максимальное количество worker thread, которые может использовать context сжатия:
  0, когда эта библиотека скомпилирована без поддержки многопоточности (LZ4F_MULTITHREAD), в противном случае ограничение применяется к LZ4F_preferences_t.nbWorkers (1024,  или 128 в битовых системах 32).

  **Форма вызова [`LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L2737):**

  ```lm2
  archive\lz4\LZ4F_getMaxNbWorkers()
  ```

  **Реализация C:** [lz4frame.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-510)

  Источник: [lz4frame.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-828) · [Адаптер LMX: archive.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2728) · [lz4frame.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-833) · [Адаптер LMX: archive.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2728)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4feb96acae0c09df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:833 (lz4: LZ4F_getMaxNbWorkers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-833) · [Адаптер LMX: archive.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2728)

- [`archive\LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L2742)

  **Форма вызова [`LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L2742):**

  ```lm2
  archive\lz4\LZ4F_getVersion()
  ```

  **Реализация C:** [lz4frame.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-407)

  Источник: [lz4frame.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-337) · [Адаптер LMX: archive.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2728)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_6c992c810a9d4bf8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4frame.h:337 (lz4: LZ4F_getVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=ru#line-337) · [Адаптер LMX: archive.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2728)

- [`archive\CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15759)

  Аналогично ZSTD_CCtx_getParameter. Получите запрошенное значение одного parameter сжатия, выбранного перечислением ZSTD_cParameter.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15759):**

  ```lm2
  archive\zstd\CCtxParams_getParameter(input_params input_param input_value)
  ```

  **Реализация C:** [zstd.c:24611](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24611)

  Источник: [zstd.h:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2484) · [Адаптер LMX: archive.lm2:15747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15747) · [zstd.h:2489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2489) · [Адаптер LMX: archive.lm2:15747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15747)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_ded0f917ca2b318a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2489 (zstd: ZSTD_CCtxParams_getParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2489) · [Адаптер LMX: archive.lm2:15747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15747)

- [`archive\CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L14618)

  Инициализирует parameter сжатия cctxParams в соответствии с уровнем сжатия. Все остальные parameter сбрасываются до значений по умолчанию.

  **Форма вызова [`ZSTD_CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L14618):**

  ```lm2
  archive\zstd\CCtxParams_init(input_cctxParams input_compressionLevel)
  ```

  **Реализация C:** [zstd.c:23941](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23941)

  Источник: [zstd.h:2462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2462) · [Адаптер LMX: archive.lm2:14609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14609) · [zstd.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2466) · [Адаптер LMX: archive.lm2:14609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14609)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_801eefdd93e7c15b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2466 (zstd: ZSTD_CCtxParams_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2466) · [Адаптер LMX: archive.lm2:14609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14609)

- [`archive\CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14604)

  Инициализируйте существующий object parameter сжатия, используя значение ZSTD_parameters. parameter сжатия и parameter frame берутся из params; все остальные настройки возвращаются к значениям по умолчанию. Примените object parameter к context сжатия с помощью ZSTD_CCtx_setParametersUsingCCtxParams, прежде чем использовать этот context для сжатия.

  **Результат:** Ноль успеха. error code size_t возвращается для object нулевого parameter или недопустимых parameter сжатия; используйте ZSTD_isError для его классификации.

  **Пример LMX:**

  ```lm2
  Example:
      return: int
      run:
          @archive\zstd\ZSTD_CCtx_params: options c.ZSTD_createCCtxParams()
          if: options = 0
              return: 0
          archive\zstd\ZSTD_parameters: parameters c.ZSTD_getParams(3 0U 0U)
          size_t: status archive\zstd\CCtxParams_init_advanced(options parameters)
          c.ZSTD_freeCCtxParams(options)
          return: c.ZSTD_isError(status) = 0
  ```

  Подключите расширенный интерфейс Zstandard. Метод создаёт набор параметров, проверяет код состояния и освобождает набор. Сами данные при этом не сжимаются.

  **Форма вызова [`ZSTD_CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14604):**

  ```lm2
  archive\zstd\CCtxParams_init_advanced(input_cctxParams input_params)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это объявление принадлежит расширенному API, выбранному ZSTD_STATIC_LINKING_ONLY в сохраненном заголовке. Собственный профиль включения/сборки должен выбрать это объявление.

  </details>

  **Реализация C:** [zstd.c:23978](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23978)

  Источник: [zstd.c:23978](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23978) · [zstd.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2468) · [Адаптер LMX: archive.lm2:14590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14590)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_69505a85fb6391d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2472 (zstd: ZSTD_CCtxParams_init_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2472) · [Адаптер LMX: archive.lm2:14590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14590)

- [`archive\CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L15965)

  Сбросьте параметры к значениям по умолчанию.

  **Форма вызова [`ZSTD_CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L15965):**

  ```lm2
  archive\zstd\CCtxParams_reset(input_params)
  ```

  **Реализация C:** [zstd.c:23936](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23936)

  Источник: [zstd.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2457) · [Адаптер LMX: archive.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15959) · [zstd.h:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2460) · [Адаптер LMX: archive.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15959)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_f8f424ebeb24753e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2460 (zstd: ZSTD_CCtxParams_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2460) · [Адаптер LMX: archive.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15959)

- [`archive\CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14585)

  Требуется версия 1.4.0+ Аналогично ZSTD_CCtx_setParameter. Установите один parameter сжатия, выбранный перечислением ZSTD_cParameter. parameter должны быть применены к ZSTD_CCtx с помощью ZSTD_CCtx_setParametersUsingCCtxParams().

  **Результат:** : код, обозначающий успех или неудачу (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14585):**

  ```lm2
  archive\zstd\CCtxParams_setParameter(input_params input_param input_value)
  ```

  **Реализация C:** [zstd.c:24353](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24353)

  Источник: [zstd.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2474) · [Адаптер LMX: archive.lm2:14573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14573) · [zstd.h:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2482) · [Адаптер LMX: archive.lm2:14573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14573)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_2970801b0014132e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2482 (zstd: ZSTD_CCtxParams_setParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2482) · [Адаптер LMX: archive.lm2:14573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14573)

- [`archive\CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15742)

  Получите запрошенное значение parameter сжатия, выбранное перечислением ZSTD_cParameter, и сохраните его в значении int*.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15742):**

  ```lm2
  archive\zstd\CCtx_getParameter(input_cctx input_param input_value)
  ```

  **Реализация C:** [zstd.c:24606](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24606)

  Источник: [zstd.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2429) · [Адаптер LMX: archive.lm2:15731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15731) · [zstd.h:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2434) · [Адаптер LMX: archive.lm2:15731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15731)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a84059c77d420e5f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2434 (zstd: ZSTD_CCtx_getParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2434) · [Адаптер LMX: archive.lm2:15731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15731)

- [`archive\CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14527)

  Требуется v1.4.0+ Ссылка на префикс (словарь одноразового использования) для следующего сжатого frame. Префикс используется **только один раз**. Таблицы удаляются в конце frame (ZSTD_e_end). Для правильной регенерации данных для декомпрессии потребуется тот же префикс. Сжатие с префиксом по результату аналогично выполнению сравнения и его сжатию, но выполняется намного быстрее, особенно во время распаковки (скорость сжатия настраивается в зависимости от уровня сжатия). Этот method совместим с LDM (режим междугородной связи).

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()). Особенность: добавление любого префикса (включая NULL) делает недействительным любой предыдущий префикс или словарь. Примечание. 1: ссылка на buffer префикса.

  Он **должен** пережить сжатие. Его содержимое должно оставаться неизменным во время сжатия. Примечание 2: Если намерение состоит в том, чтобы сравнить какой-то большой блок данных src с некоторой предыдущей версией самого себя, убедитесь, что размер окна достаточно велик, чтобы вместить весь источник.

  См. ZSTD_c_windowLog. Примечание 3: обращение к префиксу предполагает создание таблиц, которые зависят от parameter сжатия.

  Это операция, потребляющая CPU, с существенным влиянием на задержку. Если необходимо использовать один и тот же префикс несколько раз, рассмотрите вместо него loadDictionary. Примечание 4: по умолчанию префикс интерпретируется как необработанное содержимое (ZSTD_dct_rawContent).

  Используйте экспериментальную функцию ZSTD_CCtx_refPrefix_advanced(), чтобы изменить интерпретацию словаря.

  **Форма вызова [`ZSTD_CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14527):**

  ```lm2
  archive\zstd\CCtx_refPrefix(input_cctx input_prefix input_prefixSize)
  ```

  **Реализация C:** [zstd.c:24945](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24945)

  Источник: [zstd.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1186) · [Адаптер LMX: archive.lm2:14506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14506) · [zstd.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1205) · [Адаптер LMX: archive.lm2:14506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14506)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_f2b4d49ad6f0de55).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1205 (zstd: ZSTD_CCtx_refPrefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1205) · [Адаптер LMX: archive.lm2:14506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14506)

- [`archive\CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14546)

  То же, что ZSTD_CCtx_refPrefix(), но дает более точный контроль над тем, как интерпретировать содержимое префикса (автоматически? принудительный необработанный режим (по умолчанию)? только полный режим?)

  **Форма вызова [`ZSTD_CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14546):**

  ```lm2
  archive\zstd\CCtx_refPrefix_advanced(input_cctx input_prefix input_prefixSize input_dictContentType)
  ```

  **Реализация C:** [zstd.c:24950](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24950)

  Источник: [zstd.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2091) · [Адаптер LMX: archive.lm2:14532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14532) · [zstd.h:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2094) · [Адаптер LMX: archive.lm2:14532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14532)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_db33a091ad0af70f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2094 (zstd: ZSTD_CCtx_refPrefix_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2094) · [Адаптер LMX: archive.lm2:14532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14532)

- [`archive\CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L14438)

  Установите все parameter, представленные в `cparams`, в рабочий `cctx.`. Примечание. При изменении parameter во время сжатия (только режим MT) обратите внимание, что изменения parameter .windowLog будут игнорироваться.

  **Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).
  В случае сбоя никакие parameter не обновляются.

  **Форма вызова [`ZSTD_CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L14438):**

  ```lm2
  archive\zstd\CCtx_setCParams(input_cctx input_cparams)
  ```

  **Реализация C:** [zstd.c:24775](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24775)

  Источник: [zstd.h:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2040) · [Адаптер LMX: archive.lm2:14427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14427) · [zstd.h:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2047) · [Адаптер LMX: archive.lm2:14427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14427)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_743e7d1d99721176).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2047 (zstd: ZSTD_CCtx_setCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2047) · [Адаптер LMX: archive.lm2:14427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14427)

- [`archive\CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L14453)

  Установите все parameter, предусмотренные в `fparams`, в рабочий `cctx.`.

  **Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L14453):**

  ```lm2
  archive\zstd\CCtx_setFParams(input_cctx input_fparams)
  ```

  **Реализация C:** [zstd.c:24791](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24791)

  Источник: [zstd.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2049) · [Адаптер LMX: archive.lm2:14443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14443) · [zstd.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2053) · [Адаптер LMX: archive.lm2:14443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14443)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8e4e9c64711e31fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2053 (zstd: ZSTD_CCtx_setFParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2053) · [Адаптер LMX: archive.lm2:14443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14443)

- [`archive\CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14422)

  Установите один parameter сжатия, выбранный перечислением ZSTD_cParameter. Все parameter имеют допустимые границы. Границы можно запросить с помощью ZSTD_cParam_getBounds().

  **Результат:** : error code (который можно проверить с помощью ZSTD_isError()).

  **Фрагмент исходного примера:**

  ```c
  CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");

  /* Set any parameters you want.
   * Here we set the compression level, and enable the checksum.
   */
  CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_compressionLevel, cLevel) );
  CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_checksumFlag, 1) );
  if (nbThreads > 1) {
      size_t const r = ZSTD_CCtx_setParameter(cctx, ZSTD_c_nbWorkers, nbThreads);
      if (ZSTD_isError(r)) {
          fprintf (stderr, "Note: the linked libzstd library doesn't support multithreading. "
                           "Reverting to single-thread mode. \n");
      }
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14422):**

  ```lm2
  archive\zstd\CCtx_setParameter(input_cctx input_param input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите один parameter сжатия, выбранный перечислением ZSTD_cParameter. Все parameter имеют допустимые границы. Границы можно запросить с помощью ZSTD_cParam_getBounds().

  Предоставление значения за пределами границы либо зафиксирует его, либо вызовет ошибку (в зависимости от parameter). Установка parameter обычно возможна только во время инициализации frame (перед началом сжатия). Исключение: при использовании многопоточного режима (nbWorkers >= 1),  следующие parameter могут быть обновлены при сжатии _during_ (в пределах того же frame): => compressionLevel, hashLog, chainLog, searchLog, minMatch, targetLength and Strategy. новые parameter будут активны только для следующего задания (после сброса()).

  </details>

  **Реализация C:** [zstd.c:24291](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24291)

  Источник: [zstd.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-584) · [Адаптер LMX: archive.lm2:14409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14409) · [zstd.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-595) · [Адаптер LMX: archive.lm2:14409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14409)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_93c9693e62b6a194).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:595 (zstd: ZSTD_CCtx_setParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-595) · [Адаптер LMX: archive.lm2:14409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14409)

- [`archive\CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L14880)

  Примените набор ZSTD_CCtx_params к context сжатия. Это можно сделать даже после начала сжатия, если nbWorkers==0, , это не повлияет, пока не будет начато новое сжатие. если nbWorkers>=1, новые parameter будут выбраны при следующем задании, с некоторыми ограничениями (windowLog, pledgedSrcSize, nbWorkers, jobSize,  и overlapLog не обновляются).

  **Форма вызова [`ZSTD_CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L14880):**

  ```lm2
  archive\zstd\CCtx_setParametersUsingCCtxParams(input_cctx input_params)
  ```

  **Реализация C:** [zstd.c:24761](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24761)

  Источник: [zstd.h:2491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2491) · [Адаптер LMX: archive.lm2:14870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14870) · [zstd.h:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2498) · [Адаптер LMX: archive.lm2:14870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14870)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6d0a56829cd2948f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2498 (zstd: ZSTD_CCtx_setParametersUsingCCtxParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2498) · [Адаптер LMX: archive.lm2:14870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14870)

- [`archive\CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L14467)

  Установите все parameter, предусмотренные в `params`, в рабочий `cctx.`.

  **Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L14467):**

  ```lm2
  archive\zstd\CCtx_setParams(input_cctx input_params)
  ```

  **Реализация C:** [zstd.c:24801](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24801)

  Источник: [zstd.h:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2055) · [Адаптер LMX: archive.lm2:14458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14458) · [zstd.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2059) · [Адаптер LMX: archive.lm2:14458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14458)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_de4aab0228e56298).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2059 (zstd: ZSTD_CCtx_setParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2059) · [Адаптер LMX: archive.lm2:14458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14458)

- [`archive\DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15023)

  Получите запрошенное значение parameter декомпрессии, выбранное перечислением ZSTD_dParameter, и сохраните его в значении int*.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15023):**

  ```lm2
  archive\zstd\DCtx_getParameter(input_dctx input_param input_value)
  ```

  **Реализация C:** [zstd.c:45079](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45079)

  Источник: [zstd.h:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2548) · [Адаптер LMX: archive.lm2:15012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15012) · [zstd.h:2553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2553) · [Адаптер LMX: archive.lm2:15012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15012)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_61a80d3a9f791f59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2553 (zstd: ZSTD_DCtx_getParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2553) · [Адаптер LMX: archive.lm2:15012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15012)

- [`archive\DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L15089)

  Требуется v1.4.0+. Ссылка на префикс (словарь одноразового использования) для распаковки. Это операция, обратная ZSTD_CCtx_refPrefix(), и она должна использовать тот же префикс, который использовался при сжатии.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()). Примечание 1: добавление любого префикса (включая NULL или префикс нулевого размера) делает недействительным любой ранее установленный префикс или словарь, включая справочную таблицу с несколькими DDict. Успешная загрузка или ссылка на другой словарь или вызов ZSTD_initDStream() также отбрасывает префикс.

  Примечание. 2: имеется ссылка на buffer префикса. Он **должен** пережить декомпрессию. Он должен оставаться неизменным до тех пор, пока не вернется одноразовый вызов, не завершится потоковый frame или пока префикс не будет явно отброшен.

  Примечание 3: по умолчанию префикс рассматривается как необработанный контент (ZSTD_dct_rawContent). Используйте ZSTD_DCtx_refPrefix_advanced() для изменения dictMode (Экспериментальный раздел). Примечание 4: Ссылка на префикс необработанного содержимого практически не требует затрат ни процессора, ни memory.

  Полный словарь обходится дороже, так как требует построения таблиц.

  **Форма вызова [`ZSTD_DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L15089):**

  ```lm2
  archive\zstd\DCtx_refPrefix(input_dctx input_prefix input_prefixSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Требуется v1.4.0+. Ссылка на префикс (словарь одноразового использования) для распаковки. Это операция, обратная ZSTD_CCtx_refPrefix(), и она должна использовать тот же префикс, который использовался при сжатии.

  Префикс используется **только один раз**: - ZSTD_decompressDCtx() использует его ровно для одного вызова, включая все frame в объединенном вводе. Вызов использует префикс, даже если входные данные пусты, содержат только пропускаемые frame или выдают ошибку. - ZSTD_decompressStream() использует его до тех пор, пока первый frame не будет полностью декодирован и сброшен, на что указывает return value 0.

  Сюда входят пустые frame и frame с возможностью пропуска, даже если они не производят вывода. function явного словаря ZSTD_decompress_usingDict() и ZSTD_decompress_usingDDict() вместо этого используют argument словаря и не используют префикс, настроенный в DCtx.

  ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only) сохраняет неиспользуемый префикс, если распаковка потоковой передачи не началась. После начала потоковой передачи, даже с неполным заголовком, сброс только для сеанса приводит к отмене frame и префикса. После ошибки потоковой передачи DCtx может находиться в неопределенном состоянии и должен быть сброшен, прежде чем потоковая передача сможет возобновиться.

  Ошибки, возвращаемые до начала потоковой передачи, могут привести к тому, что будет установлен неиспользуемый префикс. Чтобы безоговорочно отбросить его, используйте ZSTD_reset_session_and_parameters или ZSTD_reset_parameters, когда ни один frame не активен. Последний может выйти из строя с помощью ZSTD_error_stage_wrong во время распаковки.

  </details>

  **Реализация C:** [zstd.c:44930](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44930)

  Источник: [zstd.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1260) · [Адаптер LMX: archive.lm2:15068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15068) · [zstd.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1298) · [Адаптер LMX: archive.lm2:15068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15068)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_5756e43130beb926).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1298 (zstd: ZSTD_DCtx_refPrefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1298) · [Адаптер LMX: archive.lm2:15068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15068)

- [`archive\DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15109)

  То же, что и ZSTD_DCtx_refPrefix(), но дает более точный контроль над интерпретацией содержимого префикса (автоматически? принудительный необработанный режим (по умолчанию)? только полный режим?). Префикс имеет такое же поведение одноразового использования и сброса, как описано в ZSTD_DCtx_refPrefix().

  **Форма вызова [`ZSTD_DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15109):**

  ```lm2
  archive\zstd\DCtx_refPrefix_advanced(input_dctx input_prefix input_prefixSize input_dictContentType)
  ```

  **Реализация C:** [zstd.c:44923](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44923)

  Источник: [zstd.h:2532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2532) · [Адаптер LMX: archive.lm2:15094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15094) · [zstd.h:2537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2537) · [Адаптер LMX: archive.lm2:15094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15094)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_2d37a56a395a1ca0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2537 (zstd: ZSTD_DCtx_refPrefix_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2537) · [Адаптер LMX: archive.lm2:15094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15094)

- [`archive\DCtx_setFormat`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d3c29a0d00eaf687)

  **Форма вызова `ZSTD_DCtx_setFormat`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:45018](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45018)

  Источник: [zstd.h:2677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2677) · [Описание LMX: archives_zstd.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d3c29a0d00eaf687).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2677 (zstd: ZSTD_DCtx_setFormat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2677) · [Описание LMX: archives_zstd.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-101)

- [`archive\DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L15275)

  Отказывается выделять внутренние buffer для frame, требующих размера окна, превышающего предусмотренный предел. Это защищает context декодера от резервирования слишком большого количества memory для себя (потенциальный сценарий атаки). Этот parameter полезен только в потоковом режиме, поскольку в однопроходном режиме внутренний buffer не выделяется. По умолчанию context распаковки принимает все размеры окон <= (1 << ZSTD_WINDOWLOG_LIMIT_DEFAULT)

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L15275):**

  ```lm2
  archive\zstd\DCtx_setMaxWindowSize(input_dctx input_maxWindowSize)
  ```

  **Реализация C:** [zstd.c:45006](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45006)

  Источник: [zstd.h:2539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2539) · [Адаптер LMX: archive.lm2:15264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15264) · [zstd.h:2546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2546) · [Адаптер LMX: archive.lm2:15264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15264)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_80731b804c70b4db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2546 (zstd: ZSTD_DCtx_setMaxWindowSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2546) · [Адаптер LMX: archive.lm2:15264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15264)

- [`archive\DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L15007)

  Установите один parameter сжатия, выбранный перечислением ZSTD_dParameter. Все parameter имеют допустимые границы. Границы можно запросить с помощью ZSTD_dParam_getBounds(). Предоставление значения за пределами границы либо зафиксирует его, либо вызовет ошибку (в зависимости от parameter). Установка parameter возможна только во время инициализации frame (до начала распаковки).

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L15007):**

  ```lm2
  archive\zstd\DCtx_setParameter(input_dctx input_param input_value)
  ```

  **Реализация C:** [zstd.c:45108](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45108)

  Источник: [zstd.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-705) · [Адаптер LMX: archive.lm2:14994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14994) · [zstd.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-712) · [Адаптер LMX: archive.lm2:14994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14994)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a93ca57ef335f1e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:712 (zstd: ZSTD_DCtx_setParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-712) · [Адаптер LMX: archive.lm2:14994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14994)

- [`archive\adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L14072)

  Оптимизировать parameters для заданных `srcSize` и `dictSize`. Если `srcSize` неизвестен, используйте ZSTD_CONTENTSIZE_UNKNOWN. При отсутствии dictionary `dictSize` должен быть `0`. cPar может быть недопустимым: в возвращаемой @return struct все parameters ограничиваются допустимым range. Эта function никогда не завершается ошибкой (wide contract)

  **Форма вызова [`ZSTD_adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L14072):**

  ```lm2
  archive\zstd\adjustCParams(input_cPar input_srcSize input_dictSize)
  ```

  **Реализация C:** [zstd.c:25216](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25216)

  Источник: [zstd.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2032) · [Адаптер LMX: archive.lm2:14059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14059) · [zstd.h:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2038) · [Адаптер LMX: archive.lm2:14059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14059)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_af69013399075e52).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2038 (zstd: ZSTD_adjustCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2038) · [Адаптер LMX: archive.lm2:14059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14059)

- [`archive\cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13815)

  Все parameter должны принадлежать интервалу с нижней и верхней границей, иначе они либо вызовут ошибку, либо будут автоматически ограничены.

  **Результат:** : structure ZSTD_bounds, содержащая
  - field статуса ошибки, которое необходимо проверить с помощью ZSTD_isError().
  - нижняя и верхняя границы, оба включительно

  **Форма вызова [`ZSTD_cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13815):**

  ```lm2
  archive\zstd\cParam_getBounds(input_cParam)
  ```

  **Реализация C:** [zstd.c:24002](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24002)

  Источник: [zstd.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-575) · [Адаптер LMX: archive.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13806) · [zstd.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-582) · [Адаптер LMX: archive.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13806)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0638446e33efbb21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:582 (zstd: ZSTD_cParam_getBounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-582) · [Адаптер LMX: archive.lm2:13806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13806)

- [`archive\checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L13851)

  Убедитесь, что значения параметров находятся в пределах разрешенного диапазона.

  **Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError())

  **Форма вызова [`ZSTD_checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L13851):**

  ```lm2
  archive\zstd\checkCParams(input_params)
  ```

  **Реализация C:** [zstd.c:24992](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24992)

  Источник: [zstd.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2027) · [Адаптер LMX: archive.lm2:13844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13844) · [zstd.h:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2030) · [Адаптер LMX: archive.lm2:13844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13844)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b869fe1f5d9a625d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2030 (zstd: ZSTD_checkCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2030) · [Адаптер LMX: archive.lm2:13844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13844)

- [`archive\createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15863)

  ZSTD_CCtx_params : Краткое руководство : - ZSTD_createCCtxParams() : Создать structure ZSTD_CCtx_params - ZSTD_CCtxParams_setParameter() : Поместить parameter один за другим в существующую structure ZSTD_CCtx_params. Это похоже на ZSTD_CCtx_setParameter(). - ZSTD_CCtx_setParametersUsingCCtxParams() : Применить parameter к существующему CCtx. Эти parameter будут применяться ко всем последующим frame. - ZSTD_compressStream2(): выполнить сжатие с использованием CCtx. - ZSTD_freeCCtxParams() : Освободить memory, принять pointer NULL.

  **Форма вызова [`ZSTD_createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15863):**

  ```lm2
  archive\zstd\createCCtxParams()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это можно использовать с ZSTD_estimateCCtxSize_advanced_usingCCtxParams() для статического выделения CCtx для однопоточного сжатия.

  </details>

  **Реализация C:** [zstd.c:23924](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23924)

  Источник: [zstd.h:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2437) · [Адаптер LMX: archive.lm2:15854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15854) · [zstd.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2454) · [Адаптер LMX: archive.lm2:15854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15854)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_3dc4ec7ad278a871).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2454 (zstd: ZSTD_createCCtxParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2454) · [Адаптер LMX: archive.lm2:15854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15854)

- [`archive\dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13922)

  Все parameter должны принадлежать интервалу с нижней и верхней границей, иначе они либо вызовут ошибку, либо будут автоматически ограничены.

  **Результат:** : structure ZSTD_bounds, содержащая
  - field статуса ошибки, которое необходимо проверить с помощью ZSTD_isError().
  - как нижняя, так и верхняя границы включительно

  **Форма вызова [`ZSTD_dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13922):**

  ```lm2
  archive\zstd\dParam_getBounds(input_dParam)
  ```

  **Реализация C:** [zstd.c:45023](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45023)

  Источник: [zstd.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-696) · [Адаптер LMX: archive.lm2:13913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13913) · [zstd.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-703) · [Адаптер LMX: archive.lm2:13913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13913)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_566072334303ae06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:703 (zstd: ZSTD_dParam_getBounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-703) · [Адаптер LMX: archive.lm2:13913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13913)

- [`archive\estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16100)

  **Форма вызова [`ZSTD_estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16100):**

  ```lm2
  archive\zstd\estimateCCtxSize_usingCCtxParams(input_params)
  ```

  **Реализация C:** [zstd.c:25358](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25358)

  Источник: [zstd.h:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1855) · [Адаптер LMX: archive.lm2:16095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16095)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_63daf399bfb00f0a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1855 (zstd: ZSTD_estimateCCtxSize_usingCCtxParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1855) · [Адаптер LMX: archive.lm2:16095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16095)

- [`archive\estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13835)

  **Форма вызова [`ZSTD_estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13835):**

  ```lm2
  archive\zstd\estimateCCtxSize_usingCParams(input_cParams)
  ```

  **Реализация C:** [zstd.c:25377](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25377)

  Источник: [zstd.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1854) · [Адаптер LMX: archive.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13830)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d7d6a878e04b7eca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1854 (zstd: ZSTD_estimateCCtxSize_usingCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1854) · [Адаптер LMX: archive.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13830)

- [`archive\estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16105)

  **Форма вызова [`ZSTD_estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16105):**

  ```lm2
  archive\zstd\estimateCStreamSize_usingCCtxParams(input_params)
  ```

  **Реализация C:** [zstd.c:25419](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25419)

  Источник: [zstd.h:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1880) · [Адаптер LMX: archive.lm2:16095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16095)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e17b59ec85ca081b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1880 (zstd: ZSTD_estimateCStreamSize_usingCCtxParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1880) · [Адаптер LMX: archive.lm2:16095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16095)

- [`archive\estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13840)

  **Форма вызова [`ZSTD_estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13840):**

  ```lm2
  archive\zstd\estimateCStreamSize_usingCParams(input_cParams)
  ```

  **Реализация C:** [zstd.c:25443](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25443)

  Источник: [zstd.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1879) · [Адаптер LMX: archive.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13830)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_af004c4456b31fea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1879 (zstd: ZSTD_estimateCStreamSize_usingCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1879) · [Адаптер LMX: archive.lm2:13830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13830)

- [`archive\freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15971)

  принять pointer NULL

  **Форма вызова [`ZSTD_freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15971):**

  ```lm2
  archive\zstd\freeCCtxParams(input_params)
  ```

  **Реализация C:** [zstd.c:23929](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23929)

  Источник: [zstd.h:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2455) · [Адаптер LMX: archive.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15959)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a988b594bb4a21c9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2455 (zstd: ZSTD_freeCCtxParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2455) · [Адаптер LMX: archive.lm2:15959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15959)

- [`archive\getCParams`](../../docs/core_catalog/bindings/archive.lm2#L14371)

  **Результат:** structure ZSTD_compressionParameters для выбранного уровня сжатия и расчетное значение srcSize.
  `estimatedSrcSize`  не являются обязательными, выберите 0, если неизвестно.

  **Форма вызова [`ZSTD_getCParams`](../../docs/core_catalog/bindings/archive.lm2#L14371):**

  ```lm2
  archive\zstd\getCParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
  ```

  **Реализация C:** [zstd.c:32045](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-32045)

  Источник: [zstd.h:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2017) · [Адаптер LMX: archive.lm2:14359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14359) · [zstd.h:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2020) · [Адаптер LMX: archive.lm2:14359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14359)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a3addaaba370fde2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2020 (zstd: ZSTD_getCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2020) · [Адаптер LMX: archive.lm2:14359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14359)

- [`archive\getParams`](../../docs/core_catalog/bindings/archive.lm2#L14388)

  то же, что ZSTD_getCParams(), но @return полный object `ZSTD_parameters` вместо подкомпонента `ZSTD_compressionParameters`. Все field `ZSTD_frameParameters` установлены по умолчанию: contentSize=1, checksum=0, noDictID=0.

  **Форма вызова [`ZSTD_getParams`](../../docs/core_catalog/bindings/archive.lm2#L14388):**

  ```lm2
  archive\zstd\getParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
  ```

  **Реализация C:** [zstd.c:32071](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-32071)

  Источник: [zstd.h:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2022) · [Адаптер LMX: archive.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14375) · [zstd.h:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2025) · [Адаптер LMX: archive.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14375)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_622bc55c200ead3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2025 (zstd: ZSTD_getParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2025) · [Адаптер LMX: archive.lm2:14375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14375)

- [`archive\gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L12300)

  Установите размер внутреннего buffer, используемый function этой библиотеки для размера файла. Размер buffer по умолчанию составляет 8192 byte. Эту function необходимо вызывать после gzopen() или gzdopen() и перед любыми другими вызовами, которые читают или записывают файл. Выделение буферной memory всегда откладывается до первого чтения или записи. Выделяется в три раза больший размер буферного пространства. Больший размер buffer, например, 64К или 128Кбайт, заметно увеличит скорость распаковки (чтения).

  **Форма вызова [`gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L12300):**

  ```lm2
  archive\zlib\gzsetparams(input_file input_level input_strategy)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Новый размер buffer также влияет на максимальную длину gzprintf().

  gzbuffer() возвращает 0 в случае успеха или -1 в случае сбоя, например, если был вызван слишком поздно.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzwrite.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-665)

  Источник: [gzwrite.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-664) · [zlib.h:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1434) · [Адаптер LMX: archive.lm2:12286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12286)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_f2ad655befc6e27c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
