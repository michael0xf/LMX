# Буферы и служебные операции

Буферы и служебные операции — библиотеки LZ4, LZMA SDK, miniz, MiniZip, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3224) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L13903) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_zlib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12291) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L991) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L8557) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |
| MiniZip | [Справка](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L10971) | Чтение и запись ZIP-архивов и поиск записей по имени. |

<a id="purpose-support"></a>
## Буферы и служебные операции

Контексты кодеков, буферы, таблицы поиска и средства параллельной обработки обслуживают основной цикл сжатия. Создание и освобождение должны относиться к одному семейству; сведения о версии и возможностях читаются отдельно.

### Выделение памяти и контексты

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `cctx`, `dctx`, `zcs`, `zds`, `pool`, `streamPtr`, `streamHCPtr` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `size`, `alloc`, `address`, `customMem` | Память, её ёмкость и выбранный аллокатор. Workspace предоставляют на всё время использования размещённого в нём состояния. |
| `func`, `param`, `opaque`, `signaled`, `initCount`, `maxCount`, `numThreads`, `affinity` | Функция потока с пользовательским параметром, начальное состояние события/семафора и параметры размещения потоков. |

- [`archive\AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6985)

  **Форма вызова [`AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6985):**

  ```lm2
  archive\lzma_sdk\AlignOffsetAlloc_CreateVTable(input_p)
  ```

  Источник: [Alloc.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-71) · [Адаптер LMX: archive.lm2:6980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6980) · [Alloc.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-69) · [Адаптер LMX: archive.lm2:6980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6980)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a840e354f802908e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5401)

  **Форма вызова [`AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5401):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_Create(input_p input_signaled)
  ```

  Источник: [Threads.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-173) · [Адаптер LMX: archive.lm2:5394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5394)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_90914f9d3a13ff56).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L6995)

  **Форма вызова [`AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L6995):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_CreateNotSignaled(input_p)
  ```

  Источник: [Threads.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-174) · [Адаптер LMX: archive.lm2:6990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6990)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_45ec1972e46fec82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L7000)

  **Форма вызова [`AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L7000):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_OptCreate_And_Reset(input_p)
  ```

  Источник: [Threads.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-256) · [Адаптер LMX: archive.lm2:6990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6990)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_28d847c3263ec752).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7763)

  **Форма вызова [`BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7763):**

  ```lm2
  archive\lzma_sdk\BigAlloc(input_size)
  ```

  Источник: [Alloc.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-53) · [Адаптер LMX: archive.lm2:7758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7758)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_eae20e335b424a73).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\BigFree`](../../docs/core_catalog/bindings/archive.lm2#L6939)

  **Форма вызова [`BigFree`](../../docs/core_catalog/bindings/archive.lm2#L6939):**

  ```lm2
  archive\lzma_sdk\BigFree(input_address)
  ```

  Источник: [Alloc.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-54) · [Адаптер LMX: archive.lm2:6935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6935)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_81c2d4af3b85613f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\createStream`](../../docs/core_catalog/bindings/archive.lm2#L2753)

  -****************************** function потоковой передачи ******************************

  **Форма вызова [`LZ4_createStream`](../../docs/core_catalog/bindings/archive.lm2#L2753):**

  ```lm2
  archive\lz4\createStream()
  ```

  <a id="worked-capi_3ba7b90f4e0e1228"></a>
  **Пример на LMX · `LZ4_createStream`**

  Сохраним адрес, возвращённый `createStream`, и проверим его перед обращением к данным.

  ```lm2
  @archive\lz4\LZ4_stream_t: address := archive\lz4\createStream()
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [lz4.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1661)

  Источник: [lz4.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1656) · [lz4.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-340) · [Адаптер LMX: archive.lm2:2747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2747)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_3ba7b90f4e0e1228).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:340 (lz4: LZ4_createStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-340) · [Адаптер LMX: archive.lm2:2747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2747)

- [`archive\createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2744)

  Эти function создают и освобождают memory для состояния потоковой передачи LZ4 HC . Вновь созданные состояния автоматически инициализируются. Одно и то же состояние можно использовать несколько раз подряд, начиная с LZ4_resetStreamHC_fast() для запуска нового stream блоков.

  **Форма вызова [`LZ4_createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2744):**

  ```lm2
  archive\lz4\createStreamHC()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распределение

  </details>

  **Реализация C:** [lz4hc.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1655)

  Источник: [lz4hc.c:1653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1653) · [lz4hc.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-106) · [Адаптер LMX: archive.lm2:2736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2736)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_67b9f928e1b7b43e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\freeStream`](../../docs/core_catalog/bindings/archive.lm2#L2880)

  **Форма вызова [`LZ4_freeStream`](../../docs/core_catalog/bindings/archive.lm2#L2880):**

  ```lm2
  archive\lz4\freeStream(input_streamPtr)
  ```

  **Реализация C:** [lz4.c:1705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1705)

  Источник: [lz4.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-341) · [Адаптер LMX: archive.lm2:2875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2875)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_44ea28d740122cb9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:341 (lz4: LZ4_freeStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-341) · [Адаптер LMX: archive.lm2:2875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2875)

- [`archive\freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2870)

  **Форма вызова [`LZ4_freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2870):**

  ```lm2
  archive\lz4\freeStreamHC(input_streamHCPtr)
  ```

  **Реализация C:** [lz4hc.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1665)

  Источник: [lz4hc.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-113) · [Адаптер LMX: archive.lm2:2864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2864)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f4a4e9f9feb23246).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5679)

  **Форма вызова [`ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5679):**

  ```lm2
  archive\lzma_sdk\ManualResetEvent_Create(input_p input_signaled)
  ```

  Источник: [Threads.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-171) · [Адаптер LMX: archive.lm2:5672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5672)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fc64aeac41e0f916).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L7221)

  **Форма вызова [`ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L7221):**

  ```lm2
  archive\lzma_sdk\ManualResetEvent_CreateNotSignaled(input_p)
  ```

  Источник: [Threads.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-172) · [Адаптер LMX: archive.lm2:7216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7216)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4d3679c85b996b1f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L5708)

  **Форма вызова [`MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L5708):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
  ```

  Источник: [LzFindMt.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=ru#line-104) · [Адаптер LMX: archive.lm2:5695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5695)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_15551a859b7b8309).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5720)

  **Форма вызова [`MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5720):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_CreateVTable(input_p input_vTable)
  ```

  Источник: [LzFindMt.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=ru#line-106) · [Адаптер LMX: archive.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5713)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_02ae59eb95277dff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L5766)

  **Форма вызова [`MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L5766):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
  ```

  Источник: [LzFind.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-99) · [Адаптер LMX: archive.lm2:5753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5753)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ec1d568e1489a8eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5778)

  **Форма вызова [`MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5778):**

  ```lm2
  archive\lzma_sdk\MatchFinder_CreateVTable(input_p input_vTable)
  ```

  Источник: [LzFind.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-142) · [Адаптер LMX: archive.lm2:5771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9aee373ca7867b61).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L5731)

  **Форма вызова [`MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L5731):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Free(input_p input_alloc)
  ```

  Источник: [LzFind.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-102) · [Адаптер LMX: archive.lm2:5725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5725)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c2cdd034a93dcdfa).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7768)

  **Форма вызова [`MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7768):**

  ```lm2
  archive\lzma_sdk\MidAlloc(input_size)
  ```

  Источник: [Alloc.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-32) · [Адаптер LMX: archive.lm2:7758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7758)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_35ec9d373ef14646).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MidFree`](../../docs/core_catalog/bindings/archive.lm2#L6944)

  **Форма вызова [`MidFree`](../../docs/core_catalog/bindings/archive.lm2#L6944):**

  ```lm2
  archive\lzma_sdk\MidFree(input_address)
  ```

  Источник: [Alloc.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-33) · [Адаптер LMX: archive.lm2:6935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6935)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6dca5f3800472f9b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7395)

  **Форма вызова [`MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7395):**

  ```lm2
  archive\lzma_sdk\MtProgressThunk_CreateVTable(input_p)
  ```

  Источник: [MtCoder.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=ru#line-38) · [Адаптер LMX: archive.lm2:7390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7390) · [MtCoder.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=ru#line-36) · [Адаптер LMX: archive.lm2:7390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7390)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9f871b498a7b2046).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7786)

  разрешено, так как free(NULL) MyAlloc(0) : возвращает NULL : но malloc(0) разрешено возвращать NULL или non_NULL MyRealloc(NULL, 0) : returns NULL : но realloc(NULL, 0) может возвращать NULL или non_NULL. MyRealloc() аналогичен realloc() в следующих случаях: MyRealloc(non_NULL, 0) :  возвращает NULL и всегда вызывает MyFree(ptr) MyRealloc(NULL, non_ZERO) :  возвращает NULL, если выделение не удалось. MyRealloc(non_NULL, non_ZERO) :  возвращает NULL, если не удалось перераспределение.

  **Форма вызова [`MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7786):**

  ```lm2
  archive\lzma_sdk\MyAlloc(input_size)
  ```

  Источник: [Alloc.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-11) · [Адаптер LMX: archive.lm2:7777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7777) · [Alloc.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-21) · [Адаптер LMX: archive.lm2:7777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7777)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fdaaec6546c064eb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyFree`](../../docs/core_catalog/bindings/archive.lm2#L6949)

  **Форма вызова [`MyFree`](../../docs/core_catalog/bindings/archive.lm2#L6949):**

  ```lm2
  archive\lzma_sdk\MyFree(input_address)
  ```

  Источник: [Alloc.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-22) · [Адаптер LMX: archive.lm2:6935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6935)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_50edf92c04c9fa3d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L6588)

  **Форма вызова [`MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L6588):**

  ```lm2
  archive\lzma_sdk\MyRealloc(input_address input_size)
  ```

  Источник: [Alloc.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-23) · [Адаптер LMX: archive.lm2:6581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6581)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_995b18af81b1d421).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L5873)

  **Форма вызова [`Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L5873):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Alloc(input_p input_size input_alloc)
  ```

  **Реализация C:** [Ppmd7.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-92)

  Источник: [Ppmd7.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-107) · [Адаптер LMX: archive.lm2:5864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5864)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a4393a2a7c06427f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L5859)

  **Форма вызова [`Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L5859):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Free(input_p input_alloc)
  ```

  **Реализация C:** [Ppmd7.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-84)

  Источник: [Ppmd7.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-108) · [Адаптер LMX: archive.lm2:5853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5853)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_66ee8b34b2b5e9a7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L5937)

  **Форма вызова [`Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L5937):**

  ```lm2
  archive\lzma_sdk\Semaphore_Create(input_p input_initCount input_maxCount)
  ```

  Источник: [Threads.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-181) · [Адаптер LMX: archive.lm2:5929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5929)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_50f6fe8945c11884).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L5944)

  **Форма вызова [`Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L5944):**

  ```lm2
  archive\lzma_sdk\Semaphore_OptCreateInit(input_p input_initCount input_maxCount)
  ```

  Источник: [Threads.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-182) · [Адаптер LMX: archive.lm2:5929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5929)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_643fd9fea1b0664d).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L6141)

  **Форма вызова [`Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L6141):**

  ```lm2
  archive\lzma_sdk\Thread_Create(input_p input_func input_param)
  ```

  Источник: [Threads.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-138) · [Адаптер LMX: archive.lm2:6132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6132)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_001f7fa8d8478dc0).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L6157)

  **Форма вызова [`Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L6157):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_Affinity(input_p input_func input_param input_affinity)
  ```

  Источник: [Threads.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-139) · [Адаптер LMX: archive.lm2:6146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6146)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d2724a75ee394086).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L6173)

  **Форма вызова [`Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L6173):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_CpuSet(input_p input_func input_param input_cpuSet)
  ```

  Источник: [Threads.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-147) · [Адаптер LMX: archive.lm2:6162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6162)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5f33c35acd21637f).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L6191)

  **Форма вызова [`Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L6191):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_Group(input_p input_func input_param input_group input_affinityMask)
  ```

  Источник: [Threads.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-143) · [Адаптер LMX: archive.lm2:6178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6178)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b9ee5d4d4e242871).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L6295)

  **Форма вызова [`Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L6295):**

  ```lm2
  archive\lzma_sdk\Xz_Free(input_p input_alloc)
  ```

  Источник: [Xz.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-126) · [Адаптер LMX: archive.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6289) · [Xz.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-122) · [Адаптер LMX: archive.lm2:6289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6289)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_63e63a3775cbcf5b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L6419)

  **Форма вызова [`Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L6419):**

  ```lm2
  archive\lzma_sdk\Xzs_Free(input_p input_alloc)
  ```

  Источник: [Xz.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-142) · [Адаптер LMX: archive.lm2:6412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6412) · [Xz.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-138) · [Адаптер LMX: archive.lm2:6412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6412)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1f42c4c91a787cc2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L16204)

  **Фрагмент исходного примера:**

  ```c
   * This function writes the dictionary id, and content size into the header.
   * But, it doesn't use a checksum. You can control these options using the
   * advanced API: ZSTD_CCtx_setParameter(), ZSTD_CCtx_refCDict(),
   * and ZSTD_compress2().
   */
  ZSTD_CCtx* const cctx = ZSTD_createCCtx();
  CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
  size_t const cSize = ZSTD_compress_usingCDict(cctx, cBuff, cBuffSize, fBuff, fSize, cdict);
  CHECK_ZSTD(cSize);

  saveFile_orDie(oname, cBuff, cSize);

  /* success */
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L16204):**

  ```lm2
  archive\zstd\createCCtx()
  ```

  **Реализация C:** [zstd.c:23668](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23668)

  Источник: [zstd.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-303) · [Адаптер LMX: archive.lm2:16199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16199) · [dictionary_compression.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=ru#line-53)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_48a996bd5f8619db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:303 (zstd: ZSTD_createCCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-303) · [Адаптер LMX: archive.lm2:16199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16199)

- [`archive\createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14202)

  **Форма вызова [`ZSTD_createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14202):**

  ```lm2
  archive\zstd\createCCtx_advanced(input_customMem)
  ```

  **Реализация C:** [zstd.c:23687](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23687)

  Источник: [zstd.h:1960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1960) · [Адаптер LMX: archive.lm2:14197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14197)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_2ef482ee099ffa8e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1960 (zstd: ZSTD_createCCtx_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1960) · [Адаптер LMX: archive.lm2:14197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14197)

- [`archive\createCStream`](../../docs/core_catalog/bindings/archive.lm2#L16224)

  **Форма вызова [`ZSTD_createCStream`](../../docs/core_catalog/bindings/archive.lm2#L16224):**

  ```lm2
  archive\zstd\createCStream()
  ```

  **Реализация C:** [zstd.c:29519](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29519)

  Источник: [zstd.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-809) · [Адаптер LMX: archive.lm2:16219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16219)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_de49286640ae8dd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:809 (zstd: ZSTD_createCStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-809) · [Адаптер LMX: archive.lm2:16219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16219)

- [`archive\createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14211)

  **Форма вызова [`ZSTD_createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14211):**

  ```lm2
  archive\zstd\createCStream_advanced(input_customMem)
  ```

  **Реализация C:** [zstd.c:29530](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29530)

  Источник: [zstd.h:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1961) · [Адаптер LMX: archive.lm2:14206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14206)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0c816f0d0bef0ce0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1961 (zstd: ZSTD_createCStream_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1961) · [Адаптер LMX: archive.lm2:14206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14206)

- [`archive\createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L16232)

  **Фрагмент исходного примера:**

  ```c
  /* Decompress using the dictionary.
   * If you need to control the decompression parameters, then use the
   * advanced API: ZSTD_DCtx_setParameter(), ZSTD_DCtx_refDDict(), and
   * ZSTD_decompressDCtx().
   */
  ZSTD_DCtx* const dctx = ZSTD_createDCtx();
  CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
  size_t const dSize = ZSTD_decompress_usingDDict(dctx, rBuff, rSize, cBuff, cSize, ddict);
  CHECK_ZSTD(dSize);
  /* When zstd knows the content size, it will error if it doesn't match. */
  CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

  /* success */
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L16232):**

  ```lm2
  archive\zstd\createDCtx()
  ```

  **Реализация C:** [zstd.c:43436](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43436)

  Источник: [zstd.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-326) · [Адаптер LMX: archive.lm2:16227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16227) · [dictionary_decompression.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9717a8c1ea09e8b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:326 (zstd: ZSTD_createDCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-326) · [Адаптер LMX: archive.lm2:16227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16227)

- [`archive\createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14220)

  **Форма вызова [`ZSTD_createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14220):**

  ```lm2
  archive\zstd\createDCtx_advanced(input_customMem)
  ```

  **Реализация C:** [zstd.c:43431](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43431)

  Источник: [zstd.h:1962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1962) · [Адаптер LMX: archive.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14215)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b0b8b0ddbe49a107).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1962 (zstd: ZSTD_createDCtx_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1962) · [Адаптер LMX: archive.lm2:14215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14215)

- [`archive\createDStream`](../../docs/core_catalog/bindings/archive.lm2#L16240)

  **Форма вызова [`ZSTD_createDStream`](../../docs/core_catalog/bindings/archive.lm2#L16240):**

  ```lm2
  archive\zstd\createDStream()
  ```

  **Реализация C:** [zstd.c:44867](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44867)

  Источник: [zstd.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-941) · [Адаптер LMX: archive.lm2:16235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16235)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_27799ab343d77f2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:941 (zstd: ZSTD_createDStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-941) · [Адаптер LMX: archive.lm2:16235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16235)

- [`archive\createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14229)

  **Форма вызова [`ZSTD_createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14229):**

  ```lm2
  archive\zstd\createDStream_advanced(input_customMem)
  ```

  **Реализация C:** [zstd.c:44878](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44878)

  Источник: [zstd.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1963) · [Адаптер LMX: archive.lm2:14224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14224)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_23d5343fcde9726c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1963 (zstd: ZSTD_createDStream_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1963) · [Адаптер LMX: archive.lm2:14224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14224)

- [`archive\createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16579)

  **Форма вызова [`ZSTD_createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16579):**

  ```lm2
  archive\zstd\createThreadPool(input_numThreads)
  ```

  **Реализация C:** [zstd.c:7925](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-7925)

  Источник: [zstd.h:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1983) · [Адаптер LMX: archive.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16574)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_90a57ad6d60eae0c).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1983 (zstd: ZSTD_createThreadPool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1983) · [Адаптер LMX: archive.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16574)

- [`archive\freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L16296)

  совместим с pointer NULL

  **Фрагмент исходного примера:**

  ```c
      saveFile_orDie(oname, cBuff, cSize);

      /* success */
      printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

      ZSTD_freeCCtx(cctx);   /* never fails */
      free(fBuff);
      free(cBuff);
  }


  static char* createOutFilename_orDie(const char* filename)
  {
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L16296):**

  ```lm2
  archive\zstd\freeCCtx(input_cctx)
  ```

  **Реализация C:** [zstd.c:23756](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23756)

  Источник: [zstd.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-304) · [Адаптер LMX: archive.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16290) · [dictionary_compression.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=ru#line-63)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e3f5c3c6e141fcc6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:304 (zstd: ZSTD_freeCCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-304) · [Адаптер LMX: archive.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16290)

- [`archive\freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L16346)

  принять pointer NULL

  **Форма вызова [`ZSTD_freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L16346):**

  ```lm2
  archive\zstd\freeCStream(input_zcs)
  ```

  **Реализация C:** [zstd.c:29535](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29535)

  Источник: [zstd.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-810) · [Адаптер LMX: archive.lm2:16340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16340)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e48f3c63ea7fe5c7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:810 (zstd: ZSTD_freeCStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-810) · [Адаптер LMX: archive.lm2:16340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16340)

- [`archive\freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L16375)

  принять pointer NULL

  **Фрагмент исходного примера:**

  ```c
      CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

      /* success */
      printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

      ZSTD_freeDCtx(dctx);
      free(rBuff);
      free(cBuff);
  }


  int main(int argc, const char** argv)
  {
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L16375):**

  ```lm2
  archive\zstd\freeDCtx(input_dctx)
  ```

  **Реализация C:** [zstd.c:43476](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43476)

  Источник: [zstd.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-327) · [Адаптер LMX: archive.lm2:16360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16360) · [dictionary_decompression.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9519bc16376e96aa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:327 (zstd: ZSTD_freeDCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-327) · [Адаптер LMX: archive.lm2:16360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16360)

- [`archive\freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L16402)

  принять pointer NULL

  **Форма вызова [`ZSTD_freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L16402):**

  ```lm2
  archive\zstd\freeDStream(input_zds)
  ```

  **Реализация C:** [zstd.c:44883](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44883)

  Источник: [zstd.h:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-942) · [Адаптер LMX: archive.lm2:16396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16396)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_529d7b119ee8f933).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:942 (zstd: ZSTD_freeDStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-942) · [Адаптер LMX: archive.lm2:16396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16396)

- [`archive\freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16419)

  принять pointer NULL

  **Форма вызова [`ZSTD_freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16419):**

  ```lm2
  archive\zstd\freeThreadPool(input_pool)
  ```

  **Реализация C:** [zstd.c:8018](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-8018)

  Источник: [zstd.h:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1984) · [Адаптер LMX: archive.lm2:16414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16414)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b625862812a3c2ab).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1984 (zstd: ZSTD_freeThreadPool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1984) · [Адаптер LMX: archive.lm2:16414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16414)

- [`archive\miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L9092)

  **Форма вызова [`miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L9092):**

  ```lm2
  archive\miniz\miniz_def_alloc_func(input_opaque input_items input_size)
  ```

  **Реализация C:** [miniz.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

  Источник: [miniz_common.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=ru#line-80) · [Адаптер LMX: archive.lm2:9084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9084) · [miniz.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_7687a9cdfa1ee41d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L10457)

  **Форма вызова [`miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L10457):**

  ```lm2
  archive\miniz\miniz_def_free_func(input_opaque input_address)
  ```

  **Реализация C:** [miniz.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-171)

  Источник: [miniz_common.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=ru#line-81) · [Адаптер LMX: archive.lm2:10452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10452) · [miniz.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_58f211be646b16de).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L9048)

  **Форма вызова [`miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L9048):**

  ```lm2
  archive\miniz\miniz_def_realloc_func(input_opaque input_address input_items input_size)
  ```

  **Реализация C:** [miniz.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-176)

  Источник: [miniz_common.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_common.h&lang=ru#line-82) · [Адаптер LMX: archive.lm2:9039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-9039) · [miniz.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0ffb49fc8737b301).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\mz_free`](../../docs/core_catalog/bindings/archive.lm2#L10468)

  mz_free() внутренне использует макрос MZ_FREE() (который по умолчанию вызывает free(), если вы не изменили макрос MZ_MALLOC) для освобождения блока, выделенного из heap.

  **Форма вызова [`mz_free`](../../docs/core_catalog/bindings/archive.lm2#L10468):**

  ```lm2
  archive\miniz\mz_free(input_p)
  ```

  **Реализация C:** [miniz.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-161)

  Источник: [miniz.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-245) · [Адаптер LMX: archive.lm2:10461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10461) · [miniz.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-246) · [Адаптер LMX: archive.lm2:10461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10461)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0ec4fb639fcb5067).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:246 (miniz: mz_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-246) · [Адаптер LMX: archive.lm2:10461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10461)

- [`archive\z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7773)

  **Форма вызова [`z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7773):**

  ```lm2
  archive\lzma_sdk\z7_AlignedAlloc(input_size)
  ```

  Источник: [Alloc.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-25) · [Адаптер LMX: archive.lm2:7758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7758)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f1defc5b6872b893).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L6963)

  **Форма вызова [`z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L6963):**

  ```lm2
  archive\lzma_sdk\z7_AlignedFree(input_p)
  ```

  Источник: [Alloc.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-26) · [Адаптер LMX: archive.lm2:6953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6953)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bbdda0adf6b5f3a9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

### Потоки, события и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `cs`, `cctx`, `pool`, `h` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `addend`, `progress`, `inSize`, `outSize`, `res`, `num`, `numGroups`, `startGroup` | Счётчик или сведения о прогрессе: обработанные входные/выходные объёмы, результат и выбранная группа рабочих потоков. |

- [`archive\CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L7061)

  **Форма вызова [`CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L7061):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Delete(input_cs)
  ```

  Источник: [Threads.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-247) · [Адаптер LMX: archive.lm2:7057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7057)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f75c164ad7ec90b1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L7066)

  **Форма вызова [`CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L7066):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Enter(input_cs)
  ```

  Источник: [Threads.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-248) · [Адаптер LMX: archive.lm2:7057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7057)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2c069425a15a5aea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L7080)

  **Форма вызова [`CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L7080):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Init(input_p)
  ```

  Источник: [Threads.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-187) · [Адаптер LMX: archive.lm2:7075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7075)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0e29c4cc0e1cc50d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L7071)

  **Форма вызова [`CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L7071):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Leave(input_cs)
  ```

  Источник: [Threads.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-249) · [Адаптер LMX: archive.lm2:7057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7057)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_154423e34bfa02f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L7105)

  **Форма вызова [`Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L7105):**

  ```lm2
  archive\lzma_sdk\Event_Close(input_p)
  ```

  Источник: [Threads.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-218) · [Адаптер LMX: archive.lm2:7100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7100)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_019441e4d53cf820).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L7110)

  **Форма вызова [`Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L7110):**

  ```lm2
  archive\lzma_sdk\Event_Reset(input_p)
  ```

  Источник: [Threads.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-170) · [Адаптер LMX: archive.lm2:7100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7100)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a6c750fdea97b767).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L7115)

  **Форма вызова [`Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L7115):**

  ```lm2
  archive\lzma_sdk\Event_Set(input_p)
  ```

  Источник: [Threads.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-169) · [Адаптер LMX: archive.lm2:7100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7100)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_42860ba0a64c2595).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L7120)

  **Форма вызова [`Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L7120):**

  ```lm2
  archive\lzma_sdk\Event_Wait(input_p)
  ```

  Источник: [Threads.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-217) · [Адаптер LMX: archive.lm2:7100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7100)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1ccd7fff138dfe5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L4150)

  **Форма вызова [`Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L4150):**

  ```lm2
  archive\lzma_sdk\Handle_WaitObject(input_h)
  ```

  Источник: [Threads.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-42) · [Адаптер LMX: archive.lm2:4145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4145)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0e9f6d0a4fac6cf0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L7674)

  **Форма вызова [`InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L7674):**

  ```lm2
  archive\lzma_sdk\InterlockedDecrement(input_addend)
  ```

  Источник: [Threads.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-252) · [Адаптер LMX: archive.lm2:7669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7669)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b50c3dff15bacb2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L7679)

  **Форма вызова [`InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L7679):**

  ```lm2
  archive\lzma_sdk\InterlockedIncrement(input_addend)
  ```

  Источник: [Threads.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-251) · [Адаптер LMX: archive.lm2:7669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7669)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8619afe34679b9b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L7302)

  **Форма вызова [`MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L7302):**

  ```lm2
  archive\lzma_sdk\MtCoder_Code(input_p)
  ```

  Источник: [MtCoder.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=ru#line-136) · [Адаптер LMX: archive.lm2:7297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7297)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c1e196b2e7279b82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7310)

  **Форма вызова [`MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7310):**

  ```lm2
  archive\lzma_sdk\MtCoder_Construct(input_p)
  ```

  Источник: [MtCoder.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=ru#line-134) · [Адаптер LMX: archive.lm2:7306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7306)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_996a3b21e3253d90).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7315)

  **Форма вызова [`MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7315):**

  ```lm2
  archive\lzma_sdk\MtCoder_Destruct(input_p)
  ```

  Источник: [MtCoder.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtCoder.h&lang=ru#line-135) · [Адаптер LMX: archive.lm2:7306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7306)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_24b6c73f3d88ef09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L7379)

  **Форма вызова [`MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L7379):**

  ```lm2
  archive\lzma_sdk\MtProgress_GetError(input_p)
  ```

  <a id="worked-capi_0572204ee180fa13"></a>
  **Пример на LMX · `MtProgress_GetError`**

  Соберём входные данные для `MtProgress_GetError` в одном описании метода.

  ```lm2
  ReadMtProgressGetError:
      @archive\lzma_sdk\CMtProgress: p
      return: archive\lzma_sdk\SRes
      run:
          return: archive\lzma_sdk\MtProgress_GetError(p)
  ```

  При вызове `run` получим значение типа `SRes`. Его можно передать следующему методу с таким же типом входа.

  Источник: [MtDec.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=ru#line-36) · [Адаптер LMX: archive.lm2:7373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7373) · [MtDec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=ru#line-31) · [Адаптер LMX: archive.lm2:7373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7373)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0572204ee180fa13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L5822)

  **Форма вызова [`MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L5822):**

  ```lm2
  archive\lzma_sdk\MtProgress_Init(input_p input_progress)
  ```

  Источник: [MtDec.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=ru#line-33) · [Адаптер LMX: archive.lm2:5815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5815) · [MtDec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=ru#line-31) · [Адаптер LMX: archive.lm2:5815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5815)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_378cd2be3c74be7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L5848)

  **Форма вызова [`MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L5848):**

  ```lm2
  archive\lzma_sdk\MtProgress_ProgressAdd(input_p input_inSize input_outSize)
  ```

  Источник: [MtDec.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=ru#line-35) · [Адаптер LMX: archive.lm2:5839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5839) · [MtDec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=ru#line-31) · [Адаптер LMX: archive.lm2:5839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5839)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_700ad6e3c0bcadef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L7385)

  **Форма вызова [`MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L7385):**

  ```lm2
  archive\lzma_sdk\MtProgress_Progress_ST(input_p)
  ```

  Источник: [MtDec.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=ru#line-34) · [Адаптер LMX: archive.lm2:7373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7373) · [MtDec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=ru#line-31) · [Адаптер LMX: archive.lm2:7373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7373)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d634784551208bb4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L5834)

  **Форма вызова [`MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L5834):**

  ```lm2
  archive\lzma_sdk\MtProgress_SetError(input_p input_res)
  ```

  Источник: [MtDec.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=ru#line-37) · [Адаптер LMX: archive.lm2:5827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5827) · [MtDec.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FMtDec.h&lang=ru#line-31) · [Адаптер LMX: archive.lm2:5827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5827)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1c7a3683e020d9ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L7493)

  **Форма вызова [`Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L7493):**

  ```lm2
  archive\lzma_sdk\Semaphore_Close(input_p)
  ```

  Источник: [Threads.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-238) · [Адаптер LMX: archive.lm2:7488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7488)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cbbac3ae80ea81f9).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L7498)

  **Форма вызова [`Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L7498):**

  ```lm2
  archive\lzma_sdk\Semaphore_Release1(input_p)
  ```

  Источник: [Threads.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-184) · [Адаптер LMX: archive.lm2:7488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7488)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5066e7d365b195a9).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L5924)

  **Форма вызова [`Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L5924):**

  ```lm2
  archive\lzma_sdk\Semaphore_ReleaseN(input_p input_num)
  ```

  Источник: [Threads.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-183) · [Адаптер LMX: archive.lm2:5917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5917)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2db4164d6bc8d494).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L7503)

  **Форма вызова [`Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L7503):**

  ```lm2
  archive\lzma_sdk\Semaphore_Wait(input_p)
  ```

  Источник: [Threads.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-237) · [Адаптер LMX: archive.lm2:7488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7488)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c2112f2f32071215).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L7573)

  **Форма вызова [`ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L7573):**

  ```lm2
  archive\lzma_sdk\ThreadNextGroup_GetNext(input_p)
  ```

  Источник: [Threads.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-157) · [Адаптер LMX: archive.lm2:7568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7568) · [Threads.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-154) · [Адаптер LMX: archive.lm2:7568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7568)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e78321a45061d3f5).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L6127)

  **Форма вызова [`ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L6127):**

  ```lm2
  archive\lzma_sdk\ThreadNextGroup_Init(input_p input_numGroups input_startGroup)
  ```

  Источник: [Threads.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-156) · [Адаптер LMX: archive.lm2:6120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6120) · [Threads.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-154) · [Адаптер LMX: archive.lm2:6120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6120)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a024fae4902e247a).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L7558)

  **Форма вызова [`Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L7558):**

  ```lm2
  archive\lzma_sdk\Thread_Close(input_p)
  ```

  Источник: [Threads.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-83) · [Адаптер LMX: archive.lm2:7553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7553)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_256df3f9057a57c2).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L7563)

  **Форма вызова [`Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L7563):**

  ```lm2
  archive\lzma_sdk\Thread_Wait_Close(input_p)
  ```

  Источник: [Threads.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-140) · [Адаптер LMX: archive.lm2:7553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7553)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2264742d1be4ffc3).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L15022)

  **Форма вызова [`ZSTD_CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L15022):**

  ```lm2
  archive\zstd\CCtx_refThreadPool(input_cctx input_pool)
  ```

  **Реализация C:** [zstd.c:24928](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24928)

  Источник: [zstd.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1985) · [Адаптер LMX: archive.lm2:15015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15015)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_7e3f469b101f525b).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1985 (zstd: ZSTD_CCtx_refThreadPool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1985) · [Адаптер LMX: archive.lm2:15015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15015)

### Возможности процессора

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size`, `pc`, `state` | Для преобразования инструкций data — изменяемые байты, size — их число, pc — адрес начала блока; state переносит состояние между порциями. |
| `name`, `numItems`, `buf`, `bufSize`, `val`, `function`, `a`, `flags` | Аргументы системного запроса или настройки: строковый буфер, выбранная функция CPUID, параметры страниц и порог выделения памяти. |

- [`archive\CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L6776)

  **Форма вызова [`CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L6776):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AES()
  ```

  **Реализация C — варианты исходников:** [CpuArch.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-459) · [CpuArch.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-855)

  Источник: [CpuArch.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-679) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c582f59ae58c28ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L6784)

  #define MY_PF_SSSE3_INSTRUCTIONS_AVAILABLE 36 #define MY_PF_SSE4_1_INSTRUCTIONS_AVAILABLE 37 #define MY_PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38 #define MY_PF_AVX_INSTRUCTIONS_AVAILABLE 39 #define MY_PF_AVX2_INSTRUCTIONS_AVAILABLE 40 #define MY_PF_AVX512F_INSTRUCTIONS_AVAILABLE 41

  **Форма вызова [`CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L6784):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX()
  ```

  **Реализация C:** [CpuArch.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-646)

  Источник: [CpuArch.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-638) · [CpuArch.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-680) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_52cfaa9f009e8a94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6789)

  **Форма вызова [`CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6789):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX2()
  ```

  **Реализация C:** [CpuArch.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-706)

  Источник: [CpuArch.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-681) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a47506ef3bc93ebb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L6794)

  **Форма вызова [`CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L6794):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX512F_AVX512VL()
  ```

  **Реализация C:** [CpuArch.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-722)

  Источник: [CpuArch.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-682) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d7824457f35ea9ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L6799)

  **Форма вызова [`CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L6799):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CMOV()
  ```

  **Реализация C:** [CpuArch.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-421)

  Источник: [CpuArch.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-684) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f04d01dd518d977e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L6809)

  **Форма вызова [`CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L6809):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRYPTO()
  ```

  **Реализация C:** [CpuArch.c:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-788)

  Источник: [CpuArch.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-699) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_565a367ae57cb878).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L6814)

  **Форма вызова [`CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L6814):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_NEON()
  ```

  **Реализация C — варианты исходников:** [CpuArch.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-789) · [CpuArch.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-830) · [CpuArch.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-904) · [CpuArch.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-920)

  Источник: [CpuArch.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-696) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c8150c777608f132).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L6819)

  **Форма вызова [`CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L6819):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_PageGB()
  ```

  **Реализация C:** [CpuArch.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-767)

  Источник: [CpuArch.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-691) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7c7518aadd760ace).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L6845)

  **Форма вызова [`CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L6845):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE()
  ```

  **Реализация C:** [CpuArch.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-429)

  Источник: [CpuArch.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-685) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9da3ab7cee06be3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L6850)

  **Форма вызова [`CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L6850):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE2()
  ```

  **Реализация C:** [CpuArch.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-438)

  Источник: [CpuArch.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-686) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4af4cf51e493b35e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L6855)

  **Форма вызова [`CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L6855):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE41()
  ```

  **Реализация C:** [CpuArch.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-469)

  Источник: [CpuArch.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-688) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ffccfa8f4b710e81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L6860)

  **Форма вызова [`CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L6860):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSSE3()
  ```

  **Реализация C:** [CpuArch.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-464)

  Источник: [CpuArch.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-687) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bb2ed2a38975b3de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6865)

  **Форма вызова [`CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6865):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_VAES_AVX2()
  ```

  **Реализация C:** [CpuArch.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-750)

  Источник: [CpuArch.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-683) · [Адаптер LMX: archive.lm2:6771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6771)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8010c6263cdb9338).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5209)

  **Форма вызова [`z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5209):**

  ```lm2
  archive\lzma_sdk\z7_BranchConvSt_X86_Dec(input_data input_size input_pc input_state)
  ```

  Источник: [Bra.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-27) · [Адаптер LMX: archive.lm2:5197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5197)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ff151bc923abdc1f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5088)

  **Форма вызова [`z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5088):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM64_Dec(input_data input_size input_pc)
  ```

  Источник: [Bra.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-34) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0c9ce546919d813e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5104)

  **Форма вызова [`z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5104):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARMT_Dec(input_data input_size input_pc)
  ```

  Источник: [Bra.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-36) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_35bfc5d3cd7c5b31).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5120)

  **Форма вызова [`z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5120):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM_Dec(input_data input_size input_pc)
  ```

  Источник: [Bra.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-35) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_eef83e40d737c30b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5136)

  **Форма вызова [`z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5136):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_IA64_Dec(input_data input_size input_pc)
  ```

  Источник: [Bra.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-39) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_83b03597fad83491).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5152)

  **Форма вызова [`z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5152):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_PPC_Dec(input_data input_size input_pc)
  ```

  Источник: [Bra.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-37) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_18ed28288f3866e2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5168)

  **Форма вызова [`z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5168):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_RISCV_Dec(input_data input_size input_pc)
  ```

  Источник: [Bra.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-40) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_dc33850622dff097).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5184)

  **Форма вызова [`z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5184):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_SPARC_Dec(input_data input_size input_pc)
  ```

  Источник: [Bra.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBra.h&lang=ru#line-38) · [Адаптер LMX: archive.lm2:5078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_faec3c867d44ea03).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L5019)

  **Форма вызова [`z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L5019):**

  ```lm2
  archive\lzma_sdk\z7_LargePage_Set(input_flags input_pageSize input_threshold)
  ```

  Источник: [Alloc.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAlloc.h&lang=ru#line-51) · [Адаптер LMX: archive.lm2:5011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5011)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c062609fa27ee2a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L6449)

  SwapBytes.h — фильтр преобразования байтового обмена 2023-04-02 : Игорь Павлов: Public Domain

  **Форма вызова [`z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L6449):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytes2(input_data input_numItems)
  ```

  <a id="worked-capi_af4a9199a63fb5ff"></a>
  **Пример на LMX · `z7_SwapBytes2`**

  Посчитаем вызовы `z7_SwapBytes2` при обработке очередного элемента.

  ```lm2
  if: hasItem
      archive\lzma_sdk\z7_SwapBytes2(data numItems)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [SwapBytes.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=ru#line-1) · [Адаптер LMX: archive.lm2:6441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6441) · [SwapBytes.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=ru#line-11) · [Адаптер LMX: archive.lm2:6441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6441)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_af4a9199a63fb5ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L6564)

  **Форма вызова [`z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L6564):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytes4(input_data input_numItems)
  ```

  Источник: [SwapBytes.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=ru#line-12) · [Адаптер LMX: archive.lm2:6558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6558)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5458b0869ad0b376).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6921)

  **Форма вызова [`z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6921):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytesPrepare()
  ```

  Источник: [SwapBytes.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSwapBytes.h&lang=ru#line-13) · [Адаптер LMX: archive.lm2:6900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6900)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5a9b04cfcbe9285d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L5061)

  MY_HWCAP_CHECK_FUNC (SHA3)

  **Форма вызова [`z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L5061):**

  ```lm2
  archive\lzma_sdk\z7_sysctlbyname_Get(input_name input_buf input_bufSize)
  ```

  **Реализация C:** [CpuArch.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-956)

  Источник: [CpuArch.c:942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-942) · [CpuArch.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-713) · [Адаптер LMX: archive.lm2:5051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5051)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_19e9ddf857a22d2f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L5046)

  **Форма вызова [`z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L5046):**

  ```lm2
  archive\lzma_sdk\z7_sysctlbyname_Get_UInt32(input_name input_val)
  ```

  **Реализация C:** [CpuArch.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-961)

  Источник: [CpuArch.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-714) · [Адаптер LMX: archive.lm2:5039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5039)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3108367a2ce8d9cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L4979)

  **Форма вызова [`z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L4979):**

  ```lm2
  archive\lzma_sdk\z7_x86_cpuid(input_a input_function)
  ```

  **Реализация C — варианты исходников:** [CpuArch.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-84) · [CpuArch.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-147) · [CpuArch.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-195)

  Источник: [CpuArch.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-671) · [Адаптер LMX: archive.lm2:4972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4972)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_63c63ab0931369dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L6897)

  **Форма вызова [`z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L6897):**

  ```lm2
  archive\lzma_sdk\z7_x86_cpuid_GetMaxFunc()
  ```

  **Реализация C — варианты исходников:** [CpuArch.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-152) · [CpuArch.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-161)

  Источник: [CpuArch.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-672) · [Адаптер LMX: archive.lm2:6892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6892)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ca4d8666c20ba872).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

### Ключи и блочное шифрование

| Аргументы | Назначение и использование |
| --- | --- |
| `ivAes`, `aes`, `iv`, `key`, `keySize` | Состояние AES, начальный вектор и ключ. keySize измеряется в байтах и допускает 16, 24 или 32; iv содержит 16 байтов. |
| `data`, `numBlocks` | AES изменяет `data` на месте; `numBlocks` — число 16-байтовых блоков. |

- [`archive\AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L6532)

  ivAes - 16-байтовый pointer на iv+keyMode+roundKeys последовательность: UInt32[AES_NUM_IVMRK_WORDS]

  **Форма вызова [`AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L6532):**

  ```lm2
  archive\lzma_sdk\AesCbc_Init(input_ivAes input_iv)
  ```

  Источник: [Aes.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-27) · [Адаптер LMX: archive.lm2:6525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6525) · [Aes.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-28) · [Адаптер LMX: archive.lm2:6525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6525)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2676b74105034e19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L6504)

  **Форма вызова [`AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L6504):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code(input_ivAes input_data input_numBlocks)
  ```

  Источник: [Aes.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-49) · [Адаптер LMX: archive.lm2:6454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6454)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_20946b57b8db9665).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L6512)

  **Форма вызова [`AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L6512):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code_HW(input_ivAes input_data input_numBlocks)
  ```

  Источник: [Aes.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-53) · [Адаптер LMX: archive.lm2:6454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6454)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_05da4b3a9aca36f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6520)

  **Форма вызова [`AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6520):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code_HW_256(input_ivAes input_data input_numBlocks)
  ```

  Источник: [Aes.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-56) · [Адаптер LMX: archive.lm2:6454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6454)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a0c674a8a37988a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L6874)

  Вызовите AesGenTables один раз перед другими function AES.

  **Форма вызова [`AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L6874):**

  ```lm2
  archive\lzma_sdk\AesGenTables()
  ```

  <a id="worked-capi_fc7b57454c26dcce"></a>
  **Пример на LMX · `AesGenTables`**

  Посчитаем вызовы `AesGenTables` при обработке очередного элемента.

  ```lm2
  if: hasItem
      archive\lzma_sdk\AesGenTables()
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  Источник: [Aes.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-13) · [Адаптер LMX: archive.lm2:6868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6868) · [Aes.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-14) · [Адаптер LMX: archive.lm2:6868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6868)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fc7b57454c26dcce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L6546)

  **Форма вызова [`Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L6546):**

  ```lm2
  archive\lzma_sdk\Aes_SetKey_Dec(input_aes input_key input_keySize)
  ```

  Источник: [Aes.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FAes.h&lang=ru#line-25) · [Адаптер LMX: archive.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6537)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7892b6e326a9b602).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

### Параметры кодека и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `cctx`, `zcs`, `dctx`, `zds` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `pledgedSrcSize`, `maxCompressionLevel`, `maxWindowSize`, `compressionLevel` | Ожидаемый размер входа, предел окна или уровень сжатия. Эти параметры задают работу контекста и расчёт требуемой памяти. |
| `result`, `err`, `functionResult`, `code` | Результат, проверяемый на ошибку, или код для получения диагностического текста. |

- [`archive\sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L2710)

  То же, что и LZ4_compress_fast(), использует для своего состояния внешне выделенное пространство memory. Используйте LZ4_sizeofState(), чтобы узнать, сколько memory необходимо выделить, и выделяйте ее на границах 8-byte (обычно используя `malloc()`). Затем предоставьте этот buffer как `void* state` для function сжатия.

  **Форма вызова [`LZ4_sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L2710):**

  ```lm2
  archive\lz4\sizeofState()
  ```

  **Реализация C:** [lz4.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-780)

  Источник: [lz4.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-246) · [Адаптер LMX: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2696) · [lz4.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-252) · [Адаптер LMX: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2696)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_a3e61d7d0c1b5b30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:252 (lz4: LZ4_sizeofState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-252) · [Адаптер LMX: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2696)

- [`archive\sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2718)

  То же, что и LZ4_compress_HC(), но использование выделенного извне сегмента memory для `state`. `state` size обеспечивается LZ4_sizeofStateHC(). Сегмент memory должен быть выровнен по границам byte 8 (что обычный malloc() должен делать правильно).

  **Форма вызова [`LZ4_sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2718):**

  ```lm2
  archive\lz4\sizeofStateHC()
  ```

  **Реализация C:** [lz4hc.c:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1586)

  Источник: [lz4hc.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-77) · [Адаптер LMX: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2696) · [lz4hc.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-82) · [Адаптер LMX: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2696)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_1622b4c3fd922208).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2724)

  < номер версии библиотеки; полезно проверить версию dll; требуется версия 1.3.0+

  **Форма вызова [`LZ4_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2724):**

  ```lm2
  archive\lz4\versionNumber()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -************************************ Локальные утилиты
  ************************************

  </details>

  **Реализация C:** [lz4.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-777)

  Источник: [lz4.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-774) · [lz4.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-146) · [Адаптер LMX: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2696)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f872f19f87a72ee1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:146 (lz4: LZ4_versionNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-146) · [Адаптер LMX: archive.lm2:2696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2696)

- [`archive\versionString`](../../docs/core_catalog/bindings/archive.lm2#L2693)

  < string версии библиотеки; полезно проверить версию dll; требуется версия 1.7.5+

  **Форма вызова [`LZ4_versionString`](../../docs/core_catalog/bindings/archive.lm2#L2693):**

  ```lm2
  archive\lz4\versionString()
  ```

  **Реализация C:** [lz4.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-778)

  Источник: [lz4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-147) · [Адаптер LMX: archive.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2687)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_0e8e0a9aaf11a490).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:147 (lz4: LZ4_versionString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-147) · [Адаптер LMX: archive.lm2:2687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2687)

- [`archive\XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L3984)

  **Форма вызова [`XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L3984):**

  ```lm2
  archive\lzma_sdk\XzFlags_GetCheckSize(input_f)
  ```

  Источник: [Xz.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-104) · [Адаптер LMX: archive.lm2:3979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-3979)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_35830e5254859224).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L15275)

  Общий размер входных данных, подлежащих сжатию в один frame. Значение будет записано в заголовке frame, если только использование ZSTD_c_contentSizeFlag явно не запрещено. Это значение также будет контролироваться в конце frame и вызывать ошибку, если оно не будет соблюдено.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()). Примечание. 1 : pledgedSrcSize==0  на самом деле означает ноль, то есть пустой frame. Чтобы обозначить "unknown content size", передайте константу ZSTD_CONTENTSIZE_UNKNOWN.

  ZSTD_CONTENTSIZE_UNKNOWN  — значение по умолчанию для любого нового frame. Примечание. 2 : pledgedSrcSize  действителен только один раз для следующего frame. Он удаляется в конце frame и заменяется на ZSTD_CONTENTSIZE_UNKNOWN.

  Примечание 3: всякий раз, когда все входные данные предоставляются и используются в одном раунде, например, с помощью ZSTD_compress2() или немедленного вызова ZSTD_compressStream2(,,,ZSTD_e_end),
  , вместо этого это значение автоматически переопределяется srcSize.

  **Форма вызова [`ZSTD_CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L15275):**

  ```lm2
  archive\zstd\CCtx_setPledgedSrcSize(input_cctx input_pledgedSrcSize)
  ```

  **Реализация C:** [zstd.c:24813](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24813)

  Источник: [zstd.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-597) · [Адаптер LMX: archive.lm2:15258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15258) · [zstd.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-612) · [Адаптер LMX: archive.lm2:15258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15258)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e32c63bc2283ddaf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:612 (zstd: ZSTD_CCtx_setPledgedSrcSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-612) · [Адаптер LMX: archive.lm2:15258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15258)

- [`archive\CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L16252)

  Эти размеры buffer являются рекомендуемыми. Они не обязательны: ZSTD_compressStream*() с радостью принимает любой размер buffer как для ввода, так и для вывода. Соблюдение рекомендуемого размера лишь немного упрощает работу ZSTD_compressStream*(), уменьшая объем перетасовки и буферизации memory, что приводит к незначительной экономии производительности.

  **Фрагмент исходного примера:**

  ```c
  FILE* const fout = fopen_orDie(outName, "wb");
  /* Create the input and output buffers.
   * They may be any size, but we recommend using these functions to size them.
   * Performance will only suffer significantly for very tiny buffers.
   */
  size_t const buffInSize = ZSTD_CStreamInSize();
  void*  const buffIn  = malloc_orDie(buffInSize);
  size_t const buffOutSize = ZSTD_CStreamOutSize();
  void*  const buffOut = malloc_orDie(buffOutSize);

  /* Create the context. */
  ZSTD_CCtx* const cctx = ZSTD_createCCtx();
  CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L16252):**

  ```lm2
  archive\zstd\CStreamInSize()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Однако обратите внимание, что эти рекомендации даны с точки зрения вызывающей программы C.
  Если интерфейс потоковой передачи вызывается из какого-либо другого языка, особенно управляемого, такого как Java или Go, через интерфейс сторонней function, такой как jni или cgo, основное правило производительности — свести пересечение такого интерфейса к абсолютному минимуму.
  Нередко производительность тратится больше на интерфейс, чем на само сжатие.
  В этих случаях предпочтительнее использовать большие buffer, насколько это практически возможно, как для ввода, так и для вывода, чтобы уменьшить количество циклов туда и обратно.

  </details>

  **Реализация C:** [zstd.c:29544](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29544)

  Источник: [zstd.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-859) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243) · [zstd.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-872) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4ae0e367a636eb2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:872 (zstd: ZSTD_CStreamInSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-872) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)

- [`archive\CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L16258)

  <рекомендуемый размер output buffer. Гарантия успешной очистки хотя бы одного полного сжатого блока.

  **Фрагмент исходного примера:**

  ```c
   * They may be any size, but we recommend using these functions to size them.
   * Performance will only suffer significantly for very tiny buffers.
   */
  size_t const buffInSize = ZSTD_CStreamInSize();
  void*  const buffIn  = malloc_orDie(buffInSize);
  size_t const buffOutSize = ZSTD_CStreamOutSize();
  void*  const buffOut = malloc_orDie(buffOutSize);

  /* Create the context. */
  ZSTD_CCtx* const cctx = ZSTD_createCCtx();
  CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");

  /* Set any parameters you want.
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L16258):**

  ```lm2
  archive\zstd\CStreamOutSize()
  ```

  **Реализация C:** [zstd.c:29546](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29546)

  Источник: [zstd.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-873) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243) · [streaming_compression.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=ru#line-33)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_1ba8316f8ac7e521).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:873 (zstd: ZSTD_CStreamOutSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-873) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)

- [`archive\DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L16264)

  <рекомендуемый размер input buffer

  **Фрагмент исходного примера:**

  ```c
  #include "common.h"    // Helper functions, CHECK(), and CHECK_ZSTD()

  static void decompressFile_orDie(const char* fname)
  {
      FILE* const fin  = fopen_orDie(fname, "rb");
      size_t const buffInSize = ZSTD_DStreamInSize();
      void*  const buffIn  = malloc_orDie(buffInSize);
      FILE* const fout = stdout;
      size_t const buffOutSize = ZSTD_DStreamOutSize();  /* Guarantee to successfully flush at least one complete compressed block in all circumstances. */
      void*  const buffOut = malloc_orDie(buffOutSize);

      ZSTD_DCtx* const dctx = ZSTD_createDCtx();
      CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L16264):**

  ```lm2
  archive\zstd\DStreamInSize()
  ```

  <a id="worked-capi_4d8d9157edf28331"></a>
  **Пример на LMX · `ZSTD_DStreamInSize`**

  Сравним результат `DStreamInSize` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := archive\zstd\DStreamInSize()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [zstd.c:44891](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44891)

  Источник: [zstd.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-983) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243) · [streaming_decompression.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_decompression.c&lang=ru#line-20)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4d8d9157edf28331).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:983 (zstd: ZSTD_DStreamInSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-983) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)

- [`archive\DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L16271)

  <рекомендуемый размер output buffer. Гарантия успешной очистки хотя бы одного полного блока при любых обстоятельствах.

  **Фрагмент исходного примера:**

  ```c
  {
      FILE* const fin  = fopen_orDie(fname, "rb");
      size_t const buffInSize = ZSTD_DStreamInSize();
      void*  const buffIn  = malloc_orDie(buffInSize);
      FILE* const fout = stdout;
      size_t const buffOutSize = ZSTD_DStreamOutSize();  /* Guarantee to successfully flush at least one complete compressed block in all circumstances. */
      void*  const buffOut = malloc_orDie(buffOutSize);

      ZSTD_DCtx* const dctx = ZSTD_createDCtx();
      CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");

      /* This loop assumes that the input file is one or more concatenated zstd
       * streams. This example won't work if there is trailing non-zstd data at
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L16271):**

  ```lm2
  archive\zstd\DStreamOutSize()
  ```

  **Реализация C:** [zstd.c:44892](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44892)

  Источник: [zstd.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-984) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243) · [streaming_decompression.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_decompression.c&lang=ru#line-23)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c144a9956e42118b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:984 (zstd: ZSTD_DStreamOutSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-984) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)

- [`archive\estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L14400)

  ZSTD_estimate*() : эти function позволяют оценить использование memory будущим {D,C}Ctx до его создания. Это полезно в сочетании с ZSTD_initStatic(), что позволяет использовать статический buffer для состояния ZSTD_CCtx*.

  **Форма вызова [`ZSTD_estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L14400):**

  ```lm2
  archive\zstd\estimateCCtxSize(input_maxCompressionLevel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ZSTD_estimateCCtxSize() предоставит достаточно большой бюджет memory для сжатия данных любого размера с использованием однократного сжатия ZSTD_compressCCtx() или ZSTD_compress2(), связанного с любым уровнем сжатия до заданного максимального.
  Оценка предполагает, что входные данные могут быть сколь угодно большими, что является худшим случаем.

  Обратите внимание, что оценка размера специфична для однократного сжатия, она недействительна для потоковой передачи (см. ZSTD_estimateCStreamSize*()) и других потенциальных способов использования состояния ZSTD_CCtx*.

  Когда srcSize может быть привязан к известному значению, а скорее к "small", это знание можно использовать для более точной оценки бюджета, поскольку состоянию ZSTD_CCtx* потребуется меньше memory для небольших входных данных.
  Эту более точную оценку можно обеспечить, используя более сложные function ZSTD_estimateCCtxSize_usingCParams(), которые можно использовать в тандеме с ZSTD_getCParams(), и ZSTD_estimateCCtxSize_usingCCtxParams(), которые можно использовать в тандеме с ZSTD_CCtxParams_setParameter().
  Оба могут использоваться для оценки memory с использованием пользовательских parameter сжатия и произвольных ограничений srcSize.

  Примечание. Поддерживается только однопоточное сжатие.
  ZSTD_estimateCCtxSize_usingCCtxParams() вернет error code, если ZSTD_c_nbWorkers >= 1.

  </details>

  **Реализация C:** [zstd.c:25407](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25407)

  Источник: [zstd.h:1826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1826) · [Адаптер LMX: archive.lm2:14392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392) · [zstd.h:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1853) · [Адаптер LMX: archive.lm2:14392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_71d2b336e05d254d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1853 (zstd: ZSTD_estimateCCtxSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1853) · [Адаптер LMX: archive.lm2:14392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392)

- [`archive\estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L14409)

  ZSTD_estimateCStreamSize() предоставит достаточно большой бюджет memory для потокового сжатия с использованием любого уровня сжатия вплоть до указанного максимального. Он также будет считать размер src произвольным "large", что является наихудшим сценарием. Если известно, что srcSize всегда мал, ZSTD_estimateCStreamSize_usingCParams() может обеспечить более точную оценку.

  **Форма вызова [`ZSTD_estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L14409):**

  ```lm2
  archive\zstd\estimateCStreamSize(input_maxCompressionLevel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ZSTD_estimateCStreamSize() предоставит достаточно большой бюджет memory для потокового сжатия с использованием любого уровня сжатия вплоть до указанного максимального. Он также будет считать размер src произвольным "large", что является наихудшим сценарием. Если известно, что srcSize всегда мал, ZSTD_estimateCStreamSize_usingCParams() может обеспечить более точную оценку.

  ZSTD_estimateCStreamSize_usingCParams() можно использовать в тандеме с ZSTD_getCParams() для создания cParams из compressionLevel. ZSTD_estimateCStreamSize_usingCCtxParams()  можно использовать в тандеме с ZSTD_CCtxParams_setParameter(). Поддерживается только однопоточное сжатие.

  Эта function вернет error code, если ZSTD_c_nbWorkers >= 1. Примечание. Оценка размера CStream верна только для однопоточного сжатия.

  ZSTD_estimateCStreamSize_usingCCtxParams() вернет error code, если ZSTD_c_nbWorkers >= 1. Примечание. function 2 : ZSTD_estimateCStreamSize*  в настоящее время несовместимы с производителем последовательностей на уровне блоков API. Оценки размера предполагают, что внешний производитель последовательности не зарегистрирован.

  Бюджет memory ZSTD_DStream зависит от размера окна фрейма.
  Эту информацию можно передать вручную, используя ZSTD_estimateDStreamSize, или вычесть из допустимого заголовка frame, используя ZSTD_estimateDStreamSize_fromFrame(); Любой frame, запрашивающий размер окна больше указанного максимального, будет отклонен.

  Примечание: если потоковая передача инициализируется с помощью function ZSTD_init?Stream_usingDict(), будет создан внутренний ?Dict, дополнительный размер которого здесь не оценивается.
  В этом случае общий размер можно получить, добавив ZSTD_estimate?DictSize.

  </details>

  **Реализация C:** [zstd.c:25466](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25466)

  Источник: [zstd.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1858) · [Адаптер LMX: archive.lm2:14392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392) · [zstd.h:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1878) · [Адаптер LMX: archive.lm2:14392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_54b1dee9d87ca3d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1878 (zstd: ZSTD_estimateCStreamSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1878) · [Адаптер LMX: archive.lm2:14392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14392)

- [`archive\estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L16276)

  **Форма вызова [`ZSTD_estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L16276):**

  ```lm2
  archive\zstd\estimateDCtxSize()
  ```

  **Реализация C:** [zstd.c:43353](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43353)

  Источник: [zstd.h:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1856) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4593046add561c9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1856 (zstd: ZSTD_estimateDCtxSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1856) · [Адаптер LMX: archive.lm2:16243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16243)

- [`archive\estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L16570)

  **Форма вызова [`ZSTD_estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L16570):**

  ```lm2
  archive\zstd\estimateDStreamSize(input_maxWindowSize)
  ```

  **Реализация C:** [zstd.c:45200](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45200)

  Источник: [zstd.h:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1881) · [Адаптер LMX: archive.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16565)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b12d9dc9727f1800).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1881 (zstd: ZSTD_estimateDStreamSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1881) · [Адаптер LMX: archive.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16565)

- [`archive\getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L16561)

  преобразовать результат в error code, который можно сравнить со списком перечисления ошибок

  **Форма вызова [`ZSTD_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L16561):**

  ```lm2
  archive\zstd\getErrorCode(input_functionResult)
  ```

  **Реализация C:** [zstd.c:16061](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16061)

  Источник: [zstd.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-282) · [Адаптер LMX: archive.lm2:16555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16555)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_76814638b8f45501).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:282 (zstd: ZSTD_getErrorCode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-282) · [Адаптер LMX: archive.lm2:16555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16555)

- [`archive\getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16589)

  < предоставляет читаемую string из результата function

  **Форма вызова [`ZSTD_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16589):**

  ```lm2
  archive\zstd\getErrorName(input_result)
  ```

  **Реализация C:** [zstd.c:16057](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16057)

  Источник: [zstd.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-283) · [Адаптер LMX: archive.lm2:16583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16583)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_44bbfeb8d8ce01cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:283 (zstd: ZSTD_getErrorName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-283) · [Адаптер LMX: archive.lm2:16583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16583)

- [`archive\getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L14068)

  < То же, что ZSTD_getErrorName, но с использованием argument перечисления `ZSTD_ErrorCode`.

  **Форма вызова [`ZSTD_getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L14068):**

  ```lm2
  archive\zstd\getErrorString(input_code)
  ```

  **Реализация C:** [zstd.c:16065](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16065)

  Источник: [zstd_errors.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd_errors.h&lang=ru#line-100) · [Адаптер LMX: archive.lm2:14062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14062)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_58f634ae736cf2c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd_errors.h:100 (zstd: ZSTD_getErrorString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd_errors.h&lang=ru#line-100) · [Адаптер LMX: archive.lm2:14062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14062)

- [`archive\initCStream_srcSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e78c155bac5860e5)

  **Форма вызова `ZSTD_initCStream_srcSize`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29654](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29654)

  Источник: [zstd.h:2714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2714) · [Описание LMX: archives_zstd.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e78c155bac5860e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2714 (zstd: ZSTD_initCStream_srcSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2714) · [Описание LMX: archives_zstd.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-214)

- [`archive\isError`](../../docs/core_catalog/bindings/archive.lm2#L16600)

  Большинство function ZSTD_*, возвращающих значение size_t, можно проверить на наличие ошибок с помощью ZSTD_isError().

  **Результат:** 1 в случае ошибки, 0 в противном случае.

  **Фрагмент исходного примера:**

  ```c
   */
  CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_compressionLevel, cLevel) );
  CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_checksumFlag, 1) );
  if (nbThreads > 1) {
      size_t const r = ZSTD_CCtx_setParameter(cctx, ZSTD_c_nbWorkers, nbThreads);
      if (ZSTD_isError(r)) {
          fprintf (stderr, "Note: the linked libzstd library doesn't support multithreading. "
                           "Reverting to single-thread mode. \n");
      }
  }

  /* This loop read from the input file, compresses that entire chunk,
   * and writes all output produced to the output file.
  ```

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_isError`](../../docs/core_catalog/bindings/archive.lm2#L16600):**

  ```lm2
  archive\zstd\isError(input_result)
  ```

  **Реализация C:** [zstd.c:16053](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16053)

  Источник: [zstd.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-276) · [Адаптер LMX: archive.lm2:16593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16593) · [zstd.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-281) · [Адаптер LMX: archive.lm2:16593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16593)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9dd75f33780541a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:281 (zstd: ZSTD_isError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-281) · [Адаптер LMX: archive.lm2:16593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16593)

- [`archive\sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L16443)

  ZSTD_sizeof_*() : требуется версия 1.4.0+. Эти function определяют использование memory _current_ для выбранного object. Обратите внимание, что использование объектной memory может меняться (увеличиваться или уменьшаться) с течением времени.

  **Форма вызова [`ZSTD_sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L16443):**

  ```lm2
  archive\zstd\sizeof_CCtx(input_cctx)
  ```

  **Реализация C:** [zstd.c:23781](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23781)

  Источник: [zstd.h:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1303) · [Адаптер LMX: archive.lm2:16436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16436) · [zstd.h:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1306) · [Адаптер LMX: archive.lm2:16436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16436)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_94accdbfaea32920).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1306 (zstd: ZSTD_sizeof_CCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1306) · [Адаптер LMX: archive.lm2:16436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16436)

- [`archive\sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L16490)

  **Форма вызова [`ZSTD_sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L16490):**

  ```lm2
  archive\zstd\sizeof_CStream(input_zcs)
  ```

  **Реализация C:** [zstd.c:23791](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23791)

  Источник: [zstd.h:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1308) · [Адаптер LMX: archive.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16485)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_ca2a92c5df8c382a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1308 (zstd: ZSTD_sizeof_CStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1308) · [Адаптер LMX: archive.lm2:16485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16485)

- [`archive\sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L16500)

  **Форма вызова [`ZSTD_sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L16500):**

  ```lm2
  archive\zstd\sizeof_DCtx(input_dctx)
  ```

  **Реализация C:** [zstd.c:43345](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43345)

  Источник: [zstd.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1307) · [Адаптер LMX: archive.lm2:16495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16495)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0831aef15fc5b10a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1307 (zstd: ZSTD_sizeof_DCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1307) · [Адаптер LMX: archive.lm2:16495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16495)

- [`archive\sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L16532)

  **Форма вызова [`ZSTD_sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L16532):**

  ```lm2
  archive\zstd\sizeof_DStream(input_zds)
  ```

  **Реализация C:** [zstd.c:45172](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45172)

  Источник: [zstd.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1309) · [Адаптер LMX: archive.lm2:16527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16527)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_df7c54bc0fbf57d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1309 (zstd: ZSTD_sizeof_DStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1309) · [Адаптер LMX: archive.lm2:16527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16527)

- [`archive\zstd\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L16285)

  Возвращает версию библиотеки времени выполнения, значение (MAJOR*100*100 + MINOR*100 + RELEASE).

  **Пример LMX:**

  ```lm2
  archive\zstd\versionNumber()
  ```

  Ожидаемый результат — `10600`.

  **Форма вызова [`ZSTD_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L16285):**

  ```lm2
  archive\zstd\versionNumber()
  ```

  **Реализация C:** [zstd.c:16041](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16041)

  Источник: [zstd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-117) · [Адаптер LMX: archive.lm2:16279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16279) · [zstd.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-119) · [Адаптер LMX: archive.lm2:16279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16279)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4ff949c990ba23b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:119 (zstd: ZSTD_versionNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-119) · [Адаптер LMX: archive.lm2:16279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16279)

- [`archive\zstd\versionString`](../../docs/core_catalog/bindings/archive.lm2#L16166)

  Вернуть версию библиотеки времени выполнения, например "1.4.5". Требуется версия 1.3.0+.

  **Форма вызова [`ZSTD_versionString`](../../docs/core_catalog/bindings/archive.lm2#L16166):**

  ```lm2
  archive\zstd\versionString()
  ```

  **Реализация C:** [zstd.c:16043](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16043)

  Источник: [zstd.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-126) · [Адаптер LMX: archive.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16160) · [zstd.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-128) · [Адаптер LMX: archive.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16160)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fb3d37ab8d5de945).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:128 (zstd: ZSTD_versionString)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-128) · [Адаптер LMX: archive.lm2:16160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16160)

- [`archive\zError`](../../docs/core_catalog/bindings/archive.lm2#L8595)

  **Форма вызова [`zError`](../../docs/core_catalog/bindings/archive.lm2#L8595):**

  ```lm2
  archive\miniz\zError(input_err)
  ```

  **Реализация в заголовке:** [miniz.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-591) · [Адаптер LMX: archive.lm2:8584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584)

  Источник: [miniz.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-591) · [Адаптер LMX: archive.lm2:8584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_60cab15d4f2f811e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:591 (miniz: zError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-591) · [Адаптер LMX: archive.lm2:8584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584)

- [`archive\mz_error`](../../docs/core_catalog/bindings/archive.lm2#L8590)

  Возвращает строковое описание указанного error code или NULL, если error code недействителен.

  **Форма вызова [`mz_error`](../../docs/core_catalog/bindings/archive.lm2#L8590):**

  ```lm2
  archive\miniz\mz_error(input_err)
  ```

  **Реализация C:** [miniz.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-599)

  Источник: [miniz.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-447) · [Адаптер LMX: archive.lm2:8584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584) · [miniz.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-448) · [Адаптер LMX: archive.lm2:8584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4b26e7e3cf4f523a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:448 (miniz: mz_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-448) · [Адаптер LMX: archive.lm2:8584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8584)

- [`archive\mz_version`](../../docs/core_catalog/bindings/archive.lm2#L10429)

  Возвращает string версии miniz.c.

  **Форма вызова [`mz_version`](../../docs/core_catalog/bindings/archive.lm2#L10429):**

  ```lm2
  archive\miniz\mz_version()
  ```

  **Реализация C:** [miniz.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-182)

  Источник: [miniz.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-351) · [Адаптер LMX: archive.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10423) · [miniz.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-352) · [Адаптер LMX: archive.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10423)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_52afddc21123888e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Исходник C: miniz.h:352 (miniz: mz_version)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-352) · [Адаптер LMX: archive.lm2:10423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10423)

- [`archive\zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L13395)

  основные function

  **Форма вызова [`zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L13395):**

  ```lm2
  archive\zlib\zlibVersion()
  ```

  **Реализация C:** [zutil.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=ru#line-27)

  Источник: [zlib.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-222) · [Адаптер LMX: archive.lm2:13389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13389) · [zlib.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-224) · [Адаптер LMX: archive.lm2:13389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13389)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_c55900f765c0a145).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\zlib\zError`](../../docs/core_catalog/bindings/archive.lm2#L12485)

  недокументированные function (не являются частью zlib API)

  **Форма вызова [`zError`](../../docs/core_catalog/bindings/archive.lm2#L12485):**

  ```lm2
  archive\zlib\zError(input_arg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортируется, чтобы обеспечить преобразование error code в string для compress() и uncompress().

  </details>

  **Реализация C:** [zutil.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=ru#line-139)

  Источник: [zutil.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=ru#line-136) · [zlib.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2043) · [Адаптер LMX: archive.lm2:12479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12479)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_8b91dc377e55149b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

<a id="example-capi_4ff949c990ba23b6"></a>
#### Пример на LMX · `ZSTD_versionNumber`

Проверим, доступна ли версия Zstandard 1.6.0 или новее. Номер складывается из старшей части, умноженной на 10 000, средней, умноженной на 100, и номера исправления.

```lm2
HasZstd16:
    return: int
    run:
        uint: version := archive\zstd\versionNumber()
        return: version >= 10600
```

Версии 1.6.0 соответствует 10600. Числовое сравнение учитывает все три части номера.

[`ZSTD_versionNumber`](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4ff949c990ba23b6) · [Исходные данные](../../docs/core_catalog/bindings/archives_zstd.help.lm2#L49) · [Проверка вызова](../../docs/core_catalog/bindings/archives_zstd.help.lm2#L62)

**Практические примеры**

- [Прочитать размер данных из кадра Zstandard](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#scenario-zstd-frame-size)
- [Использовать один контекст для разных сообщений](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#scenario-zstd-reuse-context)

### Состояние потока и алгоритмические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `zcs`, `cctx`, `dctx`, `zds`, `streamPtr`, `streamHCPtr`, `h` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `size`, `workspace`, `workspaceSize`, `alloc`, `buffer`, `stateBuffer` | Память, её ёмкость и выбранный аллокатор. Workspace предоставляют на всё время использования размещённого в нём состояния. |
| `file`, `size`, `buf`, `filename`, `offset`, `origin`, `fd`, `len` | Файловый поток, байтовый буфер и его длина; offset/origin выбирают позицию, filename или fd — источник. |
| `lenLimit`, `curMatch`, `pos`, `son`, `distances`, `maxLen`, `numItems`, `subValue` | Состояние поиска повторов: предел длины, текущая позиция и кандидат совпадения; distances принимает найденные длины и расстояния. |

- [`archive\Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L6975)

  Delta.h — Дельта-конвертер 2023-03-03 : Игорь Павлов: Общественное достояние

  **Форма вызова [`Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L6975):**

  ```lm2
  archive\lzma_sdk\Delta_Init(input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Delta.c -- Дельта-конвертер 2021-02-09 : Игорь Павлов : Public Domain

  </details>

  **Реализация C:** [Delta.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=ru#line-8)

  Источник: [Delta.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=ru#line-1) · [Delta.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.h&lang=ru#line-1) · [Адаптер LMX: archive.lm2:6968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6968)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a5ff9fe9acfe68f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L4967)

  **Форма вызова [`GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L4967):**

  ```lm2
  archive\lzma_sdk\GetMatchesSpec1(input_lenLimit input_curMatch input_pos input_buffer input_son input__cyclicBufferPos input__cyclicBufferSize input__cutValue input_distances input_maxLen)
  ```

  Источник: [LzFind.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-117) · [Адаптер LMX: archive.lm2:4946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4946)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_76e59a883c275a6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L7664)

  #pragma message(" ==== _GNU_SOURCE set") нам нужен _GNU_SOURCE для cpu_set_t, если мы компилируем для MUSL

  **Форма вызова [`HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L7664):**

  ```lm2
  archive\lzma_sdk\HandlePtr_Close(input_h)
  ```

  Источник: [Threads.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-21) · [Адаптер LMX: archive.lm2:7658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7658) · [Threads.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FThreads.h&lang=ru#line-41) · [Адаптер LMX: archive.lm2:7658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7658)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_231a075e47eb45ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L6576)

  Sort.h — function сортировки: Игорь Павлов: Public Domain

  **Форма вызова [`HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L6576):**

  ```lm2
  archive\lzma_sdk\HeapSort(input_p input_size)
  ```

  Источник: [Sort.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSort.h&lang=ru#line-1) · [Адаптер LMX: archive.lm2:6568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6568) · [Sort.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSort.h&lang=ru#line-11) · [Адаптер LMX: archive.lm2:6568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6568)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c92c38cdfc7401b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\initStream`](../../docs/core_catalog/bindings/archive.lm2#L2514)

  v1.9.0+ structure LZ4_stream_t должна быть инициализирована хотя бы один раз. Это делается автоматически при вызове LZ4_createStream(), но не тогда, когда structure просто объявлена в stack (например).

  **Форма вызова [`LZ4_initStream`](../../docs/core_catalog/bindings/archive.lm2#L2514):**

  ```lm2
  archive\lz4\initStream(input_stateBuffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте LZ4_initStream(), чтобы правильно инициализировать вновь объявленный LZ4_stream_t.
  Он также может инициализировать любой произвольный buffer достаточного размера и при инициализации возвращает pointer правильного type (@return).

  Примечание. Инициализация завершается неудачей, если не соблюдаются условия размера и alignment.
  В этом случае результат function — @return NULL.
  Примечание 2. structure LZ4_stream_t гарантирует правильное alignment и размер.
  Примечание 3. До версии 1.9.0 вместо этого используйте LZ4_resetStream().

  </details>

  **Реализация C:** [lz4.c:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1682)

  Источник: [lz4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-752) · [Адаптер LMX: archive.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2505) · [lz4.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-766) · [Адаптер LMX: archive.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2505)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4d134e20d5a29623).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:766 (lz4: LZ4_initStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-766) · [Адаптер LMX: archive.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2505)

- [`archive\initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2501)

  v1.9.0+ Требуется перед первым использованием статически выделенного LZ4_streamHC_t. До версии 1.9.0: вместо этого используйте LZ4_resetStreamHC().

  **Форма вызова [`LZ4_initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2501):**

  ```lm2
  archive\lz4\initStreamHC(input_buffer input_size)
  ```

  **Реализация C:** [lz4hc.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1675)

  Источник: [lz4hc.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-281) · [Адаптер LMX: archive.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2492) · [lz4hc.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-285) · [Адаптер LMX: archive.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2492)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2ca520f16aa82984).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\resetStream`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4a91aca907d594e4)

  устаревший (v1.11.0) LZ4_resetStream(s) заменяется на LZ4_initStream(s, sizeof(*s)) : поведение такое же, @s может содержать мусор. Чтобы запустить новый stream в уже инициализированном состоянии, LZ4_resetStream_fast(s) работает быстрее.

  **Форма вызова `LZ4_resetStream`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  resetStream устарел, используйте initStream(), который является более общим.

  </details>

  **Реализация C:** [lz4.c:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1694)

  Источник: [lz4.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1692) · [lz4.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-859) · [Описание LMX: systems_lz4.lmx:155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=ru#line-155)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4a91aca907d594e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:863 (lz4: LZ4_resetStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-863) · [Описание LMX: systems_lz4.lmx:155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=ru#line-155)

- [`archive\resetStreamHC`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_61605422b5ff3e24)

  устаревший (v1.11.0) LZ4_resetStreamHC(s, уровень) заменяется на: LZ4_initStreamHC(s, sizeof(*s)); LZ4_resetStreamHC_fast(s, уровень); То же поведение: @s может содержать мусор и инициализируется как состояние sizeof(LZ4_streamHC_t) byte. Чтобы запустить новый stream в уже инициализированном состоянии, можно использовать только LZ4_resetStreamHC_fast(s, level).

  **Форма вызова `LZ4_resetStreamHC`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализирует произвольные данные, например LZ4_initStreamHC() : его маркеру расширения нельзя доверять

  </details>

  **Реализация C:** [lz4hc.c:1698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1698)

  Источник: [lz4hc.c:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1697) · [lz4hc.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-297) · [Описание LMX: systems_lz4.lmx:156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_lz4.lmx&lang=ru#line-156)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_61605422b5ff3e24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L2130)

  Эти function сжимают данные последовательными блоками любого размера, используя предыдущие блоки в качестве словаря, чтобы улучшить степень сжатия. Одним из ключевых предположений является то, что предыдущие блоки (вплоть до 64 KB) ) остаются доступными для чтения при сжатии следующих блоков. Существует исключение для ring buffer, которые могут быть меньше, чем 64 KB. . Сценарий ring buffer автоматически обнаруживается и обрабатывается в LZ4_compress_HC_continue().

  **Форма вызова [`LZ4_resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L2130):**

  ```lm2
  archive\lz4\resetStreamHC_fast(input_streamHCPtr input_compressionLevel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перед началом сжатия состояние должно быть выделено и правильно инициализировано.
  LZ4_createStreamHC() делает и то, и другое, хотя уровень сжатия установлен на LZ4HC_CLEVEL_DEFAULT.

  Выбор уровня сжатия можно выполнить с помощью LZ4_resetStreamHC_fast() (запускает новый stream) или LZ4_setCompressionLevel() (в любое время, между блоками в одном stream) (экспериментально).
  LZ4_resetStreamHC_fast() работает только с состояниями, которые были правильно инициализированы хотя бы один раз, что автоматически происходит, когда состояние создается с помощью LZ4_createStreamHC().

  После сброса первый "fictional block" может быть назначен исходным словарем с помощью LZ4_loadDictHC() (необязательно).
  Примечание. Чтобы LZ4_loadDictHC() создал правильную structure данных, необходимо установить уровень сжатия _before_ при загрузке словаря.

  Вызовите LZ4_compress_HC_continue() для сжатия каждого последующего блока.
  Количество блоков не ограничено.
  Предыдущие входные блоки, включая исходный словарь, если он присутствует, должны оставаться доступными и неизмененными во время сжатия.

  Разрешено обновлять уровень сжатия в любое время между блоками, используя LZ4_setCompressionLevel() (экспериментально).

  Размер buffer должен быть рассчитан на обработку наихудших сценариев (см. LZ4_compressBound(), это обеспечивает успешное сжатие).
  В случае сбоя API не гарантирует восстановление, поэтому состояние _must_ будет сброшено.
  Чтобы гарантировать успешное сжатие, когда размер buffer @dst не может быть >= LZ4_compressBound(), рассмотрите возможность использования LZ4_compress_HC_continue_destSize().

  Всякий раз, когда предыдущие входные блоки не могут быть сохранены неизмененными на месте во время сжатия следующих блоков, можно скопировать последние блоки в более стабильное пространство memory, используя LZ4_saveDictHC().
  return value LZ4_saveDictHC() — это размер словаря, фактически сохраненного в 'safeBuffer' (<= 64 KB)

  . После завершения потокового сжатия можно запустить новый stream блоков, используя то же состояние LZ4_streamHC_t, просто сбросив его с помощью LZ4_resetStreamHC_fast().

  </details>

  **Реализация C:** [lz4hc.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1704)

  Источник: [lz4hc.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-115) · [Адаптер LMX: archive.lm2:2119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2119) · [lz4hc.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=ru#line-160) · [Адаптер LMX: archive.lm2:2119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2119)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_d6d68f9b9b0081ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L2890)

  v1.9.0+ Используйте это, чтобы подготовить LZ4_stream_t для новой цепочки зависимых блоков (например, LZ4_compress_fast_continue()).

  **Форма вызова [`LZ4_resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L2890):**

  ```lm2
  archive\lz4\resetStream_fast(input_streamPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LZ4_stream_t необходимо инициализировать один раз перед использованием.
  Это делается автоматически при создании LZ4_createStream().
  Однако, если LZ4_stream_t просто объявлен в stack (например), необходимо сначала его инициализировать, используя LZ4_initStream().

  После инициализации запустите любой новый stream с помощью LZ4_resetStream_fast().
  Один и тот же LZ4_stream_t можно повторно использовать несколько раз подряд и сжимать несколько stream при условии, что он запускает каждый новый stream с помощью LZ4_resetStream_fast().

  LZ4_resetStream_fast() , что намного быстрее, чем LZ4_initStream(), но несовместимо с областями memory, содержащими мусорные данные.

  Примечание. Вызов LZ4_resetStream_fast() полезен только в context потокового сжатия.
  function *extState* выполняют собственный сброс.
  Вызов LZ4_resetStream_fast() ранее является излишним и даже контрпродуктивным.

  </details>

  **Реализация C:** [lz4.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1700)

  Источник: [lz4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-345) · [Адаптер LMX: archive.lm2:2884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2884) · [lz4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-367) · [Адаптер LMX: archive.lm2:2884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2884)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_c044169c122a1ba6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Исходник C: lz4.h:367 (lz4: LZ4_resetStream_fast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=ru#line-367) · [Адаптер LMX: archive.lm2:2884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2884)

- [`archive\LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L6904)

  **Форма вызова [`LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L6904):**

  ```lm2
  archive\lzma_sdk\LoadSecurityDlls()
  ```

  Источник: [DllSecur.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDllSecur.h&lang=ru#line-14) · [Адаптер LMX: archive.lm2:6900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6900)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0c8db74485af222b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6909)

  **Форма вызова [`LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6909):**

  ```lm2
  archive\lzma_sdk\LzFindPrepare()
  ```

  Источник: [LzFind.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-156) · [Адаптер LMX: archive.lm2:6900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6900)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_83e70464d4cc3ad9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7287)

  только для части горы

  **Форма вызова [`MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7287):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Construct(input_p)
  ```

  Источник: [LzFindMt.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=ru#line-100) · [Адаптер LMX: archive.lm2:7282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7282) · [LzFindMt.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=ru#line-101) · [Адаптер LMX: archive.lm2:7282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7282)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2decd468b05e047f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5690)

  **Форма вызова [`MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5690):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Destruct(input_p input_alloc)
  ```

  Источник: [LzFindMt.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=ru#line-102) · [Адаптер LMX: archive.lm2:5684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5684)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f85d5c0243dc442b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L7278)

  вызовите MatchFinderMt_InitMt() перед IMatchFinder::Init()

  **Форма вызова [`MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L7278):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_InitMt(input_p)
  ```

  Источник: [LzFindMt.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=ru#line-108) · [Адаптер LMX: archive.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7272) · [LzFindMt.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=ru#line-109) · [Адаптер LMX: archive.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7272)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_653465804516f13d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L7292)

  **Форма вызова [`MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L7292):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_ReleaseStream(input_p)
  ```

  Источник: [LzFindMt.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFindMt.h&lang=ru#line-110) · [Адаптер LMX: archive.lm2:7282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7282)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3f477c10165e161d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7241)

  **Форма вызова [`MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7241):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Construct(input_p)
  ```

  Источник: [LzFind.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-72) · [Адаптер LMX: archive.lm2:7237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7237)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9386629ab08056eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L6958)

  void MatchFinder_Init(CMatchFinder *p);

  **Форма вызова [`MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L6958):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init(input_p)
  ```

  Источник: [LzFind.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-147) · [Адаптер LMX: archive.lm2:6953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6953) · [LzFind.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-148) · [Адаптер LMX: archive.lm2:6953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6953)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c4a4fe4a12ab3a91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L7246)

  **Форма вызова [`MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L7246):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_4(input_p)
  ```

  Источник: [LzFind.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-146) · [Адаптер LMX: archive.lm2:7237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7237)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7c5847136ffb4713).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L7233)

  #define Inline_MatchFinder_IsFinishedOK(p) \ ((p)->streamEndWasReached \ && (p)->streamPos == (p)->pos \ && (!(p)->directInput || (p)->directInputRem == 0))

  **Форма вызова [`MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L7233):**

  ```lm2
  archive\lzma_sdk\MatchFinder_NeedMove(input_p)
  ```

  Источник: [LzFind.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-60) · [Адаптер LMX: archive.lm2:7226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7226) · [LzFind.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-67) · [Адаптер LMX: archive.lm2:7226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7226)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5101770240f841b1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L5006)

  **Форма вызова [`MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L5006):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Normalize3(input_subValue input_items input_numItems)
  ```

  Источник: [LzFind.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-103) · [Адаптер LMX: archive.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4998)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_04364e121ba41e3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L7267)

  **Форма вызова [`MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L7267):**

  ```lm2
  archive\lzma_sdk\MatchFinder_ReadIfRequired(input_p)
  ```

  Источник: [LzFind.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-70) · [Адаптер LMX: archive.lm2:7237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7237)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_89f4e0a903af3406).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L6880)

  DllSecur.h -- DLL загрузка для безопасности 2023-03-03 : Игорь Павлов : Public Domain

  **Форма вызова [`My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L6880):**

  ```lm2
  archive\lzma_sdk\My_SetDefaultDllDirectories()
  ```

  Источник: [DllSecur.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDllSecur.h&lang=ru#line-1) · [Адаптер LMX: archive.lm2:6868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6868) · [DllSecur.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDllSecur.h&lang=ru#line-13) · [Адаптер LMX: archive.lm2:6868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6868)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e9065355e35f6e3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7419)

  **Форма вызова [`Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7419):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Construct(input_p)
  ```

  **Реализация C:** [Ppmd7.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-52)

  Источник: [Ppmd7.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-106) · [Адаптер LMX: archive.lm2:7415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7415)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4ad7b33260f1f11d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L5897)

  **Форма вызова [`Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L5897):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Init(input_p input_maxOrder)
  ```

  **Реализация C:** [Ppmd7.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-431)

  Источник: [Ppmd7.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-109) · [Адаптер LMX: archive.lm2:5891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5891)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_463e36d7276ad98c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L5912)

  **Форма вызова [`Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L5912):**

  ```lm2
  archive\lzma_sdk\Ppmd7_MakeEscFreq(input_p input_numMasked input_scale)
  ```

  **Реализация C:** [Ppmd7.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-930)

  Источник: [Ppmd7.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-135) · [Адаптер LMX: archive.lm2:5902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5902)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_268116de36e5df14).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L7424)

  **Форма вызова [`Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L7424):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update1(input_p)
  ```

  **Реализация C:** [Ppmd7.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-970)

  Источник: [Ppmd7.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-119) · [Адаптер LMX: archive.lm2:7415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7415)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9a420dc2b9529c3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L7429)

  **Форма вызова [`Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L7429):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update1_0(input_p)
  ```

  **Реализация C:** [Ppmd7.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-988)

  Источник: [Ppmd7.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-120) · [Адаптер LMX: archive.lm2:7415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7415)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_67008ba256df9164).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L7436)

  void Ppmd7_UpdateBin(CPpmd7 *p) { unsigned freq = p->FoundState->Freq; p->FoundState->Freq = (Byte)(freq + (freq < 128)); p->PrevSuccess = 1; p->RunLength++; Ppmd7_NextContext(p); }

  **Форма вызова [`Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L7436):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update2(input_p)
  ```

  **Реализация C:** [Ppmd7.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-1016)

  Источник: [Ppmd7.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-1005) · [Ppmd7.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.h&lang=ru#line-121) · [Адаптер LMX: archive.lm2:7415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7415)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f4cfc7d0816c0c7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L6248)

  **Форма вызова [`XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L6248):**

  ```lm2
  archive\lzma_sdk\XzCheck_Final(input_p input_digest)
  ```

  Источник: [Xz.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-97) · [Адаптер LMX: archive.lm2:6240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6240) · [Xz.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-93) · [Адаптер LMX: archive.lm2:6240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6240)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_87cb8e97d322f752).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L6260)

  **Форма вызова [`XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L6260):**

  ```lm2
  archive\lzma_sdk\XzCheck_Init(input_p input_mode)
  ```

  Источник: [Xz.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-95) · [Адаптер LMX: archive.lm2:6253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6253) · [Xz.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-93) · [Адаптер LMX: archive.lm2:6253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6253)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_722b45497f850207).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L6235)

  **Форма вызова [`XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L6235):**

  ```lm2
  archive\lzma_sdk\XzCheck_Update(input_p input_data input_size)
  ```

  Источник: [Xz.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-96) · [Адаптер LMX: archive.lm2:6226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6226) · [Xz.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-93) · [Адаптер LMX: archive.lm2:6226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6226)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_49f8f083c267fd22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L7613)

  **Форма вызова [`XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L7613):**

  ```lm2
  archive\lzma_sdk\XzStatInfo_Clear(input_p)
  ```

  Источник: [Xz.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-502) · [Адаптер LMX: archive.lm2:7608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7608) · [Xz.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-500) · [Адаптер LMX: archive.lm2:7608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7608)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_50f69c9e8bc1bf20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7622)

  **Форма вызова [`Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7622):**

  ```lm2
  archive\lzma_sdk\Xz_Construct(input_p)
  ```

  Источник: [Xz.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-125) · [Адаптер LMX: archive.lm2:7618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7618) · [Xz.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-122) · [Адаптер LMX: archive.lm2:7618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7618)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fcdd9923d1554325).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L6284)

  **Форма вызова [`Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L6284):**

  ```lm2
  archive\lzma_sdk\Xz_ParseHeader(input_p input_buf)
  ```

  Источник: [Xz.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-106) · [Адаптер LMX: archive.lm2:6277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6277)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_204286e8e6b2c457).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6272)

  **Форма вызова [`Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6272):**

  ```lm2
  archive\lzma_sdk\Xz_ReadHeader(input_p input_inStream)
  ```

  Источник: [Xz.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-107) · [Адаптер LMX: archive.lm2:6265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6265)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_208413b13a59d0cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L6619)

  Xz.h - Интерфейс Xz Игорь Павлов : Общественное достояние

  **Форма вызова [`Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L6619):**

  ```lm2
  archive\lzma_sdk\Xz_ReadVarInt(input_p input_maxSize input_value)
  ```

  Источник: [Xz.h:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-1) · [Адаптер LMX: archive.lm2:6609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6609) · [Xz.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-24) · [Адаптер LMX: archive.lm2:6609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6609)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ee478932fdf30738).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L6436)

  **Форма вызова [`Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L6436):**

  ```lm2
  archive\lzma_sdk\Xz_StateCoder_Bc_SetFromMethod_Func(input_p input_id input_func input_alloc)
  ```

  Источник: [Xz.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-198) · [Адаптер LMX: archive.lm2:6424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6424)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fc3533fc3bb7331a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L5230)

  **Форма вызова [`Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L5230):**

  ```lm2
  archive\lzma_sdk\Xz_WriteVarInt(input_buf input_v)
  ```

  Источник: [Xz.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-25) · [Адаптер LMX: archive.lm2:5223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5223)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e35c24a860241f74).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7653)

  **Форма вызова [`Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7653):**

  ```lm2
  archive\lzma_sdk\Xzs_Construct(input_p)
  ```

  Источник: [Xz.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-141) · [Адаптер LMX: archive.lm2:7648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7648) · [Xz.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-138) · [Адаптер LMX: archive.lm2:7648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7648)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5abc4ae0f7388288).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L6407)

  Xzs_ReadBackward() необходимо вызывать для пустого object CXzs. Xzs_ReadBackward() может возвращать непустой object с (p->num != 0) даже в случае ошибки.

  **Форма вызова [`Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L6407):**

  ```lm2
  archive\lzma_sdk\Xzs_ReadBackward(input_p input_inStream input_startOffset input_progress input_alloc)
  ```

  Источник: [Xz.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-143) · [Адаптер LMX: archive.lm2:6390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6390) · [Xz.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=ru#line-147) · [Адаптер LMX: archive.lm2:6390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6390)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3d5563a82d6a5a9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L14759)

  Существуют 2 различные вещи, которые можно сбросить независимо или совместно: - Сеанс: прекратит сжатие текущего frame и подготовит CCtx к запуску нового. Полезно после ошибки или для прерывания текущего сжатия. Любые внутренние данные, которые еще не очищены, удаляются.

  **Форма вызова [`ZSTD_CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L14759):**

  ```lm2
  archive\zstd\CCtx_reset(input_cctx input_reset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Существуют 2 различные вещи, которые можно сбросить независимо или совместно: - Сеанс: прекратит сжатие текущего frame и подготовит CCtx к запуску нового. Полезно после ошибки или для прерывания текущего сжатия. Любые внутренние данные, которые еще не очищены, удаляются.

  С nbWorkers >= 1, it ожидает завершения уже начатых заданий. parameter сжатия и словарь остаются неизменными. Они будут использоваться для сжатия следующего frame. Сброс сеанса никогда не дает сбоя. - parameter: изменяет все parameter обратно на "default".

  При этом также удаляются любые ссылки на любой словарь или внешний производитель последовательностей. parameter можно изменять только между сеансами 2 (т. е. в настоящее время сжатие не происходит), в противном случае сброс не удастся, и function вернет значение ошибки (которое можно проверить с помощью ZSTD_isError()) - Оба: аналогично сбросу сеанса с последующим сбросом parameter.

  </details>

  **Реализация C:** [zstd.c:24966](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24966)

  Источник: [zstd.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-620) · [Адаптер LMX: archive.lm2:14748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14748) · [zstd.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-635) · [Адаптер LMX: archive.lm2:14748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14748)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d7bc88eb5f8d7f87).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:635 (zstd: ZSTD_CCtx_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-635) · [Адаптер LMX: archive.lm2:14748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-14748)

- [`archive\DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L15342)

  Верните DCtx в чистое состояние. Сессия и parameter могут быть сброшены вместе или по отдельности. ZSTD_reset_parameters можно использовать только в том случае, если ни один frame не распаковывается; в противном случае возвращается ZSTD_error_stage_wrong без сброса parameter. ZSTD_reset_session_and_parameters также удаляет любой активный frame. Успешный сброс parameter отбрасывает любой ссылочный префикс или словарь. См. ZSTD_DCtx_refPrefix(), чтобы узнать о влиянии сброса только сеанса на префикс.

  **Результат:** : 0 или error code, который можно проверить с помощью ZSTD_isError().

  **Форма вызова [`ZSTD_DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L15342):**

  ```lm2
  archive\zstd\DCtx_reset(input_dctx input_reset)
  ```

  **Реализация C:** [zstd.c:45155](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45155)

  Источник: [zstd.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-714) · [Адаптер LMX: archive.lm2:15330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15330) · [zstd.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-724) · [Адаптер LMX: archive.lm2:15330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15330)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_49eb19328ba53014).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:724 (zstd: ZSTD_DCtx_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-724) · [Адаптер LMX: archive.lm2:15330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15330)

- [`archive\defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L16175)

  < уровень сжатия по умолчанию, указанный ZSTD_CLEVEL_DEFAULT, требует v1.5.0+

  **Форма вызова [`ZSTD_defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L16175):**

  ```lm2
  archive\zstd\defaultCLevel()
  ```

  **Реализация C:** [zstd.c:31933](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31933)

  Источник: [zstd.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-286) · [Адаптер LMX: archive.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_dfaf2482220625de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:286 (zstd: ZSTD_defaultCLevel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-286) · [Адаптер LMX: archive.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

- [`archive\endStream`](../../docs/core_catalog/bindings/archive.lm2#L15301)

  Эквивалент ZSTD_compressStream2(zcs, выход, &emptyInput, ZSTD_e_end).

  **Форма вызова [`ZSTD_endStream`](../../docs/core_catalog/bindings/archive.lm2#L15301):**

  ```lm2
  archive\zstd\endStream(input_zcs input_output)
  ```

  **Реализация C:** [zstd.c:31777](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31777)

  Источник: [zstd.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-902) · [Адаптер LMX: archive.lm2:15293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293) · [zstd.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-903) · [Адаптер LMX: archive.lm2:15293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fe1d50c3f54854fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:903 (zstd: ZSTD_endStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-903) · [Адаптер LMX: archive.lm2:15293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293)

- [`archive\flushStream`](../../docs/core_catalog/bindings/archive.lm2#L15308)

  Эквивалент ZSTD_compressStream2(zcs, выход, &emptyInput, ZSTD_e_flush).

  **Форма вызова [`ZSTD_flushStream`](../../docs/core_catalog/bindings/archive.lm2#L15308):**

  ```lm2
  archive\zstd\flushStream(input_zcs input_output)
  ```

  **Реализация C:** [zstd.c:31770](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31770)

  Источник: [zstd.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-900) · [Адаптер LMX: archive.lm2:15293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293) · [zstd.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-901) · [Адаптер LMX: archive.lm2:15293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0edae9e26573f9c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:901 (zstd: ZSTD_flushStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-901) · [Адаптер LMX: archive.lm2:15293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15293)

- [`archive\initCStream`](../../docs/core_catalog/bindings/archive.lm2#L15288)

  Эквивалентно:

  **Форма вызова [`ZSTD_initCStream`](../../docs/core_catalog/bindings/archive.lm2#L15288):**

  ```lm2
  archive\zstd\initCStream(input_zcs input_compressionLevel)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ZSTD_CCtx_reset(zcs, ZSTD_reset_session_only);
  ZSTD_CCtx_refCDict(zcs, NULL); // очищаем словарь (если есть) ZSTD_CCtx_setParameter(zcs, ZSTD_c_compressionLevel, compressionLevel);

  Обратите внимание, что ZSTD_initCStream() очищает любой ранее установленный словарь. Используйте новый API для сжатия со словарем.

  </details>

  **Реализация C:** [zstd.c:29669](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29669)

  Источник: [zstd.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-882) · [Адаптер LMX: archive.lm2:15280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15280) · [zstd.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-892) · [Адаптер LMX: archive.lm2:15280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15280)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fe3cad5a76fe302e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:892 (zstd: ZSTD_initCStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-892) · [Адаптер LMX: archive.lm2:15280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15280)

- [`archive\initCStream_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_36ff9e540b219002)

  **Форма вызова `ZSTD_initCStream_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29627](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29627)

  Источник: [zstd.h:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2750) · [Описание LMX: archives_zstd.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-213)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_36ff9e540b219002).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2750 (zstd: ZSTD_initCStream_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2750) · [Описание LMX: archives_zstd.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-213)

- [`archive\initDStream`](../../docs/core_catalog/bindings/archive.lm2#L16409)

  Инициализируйте/сбросьте состояние DStream для новой операции распаковки. Вызов перед новой операцией декомпрессии с использованием того же DStream.

  **Форма вызова [`ZSTD_initDStream`](../../docs/core_catalog/bindings/archive.lm2#L16409):**

  ```lm2
  archive\zstd\initDStream(input_zds)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Эта function является избыточной для расширенного API и эквивалентна:
  ZSTD_DCtx_reset(здс, ZSTD_reset_session_only);
  ZSTD_DCtx_refDDict(zds, NULL);

  </details>

  **Реализация C:** [zstd.c:44948](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44948)

  Источник: [zstd.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-946) · [Адаптер LMX: archive.lm2:16396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16396) · [zstd.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-954) · [Адаптер LMX: archive.lm2:16396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16396)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4b578587d85d89db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:954 (zstd: ZSTD_initDStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-954) · [Адаптер LMX: archive.lm2:16396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16396)

- [`archive\initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15730)

  ZSTD_initStatic*() : Инициализировать object, используя предварительно выделенный buffer фиксированного размера. Предоставленный pointer *должен быть выровнен по byte 8*. buffer должен пережить object. насколько большим должно быть рабочее пространство для поддержки целевого сценария.

  **Результат:** : pointer на object (тот же адрес, что и в рабочей области, но другой type) или NULL в случае ошибки (слишком маленький размер, неправильное alignment и т. д.).

  Примечание: zstd никогда не будет изменять размер или malloc() при использовании статического buffer. Если object требуется больше memory, чем доступно, zstd просто выдаст ошибку (обычно ZSTD_error_memory_allocation). Примечание 2: соответствующая function "free" отсутствует.

  Поскольку рабочее пространство выделяется извне, его также необходимо освободить извне. Примечание. 3 : cParams : . Используйте ZSTD_getCParams() для преобразования уровня сжатия в связанный с ним cParams.

  Ограничение 1: в настоящее время несовместимо с созданием внутреннего словаря, инициируемым ZSTD_CCtx_loadDictionary(), ZSTD_DCtx_loadDictionary(), ZSTD_DCtx_refPrefix(),
  ZSTD_initCStream_usingDict()  или ZSTD_initDStream_usingDict(). Для однократной декомпрессии ZSTD_decompress_usingDict() не требует выделения. В противном случае используйте ZSTD_initStaticDDict() + ZSTD_DCtx_refDDict().

  Ограничение 2: статический cctx в настоящее время несовместим с многопоточностью. Ограничение 3: статический dctx несовместим с устаревшей поддержкой.

  **Форма вызова [`ZSTD_initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15730):**

  ```lm2
  archive\zstd\initStaticCCtx(input_workspace input_workspaceSize)
  ```

  **Реализация C:** [zstd.c:23699](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23699)

  Источник: [zstd.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1895) · [Адаптер LMX: archive.lm2:15711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15711) · [zstd.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1919) · [Адаптер LMX: archive.lm2:15711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15711)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b674299c1eca324c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1919 (zstd: ZSTD_initStaticCCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1919) · [Адаптер LMX: archive.lm2:15711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15711)

- [`archive\initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L15742)

  < то же, что ZSTD_initStaticCCtx()

  **Форма вызова [`ZSTD_initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L15742):**

  ```lm2
  archive\zstd\initStaticCStream(input_workspace input_workspaceSize)
  ```

  **Реализация C:** [zstd.c:29525](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29525)

  Источник: [zstd.h:1920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1920) · [Адаптер LMX: archive.lm2:15734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15734) · [zstd.c:29525](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29525)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_bcd3b262c5c0ff73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1920 (zstd: ZSTD_initStaticCStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1920) · [Адаптер LMX: archive.lm2:15734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15734)

- [`archive\initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15753)

  **Форма вызова [`ZSTD_initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15753):**

  ```lm2
  archive\zstd\initStaticDCtx(input_workspace input_workspaceSize)
  ```

  **Реализация C:** [zstd.c:43408](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43408)

  Источник: [zstd.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1922) · [Адаптер LMX: archive.lm2:15746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15746)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_eb12b2fe87c7e12e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1922 (zstd: ZSTD_initStaticDCtx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1922) · [Адаптер LMX: archive.lm2:15746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15746)

- [`archive\initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L15765)

  < то же, что ZSTD_initStaticDCtx()

  **Форма вызова [`ZSTD_initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L15765):**

  ```lm2
  archive\zstd\initStaticDStream(input_workspace input_workspaceSize)
  ```

  **Реализация C:** [zstd.c:44873](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44873)

  Источник: [zstd.h:1923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1923) · [Адаптер LMX: archive.lm2:15757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15757)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_956e2742c7fd5dd6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:1923 (zstd: ZSTD_initStaticDStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-1923) · [Адаптер LMX: archive.lm2:15757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-15757)

- [`archive\isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L16184)

  Возвращает 1, если библиотека собрана с использованием стандартных flag компиляции и участвует в гарантиях детерминизма с другими сборками той же версии. Если эта function возвращает 0, это означает, что библиотека была скомпилирована с нестандартными flag компиляции, которые изменяют выходные данные компрессора. В основном это используется для набора тестов детерминизма Zstd, который запускается только тогда, когда эта function возвращает 1.

  **Форма вызова [`ZSTD_isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L16184):**

  ```lm2
  archive\zstd\isDeterministicBuild()
  ```

  **Реализация C:** [zstd.c:16067](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16067)

  Источник: [zstd.h:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3226) · [Адаптер LMX: archive.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169) · [zstd.h:3236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3236) · [Адаптер LMX: archive.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b631dccf97cf6f6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3236 (zstd: ZSTD_isDeterministicBuild)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3236) · [Адаптер LMX: archive.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

- [`archive\maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L16190)

  < максимально доступный уровень сжатия

  **Форма вызова [`ZSTD_maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L16190):**

  ```lm2
  archive\zstd\maxCLevel()
  ```

  **Реализация C:** [zstd.c:31931](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31931)

  Источник: [zstd.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-285) · [Адаптер LMX: archive.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4e215c2c331de2c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:285 (zstd: ZSTD_maxCLevel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-285) · [Адаптер LMX: archive.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

- [`archive\minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L16196)

  < минимально допустимый уровень отрицательного сжатия, требуется v1.4.0+

  **Форма вызова [`ZSTD_minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L16196):**

  ```lm2
  archive\zstd\minCLevel()
  ```

  **Реализация C:** [zstd.c:31932](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31932)

  Источник: [zstd.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-284) · [Адаптер LMX: archive.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_97ca6b7d954da259).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:284 (zstd: ZSTD_minCLevel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-284) · [Адаптер LMX: archive.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16169)

- [`archive\nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L16356)

  **Форма вызова [`ZSTD_nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L16356):**

  ```lm2
  archive\zstd\nextInputType(input_dctx)
  ```

  **Реализация C:** [zstd.c:44414](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44414)

  Источник: [zstd.h:3222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3222) · [Адаптер LMX: archive.lm2:16351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16351)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_43befd72b02b80f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:3222 (zstd: ZSTD_nextInputType)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-3222) · [Адаптер LMX: archive.lm2:16351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16351)

- [`archive\resetCStream`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_29cc3122c194a213)

  **Форма вызова `ZSTD_resetCStream`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29561](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29561)

  Источник: [zstd.h:2806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2806) · [Описание LMX: archives_zstd.lmx:239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-239)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_29cc3122c194a213).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2806 (zstd: ZSTD_resetCStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2806) · [Описание LMX: archives_zstd.lmx:239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-239)

- [`archive\resetDStream`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8a854b1a8d75c682)

  **Форма вызова `ZSTD_resetDStream`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:44970](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44970)

  Источник: [zstd.h:2874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2874) · [Описание LMX: archives_zstd.lmx:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-240)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8a854b1a8d75c682).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2874 (zstd: ZSTD_resetDStream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2874) · [Описание LMX: archives_zstd.lmx:240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=ru#line-240)

- [`archive\toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L16307)

  Сообщите, сколько byte готовы к немедленному сбросу. Полезно для многопоточных сценариев (nbWorkers >= 1). Проверьте самое старое активное задание, определенное как самое старое задание, еще не полностью очищенное, и проверьте его output buffer.

  **Результат:** : объем данных, хранящихся в самом старом задании и готовых к немедленной очистке.
  если @return == 0, это означает либо:
  + нет активного задания (можно проверить с помощью ZSTD_frameProgression()), или + самое старое задание все еще активно сжимает данные, но все, что оно создало, также было сброшено, поэтому скорость очистки ограничена скоростью производства самого старого задания, независимо от скорости параллельных (и более новых) заданий.

  **Форма вызова [`ZSTD_toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L16307):**

  ```lm2
  archive\zstd\toFlushNow(input_cctx)
  ```

  **Реализация C:** [zstd.c:25505](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25505)

  Источник: [zstd.h:2826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2826) · [Адаптер LMX: archive.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16290) · [zstd.h:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2839) · [Адаптер LMX: archive.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16290)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4838977939ca9de9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Исходник C: zstd.h:2839 (zstd: ZSTD_toFlushNow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=ru#line-2839) · [Адаптер LMX: archive.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-16290)

- [`archive\call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L11189)

  #define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

  **Форма вызова [`call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L11189):**

  ```lm2
  archive\minizip\call_zopen64(input_pfilefunc input_filename input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В Дарвине и, возможно, в других вариантах BSD off_t представляет собой битовое значение 64, поэтому нет необходимости в специальных битовых function 64.

  </details>

  **Реализация C:** [ioapi.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-31)

  Источник: [ioapi.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-18) · [ioapi.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-165) · [Адаптер LMX: archive.lm2:11176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11176)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_543c76eec78cad8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L11219)

  **Форма вызова [`call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L11219):**

  ```lm2
  archive\minizip\call_zseek64(input_pfilefunc input_filestream input_offset input_origin)
  ```

  **Реализация C:** [ioapi.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-40)

  Источник: [ioapi.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-170) · [Адаптер LMX: archive.lm2:11207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11207)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_ec8ac7575e83e714).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L11202)

  **Форма вызова [`call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L11202):**

  ```lm2
  archive\minizip\call_ztell64(input_pfilefunc input_filestream)
  ```

  **Реализация C:** [ioapi.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-53)

  Источник: [ioapi.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.h&lang=ru#line-171) · [Адаптер LMX: archive.lm2:11194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-11194)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1b1f2f90001348d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L12626)

  Свяжите gzFile с file descriptor fd. file descriptor получаются из таких вызовов, как open, dup, creat, pipe или fileno (если файл ранее был открыт с помощью fopen). parameter режима такой же, как в gzopen. 'e' в режиме установит flag fd для закрытия файла при вызове execve(). 'N' в режиме установит flag неблокировки fd.

  **Форма вызова [`gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L12626):**

  ```lm2
  archive\zlib\gzbuffer(input_file input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующий вызов gzclose для возвращенного gzFile также закроет file descriptor fd, точно так же, как fclose(fdopen(fd, mode)) закрывает file descriptor fd.  Если вы хотите оставить fd открытым, используйте fd = dup(fd_keep); gz = gzdopen(fd, mode);.  Дублированный descriptor следует сохранить во избежание утечки, поскольку gzdopen не закрывает fd в случае сбоя.  Если вы используете fileno() для получения file descriptor из FILE *, вам придется использовать dup(), чтобы избежать double-close() file descriptor.  И gzclose(), и fclose() закроют связанный file descriptor, поэтому у них должны быть разные file descriptor.

  gzdopen возвращает NULL, если для выделения состояния gzFile недостаточно memory, если указан недопустимый режим (не указан 'r', 'w',  или 'a' или указан '+') или если fd равен -1.  file descriptor не используется до следующей операции чтения, записи, поиска или закрытия gz*, поэтому gzdopen не обнаружит, что fd недействителен (если только fd не равен -1).

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-327)

  Источник: [gzlib.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-326) · [zlib.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1409) · [Адаптер LMX: archive.lm2:12615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a1e00c410ab43255).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L12413)

  Возвращайте true (1), если индикатор конца файла был установлен во время чтения, и false (0) в противном случае. Обратите внимание, что индикатор конца файла устанавливается только в том случае, если чтение пыталось пройти за конец ввода, но не удалось. Следовательно, как и feof(), gzeof() может возвращать false, даже если больше нет данных для чтения, в случае, если последний запрос на чтение был для точного количества byte, оставшихся во входном файле. Это произойдет, если размер входного файла точно кратен размеру buffer.

  **Форма вызова [`gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L12413):**

  ```lm2
  archive\zlib\gzdirect(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если gzeof() возвращает true, то function чтения больше не будут возвращать данные, если только индикатор конца файла не будет сброшен function gzclearerr() и входной файл не увеличился с момента обнаружения предыдущего конца файла.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzread.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-684)

  Источник: [gzread.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-683) · [zlib.h:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1721) · [Адаптер LMX: archive.lm2:12383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_0a6af755a632c4c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L12703)

  ZEXTERN gzFile ZEXPORT gzopen(const char *path, const char *mode);

  **Форма вызова [`gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L12703):**

  ```lm2
  archive\zlib\gzdopen(input_fd input_mode)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте файл gzip (.gz) по указанному пути для чтения и распаковки или сжатия и записи.  parameter режима такой же, как в fopen ("rb" или "wb"), но также может включать уровень сжатия ("wb9") или стратегию: 'f' для отфильтрованных данных, как в "wb6f", 'h' , для сжатия только по методу Хаффмана, как в "wb1h",
  'R' , для кодирования длин серий, как в "wb1R" или 'F' для фиксированного сжатия кода, как в "wb9F".  (Дополнительную информацию о parameter стратегии см. в описании deflateInit2.) 'T' запросит прозрачную запись или добавление без сжатия и без использования format gzip. 'T' нельзя использовать для принудительного прозрачного чтения.

  Прозрачное чтение выполняется автоматически, если в начале нет заголовка gzip. Прозрачное чтение можно отключить с помощью опции 'G', которая вместо этого вернет ошибку, если заголовок gzip отсутствует. 'N' откроет файл в неблокирующем режиме.

  'a' можно использовать вместо 'w', чтобы запросить добавление записываемого stream gzip к файлу.  '+' приведет к ошибке, поскольку чтение и запись в один и тот же файл gzip не поддерживаются.  Добавление 'x' при записи создаст исключительно файл, что не удастся, если файл уже существует.  В системах, которые его поддерживают, добавление 'e' при чтении или записи установит flag закрытия файла при вызове execve().

  Эти function, как и gzip, будут читать и декодировать последовательность stream gzip в файле.  Для создания такого файла можно использовать function добавления gzopen().  (Также см. gzflush() для другого способа сделать это.) При добавлении gzopen не проверяет, начинается ли файл с stream gzip, а также не ищет конец stream gzip, чтобы начать добавление.  gzopen просто добавит stream gzip к существующему файлу.

  gzopen можно использовать для чтения файла, который не имеет format gzip; в этом случае gzread будет напрямую читать файл без распаковки.  При чтении это будет обнаружено автоматически путем поиска магического двухбайтового заголовка gzip.

  gzopen возвращает NULL, если файл не удалось открыть, если было недостаточно memory для выделения состояния gzFile или если был указан недопустимый режим (не был указан 'r', 'w',  или 'a' или был предоставлен '+').
  errno можно проверить, чтобы определить, была ли причина сбоя gzopen в том, что файл не удалось открыть. Обратите внимание: если 'N' находится в режиме неблокировки, сам open() может завершиться неудачей, чтобы не блокироваться. В этом случае gzopen() вернет NULL, а ошибка будет EAGAIN или EWOULDBLOCK.

  Затем можно повторить вызов gzopen(). Если приложению необходимо заблокировать открытие файла, оно может использовать open() без O_NONBLOCK, а затем gzdopen() с результирующим file descriptor и 'N' в режиме, который установит его в неблокирующий режим.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-303)

  Источник: [gzlib.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-302) · [zlib.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1360) · [Адаптер LMX: archive.lm2:12695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12695)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_9a76d5faa4712f98).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzfread`](../../docs/core_catalog/bindings/archive.lm2#L12981)

  Чтение и распаковка до len несжатых byte из файла в buf. Если входной файл не в format gzip, gzread копирует заданное количество byte в buffer непосредственно из файла.

  **Форма вызова [`gzfread`](../../docs/core_catalog/bindings/archive.lm2#L12981):**

  ```lm2
  archive\zlib\gzfread(input_buf input_size input_nitems input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Достигнув конца stream gzip во входных данных, gzread продолжит чтение в поисках другого stream gzip.  Во входной файл можно объединить любое количество stream gzip, и все они будут распакованы с помощью gzread().
  Если после stream gzip встречается что-то иное, чем stream gzip, оставшийся мусор игнорируется (и ошибка не возвращается).

  gzread можно использовать для чтения файла gzip, который записывается одновременно. Достигнув конца ввода, gzread вернется с доступными данными. Если error code, возвращаемый gzerror, — Z_OK или Z_BUF_ERROR, то gzclearerr можно использовать для очистки индикатора конца файла, чтобы разрешить повторную попытку gzread.

  Z_OK указывает, что stream gzip был завершен при последнем gzread. Z_BUF_ERROR указывает, что входной файл закончился в середине stream gzip. Обратите внимание, что gzread не возвращает -1 в случае неполного stream gzip.

  Эта ошибка откладывается до вызова gzclose(), который вернет Z_BUF_ERROR, если последнее чтение gzread завершилось в середине stream gzip. Альтернативно, gzerror можно использовать перед gzclose, чтобы обнаружить этот случай.

  gzread можно использовать для чтения файла gzip на неблокирующем устройстве. Если ввод зависает и нет несжатых данных для возврата, то gzread() вернет -1, а errno будет EAGAIN или EWOULDBLOCK. Затем gzread() можно вызвать снова.

  gzread возвращает количество фактически прочитанных несжатых byte, меньшее, чем len для конца файла или -1 в случае ошибки.  Если len слишком велик, чтобы поместиться в int, ничего не читается, возвращается -1, и состояние ошибки устанавливается на Z_STREAM_ERROR. Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов будет сигнализировать об ошибке.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzread.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-474)

  Источник: [gzread.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-473) · [zlib.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1461) · [Адаптер LMX: archive.lm2:12969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_9098d5c5caac5b42).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L12999)

  Сжать и записать несжатые byte len в buf в файл. gzwrite возвращает количество записанных несжатых byte или 0 в случае ошибки или если len равен 0. Если место назначения записи неблокирующее, то gzwrite() может вернуть количество записанных byte, отличное от 0 и меньшее len.

  **Форма вызова [`gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L12999):**

  ```lm2
  archive\zlib\gzfwrite(input_buf input_size input_nitems input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если len не помещается в int, то возвращается 0 и ничего не записывается.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzwrite.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-295)

  Источник: [gzwrite.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-294) · [zlib.h:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1527) · [Адаптер LMX: archive.lm2:12986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a868d4771011d947).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzgets`](../../docs/core_catalog/bindings/archive.lm2#L12594)

  Сжать и записать в файл заданную string s с null terminator, исключая null terminator.

  **Форма вызова [`gzgets`](../../docs/core_catalog/bindings/archive.lm2#L12594):**

  ```lm2
  archive\zlib\gzgets(input_file input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  gzputs возвращает количество записанных символов или -1 в случае ошибки.
  Количество записанных символов может быть меньше длины string, если место назначения записи неблокируется.

  Если длина string не умещается в int, то возвращается -1 и ничего не записывается.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzread.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-618)

  Источник: [gzread.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-617) · [zlib.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1583) · [Адаптер LMX: archive.lm2:12584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12584)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_286f3946baacb07a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L12373)

  -- см. zlib.h --

  **Форма вызова [`gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L12373):**

  ```lm2
  archive\zlib\gzoffset(input_arg1)
  ```

  <a id="worked-capi_823ffe2616e2fc21"></a>
  **Пример на LMX · `gzoffset`**

  Соберём входные данные для `gzoffset` в одном описании метода.

  ```lm2
  ReadGzoffset:
      archive\zlib\gzFile: inputGzFile1
      return: archive\zlib\z_off_t
      run:
          return: archive\zlib\gzoffset(inputGzFile1)
  ```

  При вызове `run` получим значение типа `z_off_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [gzlib.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-494)

  Источник: [gzlib.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-493) · [zlib.h:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2029) · [Адаптер LMX: archive.lm2:12367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_823ffe2616e2fc21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L12357)

  -- см. zlib.h --

  **Форма вызова [`gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L12357):**

  ```lm2
  archive\zlib\gzoffset64(input_arg1)
  ```

  **Реализация C:** [gzlib.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-473)

  Источник: [gzlib.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-472) · [zlib.h:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1992) · [Адаптер LMX: archive.lm2:12351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12351)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_18ac386cd974b6da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L12438)

  ZEXTERN z_off_t ZEXPORT gzseek (файл gzFile, offset z_off_t, откуда int);

  **Форма вызова [`gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L12438):**

  ```lm2
  archive\zlib\gzrewind(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите начальную позицию для offset относительно того, откуда для следующего gzread или gzwrite в файле.  offset представляет собой количество byte в stream несжатых данных.  parameter откуда определяется как в lseek(2); значение SEEK_END не поддерживается.

  Если файл открыт для чтения, эта function эмулируется, но может работать очень медленно.  Если файл открыт для записи, поддерживается только прямой поиск; Затем gzseek сжимает последовательность нулей до новой начальной позиции. При чтении или записи любой фактический поиск откладывается до следующей операции чтения или записи или операции закрытия при записи.

  gzseek возвращает результирующее местоположение offset, измеренное в byte от начала несжатого stream, или -1 в случае ошибки, в частности, если файл открыт для записи и новая начальная позиция будет предшествовать текущей позиции, или если результирующая позиция не может быть представлена ​​в type offset. Если gzseek возвращает -1, позиция stream не изменится.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzlib.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-351)

  Источник: [gzlib.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-350) · [zlib.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1669) · [Адаптер LMX: archive.lm2:12383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_39d5fe2fcc1c1a22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L12718)

  Прочитайте и распакуйте один byte из файла. gzgetc возвращает этот byte или -1 в случае конца файла или ошибки. Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов вернет -1, чтобы сигнализировать об ошибке.

  **Форма вызова [`gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L12718):**

  ```lm2
  archive\zlib\gzungetc(input_c input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это реализовано как макрос для скорости. Таким образом, он не выполняет всю проверку, которую выполняют другие function. Т.е. он не проверяет, является ли файл NULL, а также не проверяется, был ли затерт файл structure, на который указывает, или нет.

  gzgetc можно использовать для чтения файла gzip на неблокирующем устройстве. Если ввод зависает и нет несжатых данных для возврата, то gzgetc() вернет -1, а errno будет EAGAIN или EWOULDBLOCK. Затем gzread() можно вызвать снова.

  -- см. zlib.h --

  </details>

  **Реализация C:** [gzread.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-551)

  Источник: [gzread.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-550) · [zlib.h:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1621) · [Адаптер LMX: archive.lm2:12708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_4ae43767855c2781).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L12529)

  -- см. zlib.h --

  **Форма вызова [`gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L12529):**

  ```lm2
  archive\zlib\gzvprintf(input_file input_format input_va)
  ```

  **Реализация C:** [gzwrite.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-420)

  Источник: [gzwrite.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-419) · [zlib.h:2058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2058) · [Адаптер LMX: archive.lm2:12519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12519)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a065b82e35cc92ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L13414)

  Вся memory, выделенная inflateBackInit(), освобождается.

  **Форма вызова [`zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L13414):**

  ```lm2
  archive\zlib\zlibCompileFlags()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  inflateBackEnd() возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние stream было противоречивым.

  </details>

  **Реализация C:** [zutil.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=ru#line-31)

  Источник: [zlib.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1213) · [Адаптер LMX: archive.lm2:13408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13408) · [zlib.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1220) · [Адаптер LMX: archive.lm2:13408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13408)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_348355c35ddef6e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L7251)

  **Форма вызова [`MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L7251):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_HighHash(input_p)
  ```

  Источник: [LzFind.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-145) · [Адаптер LMX: archive.lm2:7237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7237)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a85fa87d89593bbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L7256)

  **Форма вызова [`MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L7256):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_LowHash(input_p)
  ```

  Источник: [LzFind.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=ru#line-144) · [Адаптер LMX: archive.lm2:7237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7237)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c4d3981d8c654952).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
