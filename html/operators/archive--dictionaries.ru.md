# Словари и параметры потока

Словари и параметры потока — библиотеки LZ4, LZMA SDK, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3208) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L13589) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12007) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L958) | Быстрое сжатие блоков без потерь. |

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

  Источник: [zdict.h:474](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_cef05ddcb09d3baa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_addEntropyTablesFromBuffer](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L474)

- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15706)

  Учитывая пользовательский контент в качестве основы для словаря и набор образцов, доработайте словарь, добавив заголовки и статистику в соответствии с format словаря zstd.

  **Форма вызова [`ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15706):**

  ```lm2
  archive\zstd\ZDICT_finalizeDictionary(input_dstDictBuffer input_maxDictSize input_dictContent input_dictContentSize input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:53586](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53586)

  Источник: [zdict.h:227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L227) · [zdict.h:262](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L262)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b18c051e098d0327).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_finalizeDictionary](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L262)

- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14214)

  Возвращает размер заголовка словаря; при ошибке возвращает error code ZSTD.

  **Форма вызова [`ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14214):**

  ```lm2
  archive\zstd\ZDICT_getDictHeaderSize(input_dictBuffer input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:52833](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52833)

  Источник: [zdict.h:270](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L270)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6db03808d7ca41c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_getDictHeaderSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L270)

- [`archive\ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L14226)

  < извлекает dictID; @return ноль, если ошибка (неправильный словарь)

  **Форма вызова [`ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L14226):**

  ```lm2
  archive\zstd\ZDICT_getDictID(input_dictBuffer input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:52826](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52826)

  Источник: [zdict.h:269](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L269)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_04d3c199196dab74).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_getDictID](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L269)

- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16232)

  **Форма вызова [`ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16232):**

  ```lm2
  archive\zstd\ZDICT_getErrorName(input_errorCode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:52824](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52824)

  Источник: [zdict.h:272](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9a6a17c6da99e008).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_getErrorName](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L272)

- [`archive\ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L16241)

  **Форма вызова [`ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L16241):**

  ```lm2
  archive\zstd\ZDICT_isError(input_errorCode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:52822](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52822)

  Источник: [zdict.h:271](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L271)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b3a9cb40516483b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_isError](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L271)

- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15590)

  Те же требования, что и выше, справедливы для всех parameter, кроме `parameters`. Эта function пробует множество комбинаций parameter и выбирает лучшие parameter. `*parameters` заполняется лучшими найденными parameter, словарь, созданный с использованием этих parameter, сохраняется в `dictBuffer`.

  **Форма вызова [`ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15590):**

  ```lm2
  archive\zstd\ZDICT_optimizeTrainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:49839](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-49839)

  Источник: [zdict.h:357](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L357) · [zdict.h:374](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L374)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_94bd8f06bee54e81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_optimizeTrainFromBuffer_cover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L374)

- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15614)

  Те же требования, что и выше, справедливы для всех parameter, кроме `parameters`. Эта function пробует множество комбинаций parameter (в частности, комбинации k и d) и выбирает лучшие parameter. `*parameters` заполняется лучшими найденными parameter, словарь, созданный с использованием этих parameter, сохраняется в `dictBuffer`. Все parameter d, k, шаги, f и ускорение являются необязательными. Если d не равно нулю, мы не проверяем несколько значений d, в противном случае мы проверяем d = {6, 8}. если шаги равны нулю, по умолчанию используется значение по умолчанию. Если k не равно нулю, мы не проверяем несколько значений k, в противном случае мы проверяем значения шагов в [50, 2000]. . Если f равно нулю, используется значение по умолчанию 20. Если ускорение равно нулю, используется значение по умолчанию 1.

  **Форма вызова [`ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15614):**

  ```lm2
  archive\zstd\ZDICT_optimizeTrainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:52573](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52573)

  Источник: [zdict.h:400](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L400) · [zdict.h:418](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L418)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a95b7bf003875787).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_optimizeTrainFromBuffer_fastCover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L418)

- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L15497)

  Обучите словарь из array образцов. Перенаправление на однопоточный ZDICT_optimizeTrainFromBuffer_fastCover() с d=8, Steps=4, f=20 и Accel=1. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Полученный словарь будет сохранен в `dictBuffer`.

  **Форма вызова [`ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L15497):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:53835](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53835)

  Источник: [zdict.h:190](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L190) · [zdict.h:210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6b3f975322b406cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_trainFromBuffer](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L210)

- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15520)

  Обучите словарь из array выборок с помощью алгоритма COVER. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Полученный словарь будет сохранен в `dictBuffer`.

  **Форма вызова [`ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15520):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:49452](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-49452)

  Источник: [zdict.h:338](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L338) · [zdict.h:352](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_ea0c70926df0a9f3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_trainFromBuffer_cover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L352)

- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15543)

  Обучите словарь из array выборок, используя модифицированную версию алгоритма COVER. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. d и k обязательны. Все остальные parameter являются необязательными, если они не указаны, будут использоваться значения по умолчанию. Результирующий словарь будет сохранен в `dictBuffer`.

  **Форма вызова [`ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15543):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:52505](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-52505)

  Источник: [zdict.h:379](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L379) · [zdict.h:395](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L395)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_adcd988bc86cb263).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_trainFromBuffer_fastCover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L395)

- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L15567)

  Обучите словарь из array образцов. Выборки должны храниться объединенными в одном плоском buffer `samplesBuffer`, снабженном array размеров `samplesSizes`, указывающим размер каждой выборки по порядку. Результирующий словарь будет сохранен в `dictBuffer`. `parameters`  (это необязательно), и ему могут быть присвоены значения, установленные в 0, что означает "default".

  **Форма вызова [`ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L15567):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_legacy(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:53812](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-53812)

  Источник: [zdict.h:428](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L428) · [zdict.h:443](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6252951d0241d27c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZDICT_trainFromBuffer_legacy](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L443)

- [`archive\getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L16170)

  Требуется версия 1.5.0+. Предоставляет dictID словаря, загруженного в `cdict`. Если @return == 0, словарь не соответствует спецификации Zstandard или пуст. Несовместимые словари по-прежнему можно загружать, но как словари только по содержанию.

  **Форма вызова [`ZSTD_getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L16170):**

  ```lm2
  archive\zstd\getDictID_fromCDict(input_cdict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29406](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29406)

  Источник: [zstd.h:1094](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1094) · [zstd.h:1098](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1098)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_1a6f075cf11d4ffb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getDictID_fromCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1098)

- [`archive\getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L16212)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L16212):**

  ```lm2
  archive\zstd\getDictID_fromDDict(input_ddict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43048](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43048)

  Источник: [zstd.h:1100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1100) · [zstd.h:1104](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1104)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6ae584679becb71d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getDictID_fromDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1104)

- [`archive\getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L14239)

  Требуется версия 1.4.0+. Предоставляет dictID, хранящийся в словаре. если @return == 0, словарь не соответствует спецификации Zstandard. Его по-прежнему можно загрузить, но как словарь только для содержимого.

  **Форма вызова [`ZSTD_getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L14239):**

  ```lm2
  archive\zstd\getDictID_fromDict(input_dict input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44819](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44819)

  Источник: [zstd.h:1088](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1088) · [zstd.h:1092](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1092)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_041813f41e26ad9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getDictID_fromDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1092)

- [`archive\getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14296)

  Требуется версия 1.4.0+. Предоставляет dictID, необходимый для распаковки frame, хранящегося в `src`. Если @return == 0, dictID не может быть декодирован. Это может произойти по одной из следующих причин: - Для декодирования frame не требуется словарь (наиболее распространенный случай). - Рама была построена без намеренного удаления dictID. Какой бы словарь ни был необходим, это скрытая часть информации. Примечание. Этот вариант использования также имеет место при использовании несовместимого словаря. - `srcSize` слишком мал, и в результате заголовок frame не удалось декодировать (возможно только при `srcSize < ZSTD_FRAMEHEADERSIZE_MAX`). - Это не фрейм Zstandard. При определении точной причины сбоя можно использовать ZSTD_getFrameHeader(), который предоставит более точный error code.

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14296):**

  ```lm2
  archive\zstd\getDictID_fromFrame(input_src input_srcSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44839](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44839)

  Источник: [zstd.h:1106](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1106) · [zstd.h:1116](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1116)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c5e192fbf915632c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getDictID_fromFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1116)

### Подготовка и подключение словаря

| Аргументы | Назначение и использование |
| --- | --- |
| `cctx`, `dctx`, `cdict`, `ddict`, `streamPtr`, `zcs`, `streamHCPtr`, `zds` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dictSize`, `dict`, `dictBuffer`, `dictionary` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `customMem` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |
| `dictLoadMethod`, `dictContentType`, `workspace`, `workspaceSize`, `safeBuffer`, `maxDictSize` | Режим загрузки различает копирование и ссылку; тип содержимого — готовый словарь и сырые байты. workspace и safeBuffer предоставляют память с явно заданной ёмкостью. |

- [`archive\LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L1616)

  стабильно с версии 1.10. При сжатии нескольких сообщений/блоков с использованием одного и того же словаря рекомендуется инициализировать его только один раз. LZ4_createCDict() создаст обработанный словарь, готовый к запуску будущих операций сжатия без задержки запуска. LZ4_CDict может быть создан один раз и использоваться несколькими thread одновременно, поскольку его использование доступно read-only. может быть выпущен после создания LZ4_CDict, поскольку его содержимое копируется в CDict.

  **Результат:** : обработанный словарь для сжатия или NULL в случае неудачи.

  **Форма вызова [`LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L1616):**

  ```lm2
  archive\lz4\LZ4F_createCDict(input_dictBuffer input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-742)

  Источник: [lz4frame.c:736](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L736) · [lz4frame.h:703](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L703)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_3f7c1ab22daa31ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_createCDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L708)

- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1374)

  -*************************************************** Сжатие словаря ***************************************************

  **Форма вызова [`LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1374):**

  ```lm2
  archive\lz4\LZ4F_createCDict_advanced(input_customMem input_dictBuffer input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-699)

  Источник: [lz4frame.c:694](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L694) · [lz4frame.h:900](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2189444d6c02c9db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_createCDict_advanced](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L900)

- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L2800)

  **Форма вызова [`LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L2800):**

  ```lm2
  archive\lz4\LZ4F_freeCDict(input_CDict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-748)

  Источник: [lz4frame.h:709](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L709)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_87a1ab23603124d8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_freeCDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L709)

- [`archive\attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2166)

  стабилен с версии 1.10.0. Этот API позволяет эффективно повторно использовать статический словарь много раз.

  **Форма вызова [`LZ4_attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2166):**

  ```lm2
  archive\lz4\attach_HC_dictionary(input_working_stream input_dictionary_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4hc.c:1763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1763)

  Источник: [lz4hc.h:191](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L191) · [lz4hc.h:216](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_827d28a166c98c79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2259)

  стабильно начиная с версии 1.10.0

  **Форма вызова [`LZ4_attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2259):**

  ```lm2
  archive\lz4\attach_dictionary(input_workingStream input_dictionaryStream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1790)

  Источник: [lz4.h:391](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L391) · [lz4.h:424](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L424)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_dffbd32229c9d603).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_attach_dictionary](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L424)

- [`archive\loadDict`](../../docs/core_catalog/bindings/archive.lm2#L2185)

  Используйте эту function для ссылки на статический словарь в LZ4_stream_t. Словарь должен оставаться доступным во время сжатия. LZ4_loadDict() запускает сброс, поэтому все предыдущие данные будут забыты. Тот же словарь должен быть загружен на стороне распаковки для успешного декодирования. Словарь полезен для лучшего сжатия небольших данных (диапазон KB). Хотя LZ4 сам принимает любые входные данные в качестве словаря, эффективность словаря также является предметом обсуждения. Если у вас есть сомнения, воспользуйтесь конструктором словарей Zstandard. Загрузка размера 0 разрешена и аналогична сбросу.

  **Результат:** : размер загруженного словаря в byte (примечание: загружается только последний 64 KB a)

  **Форма вызова [`LZ4_loadDict`](../../docs/core_catalog/bindings/archive.lm2#L2185):**

  ```lm2
  archive\lz4\loadDict(input_streamPtr input_dictionary input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4.c:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1780)

  Источник: [lz4.h:369](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L369) · [lz4.h:380](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L380)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_b474b88fc128f4f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_loadDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L380)

- [`archive\loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2055)

  Предполагается, что LZ4_streamHCPtr инициализирован правильно.

  **Форма вызова [`LZ4_loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2055):**

  ```lm2
  archive\lz4\loadDictHC(input_streamHCPtr input_dictionary input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4hc.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1732)

  Источник: [lz4hc.c:1730](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1730) · [lz4hc.h:161](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_b136e0761dcffdad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L2196)

  v1.10.0+ То же, что LZ4_loadDict(), но использует немного больше процессора для более тщательного обращения к содержимому словаря. Ожидается, что это немного улучшит степень сжатия. Дополнительные затраты на процессор, вероятно, окупятся, если словарь будет повторно использоваться в нескольких сеансах.

  **Результат:** : размер загруженного словаря в byte (примечание: загружается только последний 64 KB a)

  **Форма вызова [`LZ4_loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L2196):**

  ```lm2
  archive\lz4\loadDictSlow(input_streamPtr input_dictionary input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1785)

  Источник: [lz4.h:382](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L382) · [lz4.h:389](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L389)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_21664c960e7bcfe3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_loadDictSlow](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L389)

- [`archive\saveDict`](../../docs/core_catalog/bindings/archive.lm2#L2247)

  Если нельзя гарантировать, что последние 64 КБ останутся доступными в текущем месте memory, сохраните их в более безопасном месте (char* safeBuffer). ). Это схематически эквивалентно memcpy(), за которым следует LZ4_loadDict(), но это намного быстрее, поскольку LZ4_saveDict() не требует перестроения таблиц.

  **Результат:** : размер сохраненного словаря в byte (обязательно <= maxDictSize) или 0 в случае ошибки.

  : размер сохраненного словаря в byte (обязательно <= dictSize) или 0 в случае ошибки.

  **Форма вызова [`LZ4_saveDict`](../../docs/core_catalog/bindings/archive.lm2#L2247):**

  ```lm2
  archive\lz4\saveDict(input_streamPtr input_safeBuffer input_maxDictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1965)

  Источник: [lz4.c:1958](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1958) · [lz4.h:452](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_245644ee0e8808fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_saveDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L459)

- [`archive\saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2154)

  сохранить содержимое истории (до 64 KB)  в предоставленный пользователем buffer @param safeBuffer.

  **Результат:** value — это фактически сохраненный размер словаря (<= MIN(maxDictSize, 64 KB)).
  Эта function всегда успешна и ожидает, что ее argument будут действительными.
  С этой целью напомним, что (NULL,0)  допустим, а (NULL,!0) нет, и это приведет к сбою сегмента (или Assert() в зависимости от режима компиляции).

  **Форма вызова [`LZ4_saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2154):**

  ```lm2
  archive\lz4\saveDictHC(input_streamHCPtr input_safeBuffer input_maxDictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4hc.c:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1856)

  Источник: [lz4hc.c:1851](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1851) · [lz4hc.h:181](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_6a54d0b127fd9d33).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14570)

  Требуется v1.4.0+ Создайте внутренний CDict из buffer `dict`. Для декомпрессии придется использовать тот же словарь.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
  Особенность: загрузка словаря размера NULL (или 0) делает недействительным предыдущий словарь, что означает "return to no-dictionary mode".
  Примечание 1: словарь закреплен, он будет использоваться для всех будущих сжатых frame до тех пор, пока parameter не будут сброшены, не будет загружен новый словарь или словарь не станет явно недействительным при загрузке словаря NULL.
  Примечание 2: Загрузка словаря включает в себя создание таблиц.
  Это также операция, потребляющая CPU, с существенным влиянием на задержку.
  Таблицы зависят от parameter сжатия, и по этой причине parameter сжатия больше нельзя изменить после загрузки словаря.
  Примечание. Содержимое 3 :`dict`  будет скопировано внутрь.
  Вместо этого используйте экспериментальный ZSTD_CCtx_loadDictionary_byReference() для ссылки на контент.
  В таком случае buffer словаря должен пережить своих пользователей.
  Примечание 4: используйте ZSTD_CCtx_loadDictionary_advanced(), чтобы точно выбрать, как следует интерпретировать содержимое словаря.
  Примечание 5: Этот method не использует LDM (режим междугородной связи).
  Если вы хотите использовать LDM для большого содержимого словаря, предпочитайте использовать ZSTD_CCtx_refPrefix(), описанный ниже.

  **Форма вызова [`ZSTD_CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14570):**

  ```lm2
  archive\zstd\CCtx_loadDictionary(input_cctx input_dict input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24911](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24911)

  Источник: [zstd.h:1131](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1131) · [zstd.h:1153](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1153)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_3f17413822328e60).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_loadDictionary](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1153)

- [`archive\CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14642)

  Требуется v1.6.0+ То же, что и ZSTD_CCtx_loadDictionary(), но дает более точный контроль над тем, как загружать словарь (путем копирования? по ссылке?) и как его интерпретировать (автоматически? принудительный необработанный режим? только полный режим?)

  **Форма вызова [`ZSTD_CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14642):**

  ```lm2
  archive\zstd\CCtx_loadDictionary_advanced(input_cctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24873](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24873)

  Источник: [zstd.h:1166](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1166) · [zstd.h:1170](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1170)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_607374ecf6587de3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_loadDictionary_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1170)

- [`archive\CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L14970)

  Требуется v1.4.0+ Ссылка на подготовленный словарь, который будет использоваться для всех будущих сжатых frame. Обратите внимание, что parameter сжатия применяются внутри CDict и заменяют собой любые parameter сжатия, ранее установленные в CCtx. Игнорируемые parameter помечены как "superseded-by-cdict" в документации по перечислению ZSTD_cParameter. Игнорированные parameter будут использоваться снова, если CCtx будет возвращен в режим без словаря. Словарь останется действительным для будущих сжатых frame с использованием того же CCtx.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
  Специальное предложение: ссылка на NULL CDict означает "return to no-dictionary mode".
  Примечание 1: В настоящее время можно управлять только одним словарем.
  Ссылка на новый словарь эффективно "discards" на любой предыдущий.
  Примечание 2: CDict просто упоминается, срок его службы должен пережить его использование в CCtx.

  **Форма вызова [`ZSTD_CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L14970):**

  ```lm2
  archive\zstd\CCtx_refCDict(input_cctx input_cdict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24918](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24918)

  Источник: [zstd.h:1172](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1172) · [zstd.h:1184](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1184)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_62bb525677bb6a1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_refCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1184)

- [`archive\DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15116)

  Требуется v1.4.0+ Создайте внутренний DDict из buffer dict, который будет использоваться для распаковки всех будущих frame. Словарь остается действительным для всех будущих frame до тех пор, пока он не будет явно недействителен или пока не будет загружен новый словарь.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
  Особенность: добавление словаря размера NULL (или 0) делает недействительным любой предыдущий словарь, то есть "return to no-dictionary mode".
  Загрузка любого словаря также удаляет справочную таблицу с несколькими DDict без отключения ZSTD_d_refMultipleDDicts.
  Примечание 1: Загрузка словаря включает в себя создание таблиц, что оказывает существенное влияние на использование CPU и задержку.
  Для компенсации стоимости рекомендуется использовать "load once, use many times". Примечание. Содержимое 2 :`dict`  будет скопировано внутри системы, поэтому `dict` можно будет освободить после загрузки.
  Вместо этого используйте ZSTD_DCtx_loadDictionary_byReference() для ссылки на содержимое словаря.
  Примечание 3: используйте ZSTD_DCtx_loadDictionary_advanced(), чтобы контролировать загрузку и интерпретацию содержимого словаря.

  **Форма вызова [`ZSTD_DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15116):**

  ```lm2
  archive\zstd\DCtx_loadDictionary(input_dctx input_dict input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44918](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44918)

  Источник: [zstd.h:1208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1208) · [zstd.h:1225](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1225)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_cc837f674d445e3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_loadDictionary](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1225)

- [`archive\DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15197)

  Требуется v1.6.0+ То же, что и ZSTD_DCtx_loadDictionary(), но дает прямой контроль над тем, как загружать словарь (путем копирования? по ссылке?) и как его интерпретировать (автоматически? принудительный необработанный режим? только полный режим?).

  **Форма вызова [`ZSTD_DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15197):**

  ```lm2
  archive\zstd\DCtx_loadDictionary_advanced(input_dctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44894](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44894)

  Источник: [zstd.h:1227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1227) · [zstd.h:1232](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1232)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_7ce5520a8506281b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_loadDictionary_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1232)

- [`archive\DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L15319)

  Требуется v1.4.0+ Ссылка на подготовленный словарь, который будет использоваться для распаковки следующих frame. В режиме одиночного DDict словарь остается активным для распаковки будущих frame с использованием того же DCtx.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
  Специально: ссылка на NULL DDict означает "return to no-dictionary mode".
  Примечание. 2: DDict только что упоминается, срок его службы должен пережить его использование из DCtx.

  **Форма вызова [`ZSTD_DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L15319):**

  ```lm2
  archive\zstd\DCtx_refDDict(input_dctx input_ddict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44978](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44978)

  Источник: [zstd.h:1234](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1234) · [zstd.h:1258](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1258)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_32a0586a4f99cba0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_refDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1258)

- [`archive\createCDict`](../../docs/core_catalog/bindings/archive.lm2#L14424)

  При сжатии нескольких сообщений или блоков с использованием одного и того же словаря рекомендуется обрабатывать словарь только один раз, поскольку это дорогостоящая операция. ZSTD_createCDict() создаст состояние на основе словаря. Полученное состояние можно использовать для будущих операций сжатия с очень ограниченными затратами на запуск. ZSTD_CDict может быть создан один раз и использоваться несколькими thread одновременно, поскольку его использование доступно read-only. может быть выпущен после создания ZSTD_CDict, поскольку его содержимое копируется в CDict. Примечание 1: рассмотрите экспериментальную function `ZSTD_createCDict_byReference()`, если вы предпочитаете не дублировать контент @dictBuffer. Примечание 2: ZSTD_CDict может быть создан из пустого @dictBuffer, и в этом случае единственное, что он транспортирует, — это @compressionLevel. Это может быть полезно в конвейере, использующем исключительно ZSTD_compress_usingCDict(), ожидающем parameter ZSTD_CDict с любыми данными, в том числе без известного словаря.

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L14424):**

  ```lm2
  archive\zstd\createCDict(input_dictBuffer input_dictSize input_compressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29307](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29307)

  Источник: [zstd.h:1022](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1022) · [zstd.h:1034](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1034)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_06471215fc1afac5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1034)

- [`archive\createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14388)

  **Форма вызова [`ZSTD_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14388):**

  ```lm2
  archive\zstd\createCDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29215](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29215)

  Источник: [zstd.h:1965](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1965)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b6bcc1abbb1b473e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createCDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1965)

- [`archive\createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L14368)

  Этот API является временным и, как ожидается, изменится или исчезнет в будущем!

  **Форма вызова [`ZSTD_createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L14368):**

  ```lm2
  archive\zstd\createCDict_advanced2(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cctxParams input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29292](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29292)

  Источник: [zstd.h:1988](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1988) · [zstd.h:1991](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1991)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_5af12ec3d6fa4b3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createCDict_advanced2](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1991)

- [`archive\createDDict`](../../docs/core_catalog/bindings/archive.lm2#L14193)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_createDDict`](../../docs/core_catalog/bindings/archive.lm2#L14193):**

  ```lm2
  archive\zstd\createDDict(input_dictBuffer input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:42976](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42976)

  Источник: [zstd.h:1055](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1055) · [zstd.h:1058](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1058)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6a8ab66afd95b092).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1058)

- [`archive\createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14406)

  **Форма вызова [`ZSTD_createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14406):**

  ```lm2
  archive\zstd\createDDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:42960](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42960)

  Источник: [zstd.h:1998](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1998)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d7e3c880dff31b96).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createDDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1998)

- [`archive\estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15846)

  ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() будет делать ставку на то, что размер src равен "small", а содержимое копируется, например ZSTD_createCDict(). ZSTD_estimateCDictSize_advanced() , что позволяет точно контролировать parameter сжатия, например ZSTD_createCDict_advanced(). Эти оценки возвращают error code, если dictSize слишком велик. Проверьте результат с помощью ZSTD_isError(). Примечание. Словари, созданные по ссылке (`ZSTD_dlm_byRef`), логически меньше.

  **Форма вызова [`ZSTD_estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15846):**

  ```lm2
  archive\zstd\estimateCDictSize(input_dictSize input_compressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29109](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29109)

  Источник: [zstd.h:1884](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1884) · [zstd.h:1891](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1891)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_7b98909dc81e2d4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateCDictSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1891)

- [`archive\estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15818)

  **Форма вызова [`ZSTD_estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15818):**

  ```lm2
  archive\zstd\estimateCDictSize_advanced(input_dictSize input_cParams input_dictLoadMethod)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29096](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29096)

  Источник: [zstd.h:1892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1892)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_5af7d6123f171e3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateCDictSize_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1892)

- [`archive\estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15830)

  **Форма вызова [`ZSTD_estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15830):**

  ```lm2
  archive\zstd\estimateDDictSize(input_dictSize input_dictLoadMethod)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43030](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43030)

  Источник: [zstd.h:1893](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1893)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e774c65661fac9f3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateDDictSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1893)

- [`archive\freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L16025)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L16025):**

  ```lm2
  archive\zstd\freeCDict(input_CDict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29329](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29329)

  Источник: [zstd.h:1037](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1037) · [zstd.h:1040](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1040)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b8f26b19fb621e5a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_freeCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1040)

- [`archive\freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L16081)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L16081):**

  ```lm2
  archive\zstd\freeDDict(input_ddict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43017](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43017)

  Источник: [zstd.h:1067](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1067) · [zstd.h:1070](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1070)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8194a25f0ec8d847).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_freeDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1070)

- [`archive\initCStream_usingCDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d73c0b39a455dd4a)

  **Форма вызова `ZSTD_initCStream_usingCDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29614](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29614)

  Источник: [zstd.h:2765](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2765)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d73c0b39a455dd4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initCStream_usingCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2765)

- [`archive\initCStream_usingCDict_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a2f606ed3fcaf549)

  **Форма вызова `ZSTD_initCStream_usingCDict_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29600](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29600)

  Источник: [zstd.h:2781](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2781)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a2f606ed3fcaf549).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initCStream_usingCDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2781)

- [`archive\initCStream_usingDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cc19338a9fd0065e)

  **Форма вызова `ZSTD_initCStream_usingDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29645](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29645)

  Источник: [zstd.h:2732](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2732)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_cc19338a9fd0065e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initCStream_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2732)

- [`archive\initDStream_usingDDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_db92c717ae962271)

  **Форма вызова `ZSTD_initDStream_usingDDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:44959](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44959)

  Источник: [zstd.h:2864](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2864)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_db92c717ae962271).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initDStream_usingDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2864)

- [`archive\initDStream_usingDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf58228fbdd4a13d)

  **Форма вызова `ZSTD_initDStream_usingDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:44939](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44939)

  Источник: [zstd.h:2853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2853)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_bf58228fbdd4a13d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initDStream_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2853)

- [`archive\initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L15660)

  **Форма вызова [`ZSTD_initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L15660):**

  ```lm2
  archive\zstd\initStaticCDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29355](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29355)

  Источник: [zstd.h:1925](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1925) · [zstd.c:29349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L29349)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fa5375ef900d0d39).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initStaticCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1925)

- [`archive\initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L15680)

  **Форма вызова [`ZSTD_initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L15680):**

  ```lm2
  archive\zstd\initStaticDDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:42993](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42993)

  Источник: [zstd.h:1932](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1932)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c4f5334b719e9e88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initStaticDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1932)

- [`archive\sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L16158)

  **Форма вызова [`ZSTD_sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L16158):**

  ```lm2
  archive\zstd\sizeof_CDict(input_cdict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29115](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29115)

  Источник: [zstd.h:1310](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1310)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8fe3f13389cb8466).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_sizeof_CDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1310)

- [`archive\sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L16200)

  **Форма вызова [`ZSTD_sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L16200):**

  ```lm2
  archive\zstd\sizeof_DDict(input_ddict)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43038](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43038)

  Источник: [zstd.h:1311](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1311)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_072bdc2ab5be510c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_sizeof_DDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1311)

- [`archive\CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14579)

  То же, что ZSTD_CCtx_loadDictionary(), но используется ссылка на содержимое словаря, а не копирование в CCtx. Это экономит немного memory, но также требует, чтобы `dict` переживал свое использование в `cctx`.

  **Форма вызова [`ZSTD_CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14579):**

  ```lm2
  archive\zstd\CCtx_loadDictionary_byReference(input_cctx input_dict input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24904](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24904)

  Источник: [zstd.h:2086](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2086) · [zstd.h:2089](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2089)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a586a20ce5d40c8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_loadDictionary_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2089)

- [`archive\DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L15126)

  То же, что ZSTD_DCtx_loadDictionary(), но ссылается на содержимое `dict`, а не копирует его в `dctx`. Это экономит memory, если `dict` остается. Однако крайне важно, чтобы `dict` оставался доступным (и неизмененным) во время использования, поэтому он должен пережить распаковку.

  **Форма вызова [`ZSTD_DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L15126):**

  ```lm2
  archive\zstd\DCtx_loadDictionary_byReference(input_dctx input_dict input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44913](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44913)

  Источник: [zstd.h:2525](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2525) · [zstd.h:2530](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2530)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c96cee22f3ba266f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_loadDictionary_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2530)

- [`archive\createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14434)

  Создание обобщенного словаря для сжатия. Содержимое словаря просто ссылается на него, а не дублируется. Как следствие, `dictBuffer` **должен** пережить CDict, а его содержимое должно оставаться неизменным на протяжении всего времени существования CDict. примечание: эквивалент ZSTD_createCDict_advanced(), с dictLoadMethod==ZSTD_dlm_byRef

  **Форма вызова [`ZSTD_createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14434):**

  ```lm2
  archive\zstd\createCDict_byReference(input_dictBuffer input_dictSize input_compressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29318](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29318)

  Источник: [zstd.h:2009](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2009) · [zstd.h:2015](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2015)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_64643ee7b93df014).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createCDict_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2015)

- [`archive\createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14202)

  Требуется v1.6.0+. Создайте готовый словарь, готовый начать операцию распаковки без задержки при запуске. Содержимое словаря имеет ссылку и поэтому остается в dictBuffer. Важно, чтобы dictBuffer переживал DDict, он должен оставаться доступным для чтения на протяжении всего времени существования DDict.

  **Форма вызова [`ZSTD_createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14202):**

  ```lm2
  archive\zstd\createDDict_byReference(input_dictBuffer input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:42986](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-42986)

  Источник: [zstd.h:1060](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1060) · [zstd.h:1065](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1065)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_5b939b11f335548d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createDDict_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1065)

### Описание кадра и блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcBuffer`, `inStream` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dstCapacity`, `dst`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `p`, `cctx`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `zfhPtr`, `magicVariant`, `frameInfoPtr`, `frameInfo`, `header`, `headerSizeRes`, `blockSizeID`, `format` | Описание кадра или заголовка, в которое читатель помещает параметры формата; идентификатор размера блока и вариант заголовка выбирают нужный режим. |

- [`archive\LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L1815)

  Когда данные необходимо сгенерировать и отправить немедленно, не дожидаясь полного заполнения блока, можно вызвать LZ4_flush(). Он немедленно сжимает любые данные, буферизованные в cctx. Каждый вызов заполняет dstBuffer или завершает сброс (v1.11.0+): хотя он возвращает dstCapacity, вывод может остаться: снова вызовите LZ4F_flush() с любым dstCapacity. В однопоточном режиме один вызов завершает сброс, когда dstCapacity >= LZ4F_compressBound(0, prefsPtr). . Первый вызов сжимает буферизованный ввод: после его возврата ввод больше не читается (см. LZ4F_srcStableUntilFlush). LZ4F_compressUpdate()  может следовать за неполным сбросом: оставшийся вывод идет первым. `cOptPtr` не является обязательным: можно предоставить NULL, все параметры будут установлены по умолчанию.

  **Результат:** : количество byte, записанных в dstBuffer (может быть равно нулю, если в cctx нет данных) или error code в случае сбоя (что можно проверить с помощью LZ4F_isError())
  dstCapacity == 0  отклонено (LZ4F_ERROR_dstCapacity_tooSmall), когда вывод остается без изменения frame.
  LZ4F_flush() требует наличия текущего frame.

  **Форма вызова [`LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L1815):**

  ```lm2
  archive\lz4\LZ4F_flush(input_cctx input_dstBuffer input_dstCapacity input_cOptPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2619)

  Источник: [lz4frame.c:2606](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2606) · [lz4frame.h:434](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_ec3c95732054f619).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_flush](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L448)

- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L998)

  **Результат:** , в скалярном format (size_t), максимальный размер блока, связанный с @blockSizeID, или error code (можно проверить с помощью LZ4F_isError()), если @blockSizeID недействителен.

  **Форма вызова [`LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L998):**

  ```lm2
  archive\lz4\LZ4F_getBlockSize(input_blockSizeID)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-411)

  Источник: [lz4frame.h:821](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L821) · [lz4frame.h:826](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L826)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_b5fdfcd9b267dfe1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getBlockSize](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L826)

- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L1862)

  Эта function извлекает parameter frame (макс. blockSize, dictID, etc.). Его использование не является обязательным: пользователь также может напрямую вызвать LZ4F_decompress().

  **Результат:** : подсказка о том, сколько byte srcSize ожидает LZ4F_decompress() для следующего вызова, или error code, который можно проверить с помощью LZ4F_isError().
  примечание 1: в случае ошибки dctx не изменяется. Операцию декодирования можно безопасно возобновить с самого начала.
  Примечание 2: parameter frame *копируются* в уже выделенную structure LZ4F_frameInfo_t.

  : подсказка о том, сколько byte srcSize ожидает LZ4F_decompress() для следующего вызова, или error code, который можно проверить с помощью LZ4F_isError(). Примечание 1 : в случае ошибки dctx не изменяется. Операции декодирования могут возобновиться с того места, где они были остановлены.
  Примечание 2: parameter frame *копируются* в уже выделенную structure LZ4F_frameInfo_t.

  **Форма вызова [`LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L1862):**

  ```lm2
  archive\lz4\LZ4F_getFrameInfo(input_dctx input_frameInfoPtr input_srcBuffer input_srcSizePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2961)

  Источник: [lz4frame.c:2946](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2946) · [lz4frame.h:523](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_81734c5f1e7c9f60).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getFrameInfo](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L567)

- [`archive\LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L1632)

  v1.9.0+ Укажите размер заголовка frame, начинающийся с `src`. `srcSize` , который должен быть >= LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH, чего достаточно для декодирования длины заголовка.

  **Результат:** : размер заголовка frame или error code, который можно проверить с помощью LZ4F_isError(). Примечание. Размер заголовка frame является переменным, но гарантированно будет
  >= LZ4F_HEADER_SIZE_MIN byte и <= LZ4F_HEADER_SIZE_MAX byte.

  : размер заголовка frame или error code, который можно проверить с помощью LZ4F_isError().

  **Форма вызова [`LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L1632):**

  ```lm2
  archive\lz4\LZ4F_headerSize(input_src input_srcSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2920)

  Источник: [lz4frame.c:2916](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2916) · [lz4frame.h:512](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L512)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f89a1e927bcd6da3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_headerSize](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L521)

- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L1945)

  v1.11.0+ Подготавливает @dctx к декодированию frame, начиная с одного из его блоков, а не с его начала. Типичным вариантом использования является произвольный доступ с использованием информации, записанной во время предыдущего прохода декодирования. Начало блока можно определить, предоставив LZ4F_decompress() именно указанный объем входных данных: декодирование затем прекращается сразу после заголовка блока (блок начинается в начале этого заголовка). : parameter frame, предоставленные LZ4F_getFrameInfo(). : положение блока в декодированном содержимом frame. , @dictSize: данные, на которые может ссылаться блок, которые должны быть сохранены во время предыдущего прохода декодирования: - связанные блоки: копия (до) 64 KB , декодированная непосредственно перед блоком. Если декодировано меньше 64 KB , им должен предшествовать конец словаря frame, если таковой имеется. Сохранение 64 KB  за точку возобновления — это стоимость произвольного доступа внутри frame с использованием связанных блоков. - независимые блоки: словарь фрейма, если он есть, или NULL. Никакой истории не нужно. должен оставаться доступным до конца frame. Затем предоставьте LZ4F_decompress() сжатые данные, начиная с заголовка блока. Контрольные суммы блоков и размер содержимого остаются проверенными, но контрольная сумма содержимого, охватывающая весь frame, пропускается. Любое декодирование, выполняемое в @dctx, прекращается.

  **Результат:** : 0 или error code (можно проверить с помощью LZ4F_isError())

  **Форма вызова [`LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L1945):**

  ```lm2
  archive\lz4\LZ4F_resumeFrame(input_dctx input_frameInfo input_decodedPos input_dict input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-3600)

  Источник: [lz4frame.c:3598](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3598) · [lz4frame.h:850](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L850)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_50eaa9b6efe028c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_resumeFrame](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L870)

- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L7118)

  byte *MatchFinder_GetPointerToCurrentPos(CMatchFinder *p);

  **Форма вызова [`MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L7118):**

  ```lm2
  archive\lzma_sdk\MatchFinder_MoveBlock(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L68) · [LzFind.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2f61eaf6328d196d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L6105)

  **Форма вызова [`XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L6105):**

  ```lm2
  archive\lzma_sdk\XzBlock_Parse(input_p input_header)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L58) · [Xz.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_384306a894335c5d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6093)

  **Форма вызова [`XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6093):**

  ```lm2
  archive\lzma_sdk\XzBlock_ReadHeader(input_p input_inStream input_isIndex input_headerSizeRes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L59) · [Xz.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b5a103ed4d363a4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L7588)

  **Форма вызова [`Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L7588):**

  ```lm2
  archive\lzma_sdk\Xzs_GetNumBlocks(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L149) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b4022215fd42b336).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14260)

  **Форма вызова [`ZSTD_estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14260):**

  ```lm2
  archive\zstd\estimateDStreamSize_fromFrame(input_src input_srcSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:45208](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45208)

  Источник: [zstd.h:1882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1882)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a522d9c627454efb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateDStreamSize_fromFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1882)

- [`archive\frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14281)

  srcSize должен быть достаточно большим, то есть >= ZSTD_FRAMEHEADERSIZE_PREFIX.

  **Результат:** : размер заголовка frame или error code (если srcSize слишком мал)

  **Форма вызова [`ZSTD_frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14281):**

  ```lm2
  archive\zstd\frameHeaderSize(input_src input_srcSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43578](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43578)

  Источник: [zstd.h:1594](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1594) · [zstd.h:1598](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1598)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d0600b77263e088d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_frameHeaderSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1598)

- [`archive\getBlockSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6d220f0cceac8118)

  **Форма вызова `ZSTD_getBlockSize`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:28410](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28410)

  Источник: [zstd.h:3283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3283)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6d220f0cceac8118).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getBlockSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3283)

- [`archive\getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L14347)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L14347):**

  ```lm2
  archive\zstd\getFrameContentSize(input_src input_srcSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43712](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43712)

  Источник: [zstd.h:179](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L179) · [zstd.h:205](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_13af5c9a3b508a69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getFrameContentSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L205)

- [`archive\getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L15384)

  Требуется v1.6.0+ для декодирования заголовка frame в `zfhPtr` или требуется более крупный `srcSize`.

  **Результат:** : 0 => заголовок заполнен, `zfhPtr` заполнен правильно,
  >0 => `srcSize`  слишком мал, @return value — это желаемая сумма `srcSize`, `zfhPtr` не заполнен или error code, который можно проверить с помощью ZSTD_isError().

  **Форма вызова [`ZSTD_getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L15384):**

  ```lm2
  archive\zstd\getFrameHeader(input_zfhPtr input_src input_srcSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43702](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43702)

  Источник: [zstd.h:244](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L244) · [zstd.h:249](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a271e91beaeb99ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getFrameHeader](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L249)

- [`archive\getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15401)

  то же, что ZSTD_getFrameHeader(), с добавленной возможностью выбора format (например, ZSTD_f_zstd1_magicless)

  **Форма вызова [`ZSTD_getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15401):**

  ```lm2
  archive\zstd\getFrameHeader_advanced(input_zfhPtr input_src input_srcSize input_format)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43590](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43590)

  Источник: [zstd.h:1600](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1600) · [zstd.h:1603](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1603)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_2346f1c391c9ea22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getFrameHeader_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1603)

- [`archive\getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L16122)

  сообщает, сколько данных было принято (прочитано из ввода), использовано (ввод фактически сжат) и произведено (выведено) для текущего frame. Примечание. (принято-потреблено) — это объем входных данных, буферизованных во внутренней буферизации, но еще не сжатых. Агрегирует прогресс внутри активных worker thread.

  **Форма вызова [`ZSTD_getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L16122):**

  ```lm2
  archive\zstd\getFrameProgression(input_cctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:25481](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25481)

  Источник: [zstd.h:2818](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2818) · [zstd.h:2824](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2824)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_87f801e8240409ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getFrameProgression](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2824)

- [`archive\insertBlock`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_357cc420a044f45f)

  < вставить несжатый блок в историю `dctx`. Полезно для декомпрессии нескольких блоков.

  **Форма вызова `ZSTD_insertBlock`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:44029](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44029)

  Источник: [zstd.h:3289](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3289)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_357cc420a044f45f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_insertBlock](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3289)

- [`archive\isFrame`](../../docs/core_catalog/bindings/archive.lm2#L14173)

  Сообщает, начинается ли содержимое `buffer` с допустимым идентификатором frame. Примечание. Идентификатор frame — это 4 byte. Если `size < 4`, @return всегда будет 0. Примечание 2: Идентификаторы устаревших frame считаются действительными только в том случае, если включена поддержка устаревших версий. Примечание 3: Идентификаторы frame с возможностью пропуска считаются действительными.

  **Форма вызова [`ZSTD_isFrame`](../../docs/core_catalog/bindings/archive.lm2#L14173):**

  ```lm2
  archive\zstd\isFrame(input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43528](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43528)

  Источник: [zstd.h:2518](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2518) · [zstd.h:2523](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2523)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e42cdb55c836df41).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_isFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2523)

- [`archive\isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14180)

  Сообщает, начинается ли содержимое `buffer` с допустимого идентификатора frame для пропускаемого frame.

  **Форма вызова [`ZSTD_isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14180):**

  ```lm2
  archive\zstd\isSkippableFrame(input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43545](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43545)

  Источник: [zstd.h:1815](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1815) · [zstd.h:1818](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1818)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9dad9af652a2116d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_isSkippableFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1818)

- [`archive\mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L15416)

  Учитывая array ZSTD_Sequence, удалите все последовательности, которые представляют разделители блоков/последние литералы, объединив их с литералами следующей последовательности.

  **Результат:** : количество последовательностей, оставшихся после слияния

  **Форма вызова [`ZSTD_mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L15416):**

  ```lm2
  archive\zstd\mergeBlockDelimiters(input_sequences input_seqsSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:27085](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-27085)

  Источник: [zstd.h:1699](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1699) · [zstd.h:1710](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1710)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_78817dc0b704ec5a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_mergeBlockDelimiters](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1710)

- [`archive\readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15771)

  Извлекает содержимое пропускаемого frame zstd, начиная с @src, и записывает его в buffer @dst.

  **Результат:** : количество записанных byte или ошибка ZSTD.

  **Форма вызова [`ZSTD_readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15771):**

  ```lm2
  archive\zstd\readSkippableFrame(input_dst input_dstCapacity input_magicVariant input_src input_srcSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43757](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43757)

  Источник: [zstd.h:1800](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1800) · [zstd.h:1811](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1811)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c2bf796aa3e0957d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_readSkippableFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1811)

- [`archive\writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15749)

  Генерирует пропускаемый frame zstd, содержащий данные, заданные src, и записывает его в buffer dst.

  **Результат:** : количество записанных byte или ошибка ZSTD.

  **Форма вызова [`ZSTD_writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15749):**

  ```lm2
  archive\zstd\writeSkippableFrame(input_dst input_dstCapacity input_src input_srcSize input_magicVariant)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:28284](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-28284)

  Источник: [zstd.h:1783](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1783) · [zstd.h:1796](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1796)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8e7ef085db6d9595).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_writeSkippableFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1796)

### Коды и сообщения ошибок

| Аргументы | Назначение и использование |
| --- | --- |
| `code`, `functionResult` | Результат операции или выделенный код ошибки. Его проверяют либо преобразуют в имя ошибки тем же семейством LZ4/Zstandard. |

- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L2999)

  прежнее имя, сохранено для совместимости

  **Форма вызова [`LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L2999):**

  ```lm2
  archive\lz4\LZ4F_getErrorCode(input_functionResult)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-362)

  Источник: [lz4frame.h:812](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L812) · [lz4frame.h:815](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L815)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_9d8371761afd7873).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getErrorCode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L815)

- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L1039)

  < возвращаемая string error code; для отладки

  **Форма вызова [`LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L1039):**

  ```lm2
  archive\lz4\LZ4F_getErrorName(input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-355)

  Источник: [lz4frame.h:120](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_d0700752777414d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getErrorName](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L120)

- [`archive\LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L1049)

  < сообщает, когда результатом function является error code

  **Форма вызова [`LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L1049):**

  ```lm2
  archive\lz4\LZ4F_isError(input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-350)

  Источник: [lz4frame.h:119](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_961ebc4ec0dc51a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_isError](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L119)

### Параметры, память и версии

| Аргументы | Назначение и использование |
| --- | --- |
| `srcSize` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `cctx`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `prefix`, `prefixSize`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `params`, `param`, `value`, `compressionLevel`, `cctxParams`, `cParams`, `cparams`, `fparams` | Набор параметров, идентификатор изменяемого параметра и его значение. Параметры сжатия, кадра и декодирования имеют разные типы. |

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2926)

  Проверка размера context: v1.11.0+ Эти function возвращают общий объем memory, занимаемый предоставленным context.

  **Форма вызова [`LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2926):**

  ```lm2
  archive\lz4\LZ4F_cctx_size(input_cctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-905)

  Источник: [lz4frame.h:902](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L902) · [lz4frame.h:905](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L905)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_90399fc52058e896).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_cctx_size](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L905)

- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2936)

  **Форма вызова [`LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2936):**

  ```lm2
  archive\lz4\LZ4F_dctx_size(input_dctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4frame.c:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2795)

  Источник: [lz4frame.h:906](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L906)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_19025645f5c9748a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_dctx_size](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L906)

- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L2780)

  v1.11.0+ (экспериментальная, см. LZ4F_preferences_t.nbWorkers)

  **Результат:** : максимальное количество worker thread, которые может использовать context сжатия:
  0, когда эта библиотека скомпилирована без поддержки многопоточности (LZ4F_MULTITHREAD), в противном случае ограничение применяется к LZ4F_preferences_t.nbWorkers (1024,  или 128 в битовых системах 32).

  **Форма вызова [`LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L2780):**

  ```lm2
  archive\lz4\LZ4F_getMaxNbWorkers()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [lz4frame.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-510)

  Источник: [lz4frame.h:828](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L828) · [lz4frame.h:833](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L833)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4feb96acae0c09df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getMaxNbWorkers](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L833)

- [`archive\LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L2785)

  **Форма вызова [`LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L2785):**

  ```lm2
  archive\lz4\LZ4F_getVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [lz4frame.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-407)

  Источник: [lz4frame.h:337](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_6c992c810a9d4bf8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_getVersion](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L337)

- [`archive\CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15804)

  Аналогично ZSTD_CCtx_getParameter. Получите запрошенное значение одного parameter сжатия, выбранного перечислением ZSTD_cParameter.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15804):**

  ```lm2
  archive\zstd\CCtxParams_getParameter(input_params input_param input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24611](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24611)

  Источник: [zstd.h:2484](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2484) · [zstd.h:2489](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2489)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_ded0f917ca2b318a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtxParams_getParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2489)

- [`archive\CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L14692)

  Инициализирует parameter сжатия cctxParams в соответствии с уровнем сжатия. Все остальные parameter сбрасываются до значений по умолчанию.

  **Форма вызова [`ZSTD_CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L14692):**

  ```lm2
  archive\zstd\CCtxParams_init(input_cctxParams input_compressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:23941](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23941)

  Источник: [zstd.h:2462](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2462) · [zstd.h:2466](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2466)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_801eefdd93e7c15b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtxParams_init](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2466)

- [`archive\CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14678)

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

  Подготовленный пример LMX: создаёт и освобождает собственный native object parameter и проверяет native код состояния. Загрузите binding zstd с профилем native заголовка для расширенного API. Пример только настраивает parameter и не сжимает данные. Пример не запускался (NOT_RUN).

  **Форма вызова [`ZSTD_CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14678):**

  ```lm2
  archive\zstd\CCtxParams_init_advanced(input_cctxParams input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:23978](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23978)

  Источник: [zstd.c:23978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L23978) · [zstd.h:2468](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2468)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_69505a85fb6391d9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtxParams_init_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2472)

- [`archive\CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L16008)

  Сбросьте параметры к значениям по умолчанию.

  **Форма вызова [`ZSTD_CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L16008):**

  ```lm2
  archive\zstd\CCtxParams_reset(input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:23936](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23936)

  Источник: [zstd.h:2457](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2457) · [zstd.h:2460](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2460)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_f8f424ebeb24753e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtxParams_reset](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2460)

- [`archive\CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14659)

  Требуется версия 1.4.0+ Аналогично ZSTD_CCtx_setParameter. Установите один parameter сжатия, выбранный перечислением ZSTD_cParameter. parameter должны быть применены к ZSTD_CCtx с помощью ZSTD_CCtx_setParametersUsingCCtxParams().

  **Результат:** : код, обозначающий успех или неудачу (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14659):**

  ```lm2
  archive\zstd\CCtxParams_setParameter(input_params input_param input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24353](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24353)

  Источник: [zstd.h:2474](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2474) · [zstd.h:2482](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2482)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_2970801b0014132e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtxParams_setParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2482)

- [`archive\CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15787)

  Получите запрошенное значение parameter сжатия, выбранное перечислением ZSTD_cParameter, и сохраните его в значении int*.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15787):**

  ```lm2
  archive\zstd\CCtx_getParameter(input_cctx input_param input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24606](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24606)

  Источник: [zstd.h:2429](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2429) · [zstd.h:2434](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2434)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a84059c77d420e5f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_getParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2434)

- [`archive\CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14604)

  Требуется v1.4.0+ Ссылка на префикс (словарь одноразового использования) для следующего сжатого frame. Префикс используется **только один раз**. Таблицы удаляются в конце frame (ZSTD_e_end). Для правильной регенерации данных для декомпрессии потребуется тот же префикс. Сжатие с префиксом по результату аналогично выполнению сравнения и его сжатию, но выполняется намного быстрее, особенно во время распаковки (скорость сжатия настраивается в зависимости от уровня сжатия). Этот method совместим с LDM (режим междугородной связи).

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
  Особенность: добавление любого префикса (включая NULL) делает недействительным любой предыдущий префикс или словарь. Примечание. 1: ссылка на buffer префикса. Он **должен** пережить сжатие.
  Его содержимое должно оставаться неизменным во время сжатия.
  Примечание 2: Если намерение состоит в том, чтобы сравнить какой-то большой блок данных src с некоторой предыдущей версией самого себя, убедитесь, что размер окна достаточно велик, чтобы вместить весь источник.
  См. ZSTD_c_windowLog.
  Примечание 3: обращение к префиксу предполагает создание таблиц, которые зависят от parameter сжатия.
  Это операция, потребляющая CPU, с существенным влиянием на задержку.
  Если необходимо использовать один и тот же префикс несколько раз, рассмотрите вместо него loadDictionary.
  Примечание 4: по умолчанию префикс интерпретируется как необработанное содержимое (ZSTD_dct_rawContent).
  Используйте экспериментальную функцию ZSTD_CCtx_refPrefix_advanced(), чтобы изменить интерпретацию словаря.

  **Форма вызова [`ZSTD_CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14604):**

  ```lm2
  archive\zstd\CCtx_refPrefix(input_cctx input_prefix input_prefixSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24945](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24945)

  Источник: [zstd.h:1186](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1186) · [zstd.h:1205](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1205)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_f2b4d49ad6f0de55).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_refPrefix](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1205)

- [`archive\CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14622)

  То же, что ZSTD_CCtx_refPrefix(), но дает более точный контроль над тем, как интерпретировать содержимое префикса (автоматически? принудительный необработанный режим (по умолчанию)? только полный режим?)

  **Форма вызова [`ZSTD_CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14622):**

  ```lm2
  archive\zstd\CCtx_refPrefix_advanced(input_cctx input_prefix input_prefixSize input_dictContentType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24950](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24950)

  Источник: [zstd.h:2091](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2091) · [zstd.h:2094](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2094)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_db33a091ad0af70f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_refPrefix_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2094)

- [`archive\CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L14516)

  Установите все parameter, представленные в `cparams`, в рабочий `cctx.`. Примечание. При изменении parameter во время сжатия (только режим MT) обратите внимание, что изменения parameter .windowLog будут игнорироваться.

  **Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).
  В случае сбоя никакие parameter не обновляются.

  **Форма вызова [`ZSTD_CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L14516):**

  ```lm2
  archive\zstd\CCtx_setCParams(input_cctx input_cparams)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24775](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24775)

  Источник: [zstd.h:2040](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2040) · [zstd.h:2047](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2047)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_743e7d1d99721176).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_setCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2047)

- [`archive\CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L14530)

  Установите все parameter, предусмотренные в `fparams`, в рабочий `cctx.`.

  **Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L14530):**

  ```lm2
  archive\zstd\CCtx_setFParams(input_cctx input_fparams)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24791](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24791)

  Источник: [zstd.h:2049](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2049) · [zstd.h:2053](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2053)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8e4e9c64711e31fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_setFParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2053)

- [`archive\CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14500)

  Установите один parameter сжатия, выбранный перечислением ZSTD_cParameter. Все parameter имеют допустимые границы. Границы можно запросить с помощью ZSTD_cParam_getBounds(). Предоставление значения за пределами границы либо зафиксирует его, либо вызовет ошибку (в зависимости от parameter). Установка parameter обычно возможна только во время инициализации frame (перед началом сжатия). Исключение: при использовании многопоточного режима (nbWorkers >= 1),  следующие parameter могут быть обновлены при сжатии _during_ (в пределах того же frame): => compressionLevel, hashLog, chainLog, searchLog, minMatch, targetLength and Strategy. новые parameter будут активны только для следующего задания (после сброса()).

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14500):**

  ```lm2
  archive\zstd\CCtx_setParameter(input_cctx input_param input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24291](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24291)

  Источник: [zstd.h:584](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L584) · [zstd.h:595](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L595)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_93c9693e62b6a194).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_setParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L595)

- [`archive\CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L14950)

  Примените набор ZSTD_CCtx_params к context сжатия. Это можно сделать даже после начала сжатия, если nbWorkers==0, , это не повлияет, пока не будет начато новое сжатие. если nbWorkers>=1, новые parameter будут выбраны при следующем задании, с некоторыми ограничениями (windowLog, pledgedSrcSize, nbWorkers, jobSize,  и overlapLog не обновляются).

  **Форма вызова [`ZSTD_CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L14950):**

  ```lm2
  archive\zstd\CCtx_setParametersUsingCCtxParams(input_cctx input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24761](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24761)

  Источник: [zstd.h:2491](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2491) · [zstd.h:2498](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2498)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_6d0a56829cd2948f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_setParametersUsingCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2498)

- [`archive\CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L14544)

  Установите все parameter, предусмотренные в `params`, в рабочий `cctx.`.

  **Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L14544):**

  ```lm2
  archive\zstd\CCtx_setParams(input_cctx input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24801](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24801)

  Источник: [zstd.h:2055](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2055) · [zstd.h:2059](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2059)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_de4aab0228e56298).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_setParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2059)

- [`archive\DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15092)

  Получите запрошенное значение parameter декомпрессии, выбранное перечислением ZSTD_dParameter, и сохраните его в значении int*.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15092):**

  ```lm2
  archive\zstd\DCtx_getParameter(input_dctx input_param input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:45079](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45079)

  Источник: [zstd.h:2548](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2548) · [zstd.h:2553](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2553)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_61a80d3a9f791f59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_getParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2553)

- [`archive\DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L15158)

  Требуется v1.4.0+. Ссылка на префикс (словарь одноразового использования) для распаковки. Это операция, обратная ZSTD_CCtx_refPrefix(), и она должна использовать тот же префикс, который использовался при сжатии. Префикс используется **только один раз**: - ZSTD_decompressDCtx() использует его ровно для одного вызова, включая все frame в объединенном вводе. Вызов использует префикс, даже если входные данные пусты, содержат только пропускаемые frame или выдают ошибку. - ZSTD_decompressStream() использует его до тех пор, пока первый frame не будет полностью декодирован и сброшен, на что указывает return value 0. Сюда входят пустые frame и frame с возможностью пропуска, даже если они не производят вывода. function явного словаря ZSTD_decompress_usingDict() и ZSTD_decompress_usingDDict() вместо этого используют argument словаря и не используют префикс, настроенный в DCtx.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
  Примечание 1: добавление любого префикса (включая NULL или префикс нулевого размера) делает недействительным любой ранее установленный префикс или словарь, включая справочную таблицу с несколькими DDict.
  Успешная загрузка или ссылка на другой словарь или вызов ZSTD_initDStream() также отбрасывает префикс.
  Примечание. 2: имеется ссылка на buffer префикса. Он **должен** пережить декомпрессию.
  Он должен оставаться неизменным до тех пор, пока не вернется одноразовый вызов, не завершится потоковый frame или пока префикс не будет явно отброшен.
  Примечание 3: по умолчанию префикс рассматривается как необработанный контент (ZSTD_dct_rawContent).
  Используйте ZSTD_DCtx_refPrefix_advanced() для изменения dictMode (Экспериментальный раздел). Примечание 4: Ссылка на префикс необработанного содержимого практически не требует затрат ни процессора, ни memory.
  Полный словарь обходится дороже, так как требует построения таблиц.

  **Форма вызова [`ZSTD_DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L15158):**

  ```lm2
  archive\zstd\DCtx_refPrefix(input_dctx input_prefix input_prefixSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44930](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44930)

  Источник: [zstd.h:1260](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1260) · [zstd.h:1298](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1298)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_5756e43130beb926).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_refPrefix](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1298)

- [`archive\DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15177)

  То же, что и ZSTD_DCtx_refPrefix(), но дает более точный контроль над интерпретацией содержимого префикса (автоматически? принудительный необработанный режим (по умолчанию)? только полный режим?). Префикс имеет такое же поведение одноразового использования и сброса, как описано в ZSTD_DCtx_refPrefix().

  **Форма вызова [`ZSTD_DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15177):**

  ```lm2
  archive\zstd\DCtx_refPrefix_advanced(input_dctx input_prefix input_prefixSize input_dictContentType)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44923](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44923)

  Источник: [zstd.h:2532](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2532) · [zstd.h:2537](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2537)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_2d37a56a395a1ca0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_refPrefix_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2537)

- [`archive\DCtx_setFormat`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d3c29a0d00eaf687)

  **Форма вызова `ZSTD_DCtx_setFormat`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:45018](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45018)

  Источник: [zstd.h:2677](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2677)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d3c29a0d00eaf687).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_setFormat](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2677)

- [`archive\DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L15341)

  Отказывается выделять внутренние buffer для frame, требующих размера окна, превышающего предусмотренный предел. Это защищает context декодера от резервирования слишком большого количества memory для себя (потенциальный сценарий атаки). Этот parameter полезен только в потоковом режиме, поскольку в однопроходном режиме внутренний buffer не выделяется. По умолчанию context распаковки принимает все размеры окон <= (1 << ZSTD_WINDOWLOG_LIMIT_DEFAULT)

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L15341):**

  ```lm2
  archive\zstd\DCtx_setMaxWindowSize(input_dctx input_maxWindowSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:45006](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45006)

  Источник: [zstd.h:2539](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2539) · [zstd.h:2546](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2546)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_80731b804c70b4db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_setMaxWindowSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2546)

- [`archive\DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L15076)

  Установите один parameter сжатия, выбранный перечислением ZSTD_dParameter. Все parameter имеют допустимые границы. Границы можно запросить с помощью ZSTD_dParam_getBounds(). Предоставление значения за пределами границы либо зафиксирует его, либо вызовет ошибку (в зависимости от parameter). Установка parameter возможна только во время инициализации frame (до начала распаковки).

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).

  **Форма вызова [`ZSTD_DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L15076):**

  ```lm2
  archive\zstd\DCtx_setParameter(input_dctx input_param input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:45108](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45108)

  Источник: [zstd.h:705](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L705) · [zstd.h:712](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L712)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a93ca57ef335f1e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_setParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L712)

- [`archive\adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L14158)

  Оптимизировать parameters для заданных `srcSize` и `dictSize`. Если `srcSize` неизвестен, используйте ZSTD_CONTENTSIZE_UNKNOWN. При отсутствии dictionary `dictSize` должен быть `0`. cPar может быть недопустимым: в возвращаемой @return struct все parameters ограничиваются допустимым range. Эта function никогда не завершается ошибкой (wide contract)

  **Форма вызова [`ZSTD_adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L14158):**

  ```lm2
  archive\zstd\adjustCParams(input_cPar input_srcSize input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:25216](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25216)

  Источник: [zstd.h:2032](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2032) · [zstd.h:2038](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2038)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_af69013399075e52).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_adjustCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2038)

- [`archive\cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13802)

  Все parameter должны принадлежать интервалу с нижней и верхней границей, иначе они либо вызовут ошибку, либо будут автоматически ограничены.

  **Результат:** : structure ZSTD_bounds, содержащая
  - field статуса ошибки, которое необходимо проверить с помощью ZSTD_isError().
  - нижняя и верхняя границы, оба включительно

  **Форма вызова [`ZSTD_cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13802):**

  ```lm2
  archive\zstd\cParam_getBounds(input_cParam)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24002](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24002)

  Источник: [zstd.h:575](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L575) · [zstd.h:582](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0638446e33efbb21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_cParam_getBounds](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L582)

- [`archive\checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L13838)

  Убедитесь, что значения параметров находятся в пределах разрешенного диапазона.

  **Результат:** 0 в случае успеха или error code (можно проверить с помощью ZSTD_isError())

  **Форма вызова [`ZSTD_checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L13838):**

  ```lm2
  archive\zstd\checkCParams(input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24992](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24992)

  Источник: [zstd.h:2027](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2027) · [zstd.h:2030](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2030)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b869fe1f5d9a625d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_checkCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2030)

- [`archive\createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15906)

  ZSTD_CCtx_params : Краткое руководство : - ZSTD_createCCtxParams() : Создать structure ZSTD_CCtx_params - ZSTD_CCtxParams_setParameter() : Поместить parameter один за другим в существующую structure ZSTD_CCtx_params. Это похоже на ZSTD_CCtx_setParameter(). - ZSTD_CCtx_setParametersUsingCCtxParams() : Применить parameter к существующему CCtx. Эти parameter будут применяться ко всем последующим frame. - ZSTD_compressStream2(): выполнить сжатие с использованием CCtx. - ZSTD_freeCCtxParams() : Освободить memory, принять pointer NULL.

  **Форма вызова [`ZSTD_createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15906):**

  ```lm2
  archive\zstd\createCCtxParams()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:23924](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23924)

  Источник: [zstd.h:2437](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2437) · [zstd.h:2454](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2454)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_3dc4ec7ad278a871).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2454)

- [`archive\dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13909)

  Все parameter должны принадлежать интервалу с нижней и верхней границей, иначе они либо вызовут ошибку, либо будут автоматически ограничены.

  **Результат:** : structure ZSTD_bounds, содержащая
  - field статуса ошибки, которое необходимо проверить с помощью ZSTD_isError().
  - как нижняя, так и верхняя границы включительно

  **Форма вызова [`ZSTD_dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13909):**

  ```lm2
  archive\zstd\dParam_getBounds(input_dParam)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:45023](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45023)

  Источник: [zstd.h:696](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L696) · [zstd.h:703](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L703)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_566072334303ae06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_dParam_getBounds](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L703)

- [`archive\estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16143)

  **Форма вызова [`ZSTD_estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16143):**

  ```lm2
  archive\zstd\estimateCCtxSize_usingCCtxParams(input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:25358](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25358)

  Источник: [zstd.h:1855](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1855)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_63daf399bfb00f0a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateCCtxSize_usingCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1855)

- [`archive\estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13822)

  **Форма вызова [`ZSTD_estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13822):**

  ```lm2
  archive\zstd\estimateCCtxSize_usingCParams(input_cParams)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:25377](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25377)

  Источник: [zstd.h:1854](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1854)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d7d6a878e04b7eca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateCCtxSize_usingCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1854)

- [`archive\estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16148)

  **Форма вызова [`ZSTD_estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16148):**

  ```lm2
  archive\zstd\estimateCStreamSize_usingCCtxParams(input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:25419](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25419)

  Источник: [zstd.h:1880](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1880)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e17b59ec85ca081b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateCStreamSize_usingCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1880)

- [`archive\estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13827)

  **Форма вызова [`ZSTD_estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13827):**

  ```lm2
  archive\zstd\estimateCStreamSize_usingCParams(input_cParams)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:25443](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25443)

  Источник: [zstd.h:1879](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1879)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_af004c4456b31fea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateCStreamSize_usingCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1879)

- [`archive\freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16014)

  принять pointer NULL

  **Форма вызова [`ZSTD_freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16014):**

  ```lm2
  archive\zstd\freeCCtxParams(input_params)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:23929](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23929)

  Источник: [zstd.h:2455](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2455)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a988b594bb4a21c9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_freeCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2455)

- [`archive\getCParams`](../../docs/core_catalog/bindings/archive.lm2#L14450)

  **Результат:** structure ZSTD_compressionParameters для выбранного уровня сжатия и расчетное значение srcSize.
  `estimatedSrcSize`  не являются обязательными, выберите 0, если неизвестно.

  **Форма вызова [`ZSTD_getCParams`](../../docs/core_catalog/bindings/archive.lm2#L14450):**

  ```lm2
  archive\zstd\getCParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:32045](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-32045)

  Источник: [zstd.h:2017](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2017) · [zstd.h:2020](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2020)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a3addaaba370fde2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2020)

- [`archive\getParams`](../../docs/core_catalog/bindings/archive.lm2#L14466)

  то же, что ZSTD_getCParams(), но @return полный object `ZSTD_parameters` вместо подкомпонента `ZSTD_compressionParameters`. Все field `ZSTD_frameParameters` установлены по умолчанию: contentSize=1, checksum=0, noDictID=0.

  **Форма вызова [`ZSTD_getParams`](../../docs/core_catalog/bindings/archive.lm2#L14466):**

  ```lm2
  archive\zstd\getParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:32071](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-32071)

  Источник: [zstd.h:2022](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2022) · [zstd.h:2025](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2025)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_622bc55c200ead3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2025)

- [`archive\gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L12295)

  Установите размер внутреннего buffer, используемый function этой библиотеки для размера файла. Размер buffer по умолчанию составляет 8192 byte. Эту function необходимо вызывать после gzopen() или gzdopen() и перед любыми другими вызовами, которые читают или записывают файл. Выделение буферной memory всегда откладывается до первого чтения или записи. Выделяется в три раза больший размер буферного пространства. Больший размер buffer, например, 64К или 128Кбайт, заметно увеличит скорость распаковки (чтения).

  **Форма вызова [`gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L12295):**

  ```lm2
  archive\zlib\gzsetparams(input_file input_level input_strategy)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzwrite.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-665)

  Источник: [gzwrite.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L664) · [zlib.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1434)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_f2ad655befc6e27c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
