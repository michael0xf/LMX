# Буферы и служебные операции

Буферы и служебные операции — библиотеки LZ4, LZMA SDK, miniz, MiniZip, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3208) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L13589) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12007) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L958) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L8372) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |
| MiniZip | [Справка](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L10699) | Чтение и запись ZIP-архивов и поиск записей по имени. |

<a id="purpose-support"></a>
## Буферы и служебные операции

Контексты кодеков, буферы, таблицы поиска и средства параллельной обработки обслуживают основной цикл сжатия. Создание и освобождение должны относиться к одному семейству; сведения о версии и возможностях читаются отдельно.

### Выделение памяти и контексты

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `cctx`, `dctx`, `zcs`, `zds`, `pool`, `streamPtr`, `streamHCPtr` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `size`, `alloc`, `address`, `customMem` | Память, её ёмкость и выбранный аллокатор. Workspace предоставляют на всё время использования размещённого в нём состояния. |
| `func`, `param`, `opaque`, `signaled`, `initCount`, `maxCount`, `numThreads`, `affinity` | Функция потока с пользовательским параметром, начальное состояние события/семафора и параметры размещения потоков. |

- [`archive\AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6853)

  **Форма вызова [`AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L6853):**

  ```lm2
  archive\lzma_sdk\AlignOffsetAlloc_CreateVTable(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L71) · [Alloc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a840e354f802908e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5290)

  **Форма вызова [`AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5290):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_Create(input_p input_signaled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_90914f9d3a13ff56).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L6863)

  **Форма вызова [`AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L6863):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_CreateNotSignaled(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_45ec1972e46fec82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6868)

  **Форма вызова [`AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6868):**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_OptCreate_And_Reset(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_28d847c3263ec752).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7603)

  **Форма вызова [`BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7603):**

  ```lm2
  archive\lzma_sdk\BigAlloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_eae20e335b424a73).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\BigFree`](../../docs/core_catalog/bindings/archive.lm2#L6809)

  **Форма вызова [`BigFree`](../../docs/core_catalog/bindings/archive.lm2#L6809):**

  ```lm2
  archive\lzma_sdk\BigFree(input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_81c2d4af3b85613f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\createStream`](../../docs/core_catalog/bindings/archive.lm2#L2750)

  -****************************** function потоковой передачи ******************************

  **Форма вызова [`LZ4_createStream`](../../docs/core_catalog/bindings/archive.lm2#L2750):**

  ```lm2
  archive\lz4\createStream()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [lz4.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1661)

  Источник: [lz4.c:1656](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1656) · [lz4.h:340](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_3ba7b90f4e0e1228).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_createStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L340)

- [`archive\createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2741)

  Эти function создают и освобождают memory для состояния потоковой передачи LZ4 HC . Вновь созданные состояния автоматически инициализируются. Одно и то же состояние можно использовать несколько раз подряд, начиная с LZ4_resetStreamHC_fast() для запуска нового stream блоков.

  **Форма вызова [`LZ4_createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2741):**

  ```lm2
  archive\lz4\createStreamHC()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [lz4hc.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1655)

  Источник: [lz4hc.c:1653](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1653) · [lz4hc.h:106](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_67b9f928e1b7b43e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\freeStream`](../../docs/core_catalog/bindings/archive.lm2#L2872)

  **Форма вызова [`LZ4_freeStream`](../../docs/core_catalog/bindings/archive.lm2#L2872):**

  ```lm2
  archive\lz4\freeStream(input_streamPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4.c:1705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1705)

  Источник: [lz4.h:341](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_44ea28d740122cb9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_freeStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L341)

- [`archive\freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2862)

  **Форма вызова [`LZ4_freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2862):**

  ```lm2
  archive\lz4\freeStreamHC(input_streamHCPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4hc.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1665)

  Источник: [lz4hc.h:113](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f4a4e9f9feb23246).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5564)

  **Форма вызова [`ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L5564):**

  ```lm2
  archive\lzma_sdk\ManualResetEvent_Create(input_p input_signaled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fc64aeac41e0f916).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L7077)

  **Форма вызова [`ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L7077):**

  ```lm2
  archive\lzma_sdk\ManualResetEvent_CreateNotSignaled(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4d3679c85b996b1f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L5595)

  **Форма вызова [`MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L5595):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_15551a859b7b8309).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5606)

  **Форма вызова [`MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5606):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_CreateVTable(input_p input_vTable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_02ae59eb95277dff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L5654)

  **Форма вызова [`MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L5654):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Create(input_p input_historySize input_keepAddBufferBefore input_matchMaxLen input_keepAddBufferAfter input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ec1d568e1489a8eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5665)

  **Форма вызова [`MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5665):**

  ```lm2
  archive\lzma_sdk\MatchFinder_CreateVTable(input_p input_vTable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9aee373ca7867b61).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L5617)

  **Форма вызова [`MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L5617):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Free(input_p input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c2cdd034a93dcdfa).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7608)

  **Форма вызова [`MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7608):**

  ```lm2
  archive\lzma_sdk\MidAlloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_35ec9d373ef14646).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MidFree`](../../docs/core_catalog/bindings/archive.lm2#L6814)

  **Форма вызова [`MidFree`](../../docs/core_catalog/bindings/archive.lm2#L6814):**

  ```lm2
  archive\lzma_sdk\MidFree(input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6dca5f3800472f9b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7247)

  **Форма вызова [`MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L7247):**

  ```lm2
  archive\lzma_sdk\MtProgressThunk_CreateVTable(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtCoder.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L38) · [MtCoder.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9f871b498a7b2046).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7626)

  разрешено, так как free(NULL) MyAlloc(0) : возвращает NULL : но malloc(0) разрешено возвращать NULL или non_NULL MyRealloc(NULL, 0) : returns NULL : но realloc(NULL, 0) может возвращать NULL или non_NULL. MyRealloc() аналогичен realloc() в следующих случаях: MyRealloc(non_NULL, 0) :  возвращает NULL и всегда вызывает MyFree(ptr) MyRealloc(NULL, non_ZERO) :  возвращает NULL, если выделение не удалось. MyRealloc(non_NULL, non_ZERO) :  возвращает NULL, если не удалось перераспределение.

  **Форма вызова [`MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7626):**

  ```lm2
  archive\lzma_sdk\MyAlloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L11) · [Alloc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fdaaec6546c064eb).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyFree`](../../docs/core_catalog/bindings/archive.lm2#L6819)

  **Форма вызова [`MyFree`](../../docs/core_catalog/bindings/archive.lm2#L6819):**

  ```lm2
  archive\lzma_sdk\MyFree(input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_50edf92c04c9fa3d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L6454)

  **Форма вызова [`MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L6454):**

  ```lm2
  archive\lzma_sdk\MyRealloc(input_address input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_995b18af81b1d421).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L5756)

  **Форма вызова [`Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L5756):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Alloc(input_p input_size input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Ppmd7.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-92)

  Источник: [Ppmd7.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a4393a2a7c06427f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L5742)

  **Форма вызова [`Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L5742):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Free(input_p input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Ppmd7.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-84)

  Источник: [Ppmd7.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_66ee8b34b2b5e9a7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L5821)

  **Форма вызова [`Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L5821):**

  ```lm2
  archive\lzma_sdk\Semaphore_Create(input_p input_initCount input_maxCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_50f6fe8945c11884).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L5828)

  **Форма вызова [`Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L5828):**

  ```lm2
  archive\lzma_sdk\Semaphore_OptCreateInit(input_p input_initCount input_maxCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_643fd9fea1b0664d).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L6027)

  **Форма вызова [`Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L6027):**

  ```lm2
  archive\lzma_sdk\Thread_Create(input_p input_func input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_001f7fa8d8478dc0).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L6043)

  **Форма вызова [`Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L6043):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_Affinity(input_p input_func input_param input_affinity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d2724a75ee394086).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L6059)

  **Форма вызова [`Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L6059):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_CpuSet(input_p input_func input_param input_cpuSet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5f33c35acd21637f).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L6077)

  **Форма вызова [`Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L6077):**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_Group(input_p input_func input_param input_group input_affinityMask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b9ee5d4d4e242871).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L6176)

  **Форма вызова [`Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L6176):**

  ```lm2
  archive\lzma_sdk\Xz_Free(input_p input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L126) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_63e63a3775cbcf5b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L6294)

  **Форма вызова [`Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L6294):**

  ```lm2
  archive\lzma_sdk\Xzs_Free(input_p input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L142) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1f42c4c91a787cc2).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15894)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15894):**

  ```lm2
  archive\zstd\createCCtx()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:23668](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23668)

  Источник: [zstd.h:303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L303) · [dictionary_compression.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_48a996bd5f8619db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createCCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L303)

- [`archive\createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13858)

  **Форма вызова [`ZSTD_createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13858):**

  ```lm2
  archive\zstd\createCCtx_advanced(input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:23687](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23687)

  Источник: [zstd.h:1960](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1960)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_2ef482ee099ffa8e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createCCtx_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1960)

- [`archive\createCStream`](../../docs/core_catalog/bindings/archive.lm2#L15914)

  **Форма вызова [`ZSTD_createCStream`](../../docs/core_catalog/bindings/archive.lm2#L15914):**

  ```lm2
  archive\zstd\createCStream()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:29519](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29519)

  Источник: [zstd.h:809](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L809)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_de49286640ae8dd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L809)

- [`archive\createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13867)

  **Форма вызова [`ZSTD_createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13867):**

  ```lm2
  archive\zstd\createCStream_advanced(input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29530](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29530)

  Источник: [zstd.h:1961](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0c816f0d0bef0ce0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createCStream_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1961)

- [`archive\createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15922)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15922):**

  ```lm2
  archive\zstd\createDCtx()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:43436](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43436)

  Источник: [zstd.h:326](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L326) · [dictionary_decompression.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9717a8c1ea09e8b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L326)

- [`archive\createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13876)

  **Форма вызова [`ZSTD_createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13876):**

  ```lm2
  archive\zstd\createDCtx_advanced(input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43431](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43431)

  Источник: [zstd.h:1962](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1962)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b0b8b0ddbe49a107).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createDCtx_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1962)

- [`archive\createDStream`](../../docs/core_catalog/bindings/archive.lm2#L15930)

  **Форма вызова [`ZSTD_createDStream`](../../docs/core_catalog/bindings/archive.lm2#L15930):**

  ```lm2
  archive\zstd\createDStream()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:44867](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44867)

  Источник: [zstd.h:941](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L941)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_27799ab343d77f2b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L941)

- [`archive\createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13885)

  **Форма вызова [`ZSTD_createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13885):**

  ```lm2
  archive\zstd\createDStream_advanced(input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44878](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44878)

  Источник: [zstd.h:1963](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1963)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_23d5343fcde9726c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createDStream_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1963)

- [`archive\createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16269)

  **Форма вызова [`ZSTD_createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16269):**

  ```lm2
  archive\zstd\createThreadPool(input_numThreads)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:7925](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-7925)

  Источник: [zstd.h:1983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1983)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_90a57ad6d60eae0c).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_createThreadPool](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1983)

- [`archive\freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15986)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15986):**

  ```lm2
  archive\zstd\freeCCtx(input_cctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:23756](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23756)

  Источник: [zstd.h:304](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304) · [dictionary_compression.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e3f5c3c6e141fcc6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_freeCCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304)

- [`archive\freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L16036)

  принять pointer NULL

  **Форма вызова [`ZSTD_freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L16036):**

  ```lm2
  archive\zstd\freeCStream(input_zcs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29535](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29535)

  Источник: [zstd.h:810](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e48f3c63ea7fe5c7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_freeCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810)

- [`archive\freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L16065)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L16065):**

  ```lm2
  archive\zstd\freeDCtx(input_dctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43476](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43476)

  Источник: [zstd.h:327](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327) · [dictionary_decompression.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9519bc16376e96aa).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_freeDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327)

- [`archive\freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L16092)

  принять pointer NULL

  **Форма вызова [`ZSTD_freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L16092):**

  ```lm2
  archive\zstd\freeDStream(input_zds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44883](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44883)

  Источник: [zstd.h:942](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_529d7b119ee8f933).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_freeDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942)

- [`archive\freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16109)

  принять pointer NULL

  **Форма вызова [`ZSTD_freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L16109):**

  ```lm2
  archive\zstd\freeThreadPool(input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:8018](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-8018)

  Источник: [zstd.h:1984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b625862812a3c2ab).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_freeThreadPool](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984)

- [`archive\miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8921)

  **Форма вызова [`miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8921):**

  ```lm2
  archive\miniz\miniz_def_alloc_func(input_opaque input_items input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [miniz.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-166)

  Источник: [miniz_common.h:80](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L80) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_7687a9cdfa1ee41d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L10210)

  **Форма вызова [`miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L10210):**

  ```lm2
  archive\miniz\miniz_def_free_func(input_opaque input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [miniz.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-171)

  Источник: [miniz_common.h:81](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L81) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_58f211be646b16de).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8878)

  **Форма вызова [`miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8878):**

  ```lm2
  archive\miniz\miniz_def_realloc_func(input_opaque input_address input_items input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [miniz.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-176)

  Источник: [miniz_common.h:82](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L82) · [miniz.c:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.c#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0ffb49fc8737b301).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\mz_free`](../../docs/core_catalog/bindings/archive.lm2#L10220)

  mz_free() внутренне использует макрос MZ_FREE() (который по умолчанию вызывает free(), если вы не изменили макрос MZ_MALLOC) для освобождения блока, выделенного из heap.

  **Форма вызова [`mz_free`](../../docs/core_catalog/bindings/archive.lm2#L10220):**

  ```lm2
  archive\miniz\mz_free(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [miniz.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-161)

  Источник: [miniz.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L245) · [miniz.h:246](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0ec4fb639fcb5067).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_free](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L246)

- [`archive\z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7613)

  **Форма вызова [`z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L7613):**

  ```lm2
  archive\lzma_sdk\z7_AlignedAlloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f1defc5b6872b893).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L6833)

  **Форма вызова [`z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L6833):**

  ```lm2
  archive\lzma_sdk\z7_AlignedFree(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bbdda0adf6b5f3a9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

### Потоки, события и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `cs`, `cctx`, `pool`, `h` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `addend`, `progress`, `inSize`, `outSize`, `res`, `num`, `numGroups`, `startGroup` | Счётчик или сведения о прогрессе: обработанные входные/выходные объёмы, результат и выбранная группа рабочих потоков. |

- [`archive\CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L6925)

  **Форма вызова [`CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L6925):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Delete(input_cs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f75c164ad7ec90b1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L6930)

  **Форма вызова [`CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L6930):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Enter(input_cs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2c069425a15a5aea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L6944)

  **Форма вызова [`CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L6944):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Init(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0e29c4cc0e1cc50d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L6935)

  **Форма вызова [`CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L6935):**

  ```lm2
  archive\lzma_sdk\CriticalSection_Leave(input_cs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_154423e34bfa02f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L6969)

  **Форма вызова [`Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L6969):**

  ```lm2
  archive\lzma_sdk\Event_Close(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_019441e4d53cf820).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6974)

  **Форма вызова [`Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L6974):**

  ```lm2
  archive\lzma_sdk\Event_Reset(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a6c750fdea97b767).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L6979)

  **Форма вызова [`Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L6979):**

  ```lm2
  archive\lzma_sdk\Event_Set(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_42860ba0a64c2595).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L6984)

  **Форма вызова [`Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L6984):**

  ```lm2
  archive\lzma_sdk\Event_Wait(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1ccd7fff138dfe5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L3971)

  **Форма вызова [`Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L3971):**

  ```lm2
  archive\lzma_sdk\Handle_WaitObject(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0e9f6d0a4fac6cf0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L7519)

  **Форма вызова [`InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L7519):**

  ```lm2
  archive\lzma_sdk\InterlockedDecrement(input_addend)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b50c3dff15bacb2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L7524)

  **Форма вызова [`InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L7524):**

  ```lm2
  archive\lzma_sdk\InterlockedIncrement(input_addend)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8619afe34679b9b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L7158)

  **Форма вызова [`MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L7158):**

  ```lm2
  archive\lzma_sdk\MtCoder_Code(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtCoder.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c1e196b2e7279b82).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7166)

  **Форма вызова [`MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7166):**

  ```lm2
  archive\lzma_sdk\MtCoder_Construct(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtCoder.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_996a3b21e3253d90).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7171)

  **Форма вызова [`MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7171):**

  ```lm2
  archive\lzma_sdk\MtCoder_Destruct(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtCoder.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_24b6c73f3d88ef09).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L7233)

  **Форма вызова [`MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L7233):**

  ```lm2
  archive\lzma_sdk\MtProgress_GetError(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtDec.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L36) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0572204ee180fa13).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L5706)

  **Форма вызова [`MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L5706):**

  ```lm2
  archive\lzma_sdk\MtProgress_Init(input_p input_progress)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtDec.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L33) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_378cd2be3c74be7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L5731)

  **Форма вызова [`MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L5731):**

  ```lm2
  archive\lzma_sdk\MtProgress_ProgressAdd(input_p input_inSize input_outSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtDec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L35) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_700ad6e3c0bcadef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L7238)

  **Форма вызова [`MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L7238):**

  ```lm2
  archive\lzma_sdk\MtProgress_Progress_ST(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtDec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L34) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d634784551208bb4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L5717)

  **Форма вызова [`MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L5717):**

  ```lm2
  archive\lzma_sdk\MtProgress_SetError(input_p input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L37) · [MtDec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1c7a3683e020d9ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L7343)

  **Форма вызова [`Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L7343):**

  ```lm2
  archive\lzma_sdk\Semaphore_Close(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cbbac3ae80ea81f9).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L7348)

  **Форма вызова [`Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L7348):**

  ```lm2
  archive\lzma_sdk\Semaphore_Release1(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5066e7d365b195a9).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L5807)

  **Форма вызова [`Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L5807):**

  ```lm2
  archive\lzma_sdk\Semaphore_ReleaseN(input_p input_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2db4164d6bc8d494).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L7353)

  **Форма вызова [`Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L7353):**

  ```lm2
  archive\lzma_sdk\Semaphore_Wait(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c2112f2f32071215).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L7423)

  **Форма вызова [`ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L7423):**

  ```lm2
  archive\lzma_sdk\ThreadNextGroup_GetNext(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L157) · [Threads.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e78321a45061d3f5).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L6013)

  **Форма вызова [`ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L6013):**

  ```lm2
  archive\lzma_sdk\ThreadNextGroup_Init(input_p input_numGroups input_startGroup)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L156) · [Threads.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L154)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a024fae4902e247a).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L7408)

  **Форма вызова [`Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L7408):**

  ```lm2
  archive\lzma_sdk\Thread_Close(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_256df3f9057a57c2).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L7413)

  **Форма вызова [`Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L7413):**

  ```lm2
  archive\lzma_sdk\Thread_Wait_Close(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2264742d1be4ffc3).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L14740)

  **Форма вызова [`ZSTD_CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L14740):**

  ```lm2
  archive\zstd\CCtx_refThreadPool(input_cctx input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24928](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24928)

  Источник: [zstd.h:1985](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1985)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_7e3f469b101f525b).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_refThreadPool](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1985)

### Возможности процессора

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size`, `pc`, `state` | Для преобразования инструкций data — изменяемые байты, size — их число, pc — адрес начала блока; state переносит состояние между порциями. |
| `name`, `numItems`, `buf`, `bufSize`, `val`, `function`, `a`, `flags` | Аргументы системного запроса или настройки: строковый буфер, выбранная функция CPUID, параметры страниц и порог выделения памяти. |

- [`archive\CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L6646)

  **Форма вызова [`CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L6646):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AES()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [CpuArch.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-459) · [CpuArch.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-855)

  Источник: [CpuArch.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c582f59ae58c28ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L6654)

  #define MY_PF_SSSE3_INSTRUCTIONS_AVAILABLE 36 #define MY_PF_SSE4_1_INSTRUCTIONS_AVAILABLE 37 #define MY_PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38 #define MY_PF_AVX_INSTRUCTIONS_AVAILABLE 39 #define MY_PF_AVX2_INSTRUCTIONS_AVAILABLE 40 #define MY_PF_AVX512F_INSTRUCTIONS_AVAILABLE 41

  **Форма вызова [`CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L6654):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-646)

  Источник: [CpuArch.c:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L638) · [CpuArch.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_52cfaa9f009e8a94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6659)

  **Форма вызова [`CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6659):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-706)

  Источник: [CpuArch.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L681)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a47506ef3bc93ebb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L6664)

  **Форма вызова [`CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L6664):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX512F_AVX512VL()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-722)

  Источник: [CpuArch.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L682)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d7824457f35ea9ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L6669)

  **Форма вызова [`CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L6669):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CMOV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-421)

  Источник: [CpuArch.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L684)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f04d01dd518d977e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L6679)

  **Форма вызова [`CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L6679):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRYPTO()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-788)

  Источник: [CpuArch.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_565a367ae57cb878).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L6684)

  **Форма вызова [`CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L6684):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_NEON()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [CpuArch.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-789) · [CpuArch.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-830) · [CpuArch.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-904) · [CpuArch.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-920)

  Источник: [CpuArch.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L696)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c8150c777608f132).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L6689)

  **Форма вызова [`CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L6689):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_PageGB()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-767)

  Источник: [CpuArch.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L691)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7c7518aadd760ace).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L6715)

  **Форма вызова [`CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L6715):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-429)

  Источник: [CpuArch.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L685)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9da3ab7cee06be3a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L6720)

  **Форма вызова [`CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L6720):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-438)

  Источник: [CpuArch.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L686)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4af4cf51e493b35e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L6725)

  **Форма вызова [`CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L6725):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE41()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-469)

  Источник: [CpuArch.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ffccfa8f4b710e81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L6730)

  **Форма вызова [`CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L6730):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSSE3()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-464)

  Источник: [CpuArch.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L687)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bb2ed2a38975b3de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6735)

  **Форма вызова [`CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L6735):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_VAES_AVX2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-750)

  Источник: [CpuArch.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L683)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8010c6263cdb9338).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5101)

  **Форма вызова [`z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5101):**

  ```lm2
  archive\lzma_sdk\z7_BranchConvSt_X86_Dec(input_data input_size input_pc input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ff151bc923abdc1f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4994)

  **Форма вызова [`z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4994):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM64_Dec(input_data input_size input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0c9ce546919d813e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5008)

  **Форма вызова [`z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5008):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARMT_Dec(input_data input_size input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_35bfc5d3cd7c5b31).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5022)

  **Форма вызова [`z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5022):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM_Dec(input_data input_size input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_eef83e40d737c30b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5036)

  **Форма вызова [`z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5036):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_IA64_Dec(input_data input_size input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_83b03597fad83491).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5050)

  **Форма вызова [`z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5050):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_PPC_Dec(input_data input_size input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_18ed28288f3866e2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5064)

  **Форма вызова [`z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5064):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_RISCV_Dec(input_data input_size input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_dc33850622dff097).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5078)

  **Форма вызова [`z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5078):**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_SPARC_Dec(input_data input_size input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_faec3c867d44ea03).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L4926)

  **Форма вызова [`z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L4926):**

  ```lm2
  archive\lzma_sdk\z7_LargePage_Set(input_flags input_pageSize input_threshold)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c062609fa27ee2a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L6323)

  SwapBytes.h — фильтр преобразования байтового обмена 2023-04-02 : Игорь Павлов: Public Domain

  **Форма вызова [`z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L6323):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytes2(input_data input_numItems)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SwapBytes.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L1) · [SwapBytes.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_af4a9199a63fb5ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L6430)

  **Форма вызова [`z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L6430):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytes4(input_data input_numItems)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SwapBytes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5458b0869ad0b376).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6791)

  **Форма вызова [`z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6791):**

  ```lm2
  archive\lzma_sdk\z7_SwapBytesPrepare()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SwapBytes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5a9b04cfcbe9285d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L4968)

  MY_HWCAP_CHECK_FUNC (SHA3)

  **Форма вызова [`z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L4968):**

  ```lm2
  archive\lzma_sdk\z7_sysctlbyname_Get(input_name input_buf input_bufSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [CpuArch.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-956)

  Источник: [CpuArch.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L942) · [CpuArch.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L713)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_19e9ddf857a22d2f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L4953)

  **Форма вызова [`z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L4953):**

  ```lm2
  archive\lzma_sdk\z7_sysctlbyname_Get_UInt32(input_name input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [CpuArch.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-961)

  Источник: [CpuArch.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3108367a2ce8d9cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L4886)

  **Форма вызова [`z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L4886):**

  ```lm2
  archive\lzma_sdk\z7_x86_cpuid(input_a input_function)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [CpuArch.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-84) · [CpuArch.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-147) · [CpuArch.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-195)

  Источник: [CpuArch.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L671)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_63c63ab0931369dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L6767)

  **Форма вызова [`z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L6767):**

  ```lm2
  archive\lzma_sdk\z7_x86_cpuid_GetMaxFunc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [CpuArch.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-152) · [CpuArch.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-161)

  Источник: [CpuArch.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L672)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ca4d8666c20ba872).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

### Ключи и блочное шифрование

| Аргументы | Назначение и использование |
| --- | --- |
| `ivAes`, `aes`, `iv`, `key`, `keySize` | Состояние AES, начальный вектор и ключ. keySize измеряется в байтах и допускает 16, 24 или 32; iv содержит 16 байтов. |
| `data`, `numBlocks` | AES изменяет `data` на месте; `numBlocks` — число 16-байтовых блоков. |

- [`archive\AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L6398)

  ivAes - 16-байтовый pointer на iv+keyMode+roundKeys последовательность: UInt32[AES_NUM_IVMRK_WORDS]

  **Форма вызова [`AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L6398):**

  ```lm2
  archive\lzma_sdk\AesCbc_Init(input_ivAes input_iv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Aes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L27) · [Aes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2676b74105034e19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L6372)

  **Форма вызова [`AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L6372):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code(input_ivAes input_data input_numBlocks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Aes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_20946b57b8db9665).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L6379)

  **Форма вызова [`AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L6379):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code_HW(input_ivAes input_data input_numBlocks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Aes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_05da4b3a9aca36f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6386)

  **Форма вызова [`AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6386):**

  ```lm2
  archive\lzma_sdk\AesCtr_Code_HW_256(input_ivAes input_data input_numBlocks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Aes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a0c674a8a37988a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L6744)

  Вызовите AesGenTables один раз перед другими function AES.

  **Форма вызова [`AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L6744):**

  ```lm2
  archive\lzma_sdk\AesGenTables()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [Aes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L13) · [Aes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fc7b57454c26dcce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L6412)

  **Форма вызова [`Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L6412):**

  ```lm2
  archive\lzma_sdk\Aes_SetKey_Dec(input_aes input_key input_keySize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Aes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7892b6e326a9b602).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

### Параметры кодека и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `cctx`, `zcs`, `dctx`, `zds` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `pledgedSrcSize`, `maxCompressionLevel`, `maxWindowSize`, `compressionLevel` | Ожидаемый размер входа, предел окна или уровень сжатия. Эти параметры задают работу контекста и расчёт требуемой памяти. |
| `result`, `err`, `functionResult`, `code` | Результат, проверяемый на ошибку, или код для получения диагностического текста. |

- [`archive\sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L2707)

  То же, что и LZ4_compress_fast(), использует для своего состояния внешне выделенное пространство memory. Используйте LZ4_sizeofState(), чтобы узнать, сколько memory необходимо выделить, и выделяйте ее на границах 8-byte (обычно используя `malloc()`). Затем предоставьте этот buffer как `void* state` для function сжатия.

  **Форма вызова [`LZ4_sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L2707):**

  ```lm2
  archive\lz4\sizeofState()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [lz4.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-780)

  Источник: [lz4.h:246](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L246) · [lz4.h:252](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_a3e61d7d0c1b5b30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_sizeofState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L252)

- [`archive\sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2715)

  То же, что и LZ4_compress_HC(), но использование выделенного извне сегмента memory для `state`. `state` size обеспечивается LZ4_sizeofStateHC(). Сегмент memory должен быть выровнен по границам byte 8 (что обычный malloc() должен делать правильно).

  **Форма вызова [`LZ4_sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2715):**

  ```lm2
  archive\lz4\sizeofStateHC()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [lz4hc.c:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1586)

  Источник: [lz4hc.h:77](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L77) · [lz4hc.h:82](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_1622b4c3fd922208).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2721)

  < номер версии библиотеки; полезно проверить версию dll; требуется версия 1.3.0+

  **Форма вызова [`LZ4_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2721):**

  ```lm2
  archive\lz4\versionNumber()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [lz4.c:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-777)

  Источник: [lz4.c:774](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L774) · [lz4.h:146](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f872f19f87a72ee1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_versionNumber](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L146)

- [`archive\versionString`](../../docs/core_catalog/bindings/archive.lm2#L2690)

  < string версии библиотеки; полезно проверить версию dll; требуется версия 1.7.5+

  **Форма вызова [`LZ4_versionString`](../../docs/core_catalog/bindings/archive.lm2#L2690):**

  ```lm2
  archive\lz4\versionString()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [lz4.c:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-778)

  Источник: [lz4.h:147](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_0e8e0a9aaf11a490).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_versionString](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L147)

- [`archive\XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L3831)

  **Форма вызова [`XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L3831):**

  ```lm2
  archive\lzma_sdk\XzFlags_GetCheckSize(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_35830e5254859224).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L14991)

  Общий размер входных данных, подлежащих сжатию в один frame. Значение будет записано в заголовке frame, если только использование ZSTD_c_contentSizeFlag явно не запрещено. Это значение также будет контролироваться в конце frame и вызывать ошибку, если оно не будет соблюдено.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
  Примечание. 1 : pledgedSrcSize==0  на самом деле означает ноль, то есть пустой frame.
  Чтобы обозначить "unknown content size", передайте константу ZSTD_CONTENTSIZE_UNKNOWN.
  ZSTD_CONTENTSIZE_UNKNOWN  — значение по умолчанию для любого нового frame.
  Примечание. 2 : pledgedSrcSize  действителен только один раз для следующего frame.
  Он удаляется в конце frame и заменяется на ZSTD_CONTENTSIZE_UNKNOWN.
  Примечание 3: всякий раз, когда все входные данные предоставляются и используются в одном раунде, например, с помощью ZSTD_compress2() или немедленного вызова ZSTD_compressStream2(,,,ZSTD_e_end),
  , вместо этого это значение автоматически переопределяется srcSize.

  **Форма вызова [`ZSTD_CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L14991):**

  ```lm2
  archive\zstd\CCtx_setPledgedSrcSize(input_cctx input_pledgedSrcSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24813](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24813)

  Источник: [zstd.h:597](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L597) · [zstd.h:612](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e32c63bc2283ddaf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_setPledgedSrcSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L612)

- [`archive\CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15942)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15942):**

  ```lm2
  archive\zstd\CStreamInSize()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:29544](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29544)

  Источник: [zstd.h:859](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L859) · [zstd.h:872](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L872)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4ae0e367a636eb2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CStreamInSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L872)

- [`archive\CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15948)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15948):**

  ```lm2
  archive\zstd\CStreamOutSize()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:29546](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29546)

  Источник: [zstd.h:873](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873) · [streaming_compression.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_1ba8316f8ac7e521).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CStreamOutSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873)

- [`archive\DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15954)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15954):**

  ```lm2
  archive\zstd\DStreamInSize()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:44891](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44891)

  Источник: [zstd.h:983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983) · [streaming_decompression.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4d8d9157edf28331).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DStreamInSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983)

- [`archive\DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15961)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15961):**

  ```lm2
  archive\zstd\DStreamOutSize()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:44892](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44892)

  Источник: [zstd.h:984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984) · [streaming_decompression.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c144a9956e42118b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DStreamOutSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984)

- [`archive\estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L14132)

  ZSTD_estimate*() : эти function позволяют оценить использование memory будущим {D,C}Ctx до его создания. Это полезно в сочетании с ZSTD_initStatic(), что позволяет использовать статический buffer для состояния ZSTD_CCtx*.

  **Форма вызова [`ZSTD_estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L14132):**

  ```lm2
  archive\zstd\estimateCCtxSize(input_maxCompressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:25407](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25407)

  Источник: [zstd.h:1826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1826) · [zstd.h:1853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1853)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_71d2b336e05d254d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateCCtxSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1853)

- [`archive\estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L14141)

  ZSTD_estimateCStreamSize() предоставит достаточно большой бюджет memory для потокового сжатия с использованием любого уровня сжатия вплоть до указанного максимального. Он также будет считать размер src произвольным "large", что является наихудшим сценарием. Если известно, что srcSize всегда мал, ZSTD_estimateCStreamSize_usingCParams() может обеспечить более точную оценку. ZSTD_estimateCStreamSize_usingCParams() можно использовать в тандеме с ZSTD_getCParams() для создания cParams из compressionLevel. ZSTD_estimateCStreamSize_usingCCtxParams()  можно использовать в тандеме с ZSTD_CCtxParams_setParameter(). Поддерживается только однопоточное сжатие. Эта function вернет error code, если ZSTD_c_nbWorkers >= 1. Примечание. Оценка размера CStream верна только для однопоточного сжатия. ZSTD_estimateCStreamSize_usingCCtxParams() вернет error code, если ZSTD_c_nbWorkers >= 1. Примечание. function 2 : ZSTD_estimateCStreamSize*  в настоящее время несовместимы с производителем последовательностей на уровне блоков API. Оценки размера предполагают, что внешний производитель последовательности не зарегистрирован.

  **Форма вызова [`ZSTD_estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L14141):**

  ```lm2
  archive\zstd\estimateCStreamSize(input_maxCompressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:25466](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25466)

  Источник: [zstd.h:1858](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1858) · [zstd.h:1878](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1878)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_54b1dee9d87ca3d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateCStreamSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1878)

- [`archive\estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L15966)

  **Форма вызова [`ZSTD_estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L15966):**

  ```lm2
  archive\zstd\estimateDCtxSize()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:43353](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43353)

  Источник: [zstd.h:1856](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1856)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4593046add561c9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateDCtxSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1856)

- [`archive\estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L16260)

  **Форма вызова [`ZSTD_estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L16260):**

  ```lm2
  archive\zstd\estimateDStreamSize(input_maxWindowSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:45200](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45200)

  Источник: [zstd.h:1881](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1881)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b12d9dc9727f1800).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_estimateDStreamSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1881)

- [`archive\getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L16251)

  преобразовать результат в error code, который можно сравнить со списком перечисления ошибок

  **Форма вызова [`ZSTD_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L16251):**

  ```lm2
  archive\zstd\getErrorCode(input_functionResult)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:16061](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16061)

  Источник: [zstd.h:282](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_76814638b8f45501).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getErrorCode](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282)

- [`archive\getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16279)

  < предоставляет читаемую string из результата function

  **Форма вызова [`ZSTD_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16279):**

  ```lm2
  archive\zstd\getErrorName(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:16057](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16057)

  Источник: [zstd.h:283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_44bbfeb8d8ce01cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getErrorName](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283)

- [`archive\getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L13738)

  < То же, что ZSTD_getErrorName, но с использованием argument перечисления `ZSTD_ErrorCode`.

  **Форма вызова [`ZSTD_getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L13738):**

  ```lm2
  archive\zstd\getErrorString(input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:16065](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16065)

  Источник: [zstd_errors.h:100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_58f634ae736cf2c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getErrorString](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100)

- [`archive\initCStream_srcSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e78c155bac5860e5)

  **Форма вызова `ZSTD_initCStream_srcSize`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29654](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29654)

  Источник: [zstd.h:2714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2714)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e78c155bac5860e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initCStream_srcSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2714)

- [`archive\isError`](../../docs/core_catalog/bindings/archive.lm2#L16290)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Файлы пользователя; для dictionary_* также нужен файл словаря.

  **Форма вызова [`ZSTD_isError`](../../docs/core_catalog/bindings/archive.lm2#L16290):**

  ```lm2
  archive\zstd\isError(input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:16053](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16053)

  Источник: [zstd.h:276](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L276) · [zstd.h:281](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9dd75f33780541a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_isError](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L281)

- [`archive\sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L16133)

  ZSTD_sizeof_*() : требуется версия 1.4.0+. Эти function определяют использование memory _current_ для выбранного object. Обратите внимание, что использование объектной memory может меняться (увеличиваться или уменьшаться) с течением времени.

  **Форма вызова [`ZSTD_sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L16133):**

  ```lm2
  archive\zstd\sizeof_CCtx(input_cctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:23781](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23781)

  Источник: [zstd.h:1303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1303) · [zstd.h:1306](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1306)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_94accdbfaea32920).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_sizeof_CCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1306)

- [`archive\sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L16180)

  **Форма вызова [`ZSTD_sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L16180):**

  ```lm2
  archive\zstd\sizeof_CStream(input_zcs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:23791](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23791)

  Источник: [zstd.h:1308](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1308)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_ca2a92c5df8c382a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_sizeof_CStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1308)

- [`archive\sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L16190)

  **Форма вызова [`ZSTD_sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L16190):**

  ```lm2
  archive\zstd\sizeof_DCtx(input_dctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43345](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43345)

  Источник: [zstd.h:1307](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1307)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0831aef15fc5b10a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_sizeof_DCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1307)

- [`archive\sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L16222)

  **Форма вызова [`ZSTD_sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L16222):**

  ```lm2
  archive\zstd\sizeof_DStream(input_zds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:45172](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45172)

  Источник: [zstd.h:1309](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1309)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_df7c54bc0fbf57d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_sizeof_DStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1309)

- [`archive\zstd\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L15975)

  Возвращает версию библиотеки времени выполнения, значение (MAJOR*100*100 + MINOR*100 + RELEASE).

  **Пример LMX:**

  ```lm2
  archive\zstd\versionNumber()
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 10600. Пример не запускался (NOT_RUN).

  **Форма вызова [`ZSTD_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L15975):**

  ```lm2
  archive\zstd\versionNumber()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:16041](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16041)

  Источник: [zstd.h:117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L117) · [zstd.h:119](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4ff949c990ba23b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_versionNumber](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L119)

- [`archive\zstd\versionString`](../../docs/core_catalog/bindings/archive.lm2#L15856)

  Вернуть версию библиотеки времени выполнения, например "1.4.5". Требуется версия 1.3.0+.

  **Форма вызова [`ZSTD_versionString`](../../docs/core_catalog/bindings/archive.lm2#L15856):**

  ```lm2
  archive\zstd\versionString()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:16043](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16043)

  Источник: [zstd.h:126](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L126) · [zstd.h:128](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fb3d37ab8d5de945).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_versionString](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L128)

- [`archive\zError`](../../docs/core_catalog/bindings/archive.lm2#L8436)

  **Форма вызова [`zError`](../../docs/core_catalog/bindings/archive.lm2#L8436):**

  ```lm2
  archive\miniz\zError(input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniz.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-591)

  Источник: [miniz.h:591](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L591)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_60cab15d4f2f811e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: zError](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L591)

- [`archive\mz_error`](../../docs/core_catalog/bindings/archive.lm2#L8431)

  Возвращает строковое описание указанного error code или NULL, если error code недействителен.

  **Форма вызова [`mz_error`](../../docs/core_catalog/bindings/archive.lm2#L8431):**

  ```lm2
  archive\miniz\mz_error(input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [miniz.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-599)

  Источник: [miniz.h:447](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L447) · [miniz.h:448](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4b26e7e3cf4f523a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_error](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L448)

- [`archive\mz_version`](../../docs/core_catalog/bindings/archive.lm2#L10181)

  Возвращает string версии miniz.c.

  **Форма вызова [`mz_version`](../../docs/core_catalog/bindings/archive.lm2#L10181):**

  ```lm2
  archive\miniz\mz_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [miniz.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-182)

  Источник: [miniz.h:351](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L351) · [miniz.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_52afddc21123888e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_version](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L352)

- [`archive\zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L13106)

  основные function

  **Форма вызова [`zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L13106):**

  ```lm2
  archive\zlib\zlibVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zutil.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=ru#line-27)

  Источник: [zlib.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L222) · [zlib.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_c55900f765c0a145).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\zlib\zError`](../../docs/core_catalog/bindings/archive.lm2#L12202)

  недокументированные function (не являются частью zlib API)

  **Форма вызова [`zError`](../../docs/core_catalog/bindings/archive.lm2#L12202):**

  ```lm2
  archive\zlib\zError(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zutil.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=ru#line-139)

  Источник: [zutil.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zutil.c#L136) · [zlib.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2043)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_8b91dc377e55149b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

<a id="example-capi_4ff949c990ba23b6"></a>
#### Пример: `archive\zstd\versionNumber`

Чтение точного номера версии Zstandard.

```lm2
Examples:
    usage:
        return: uint
        run:
            return: archive\zstd\versionNumber()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_archives_zstd\Examples\usage\run()
```

Проверка ожидает нативный результат: `10600`.

[Пример LMX](../../docs/core_catalog/bindings/archives_zstd.help.lm2#L45) · [Проверка LMX](../../docs/core_catalog/bindings/archives_zstd.help.lm2#L57)

Статус исполнения проверок: `NOT_RUN`.

### Состояние потока и алгоритмические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `zcs`, `cctx`, `dctx`, `zds`, `streamPtr`, `streamHCPtr`, `h` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `size`, `workspace`, `workspaceSize`, `alloc`, `buffer`, `stateBuffer` | Память, её ёмкость и выбранный аллокатор. Workspace предоставляют на всё время использования размещённого в нём состояния. |
| `file`, `size`, `buf`, `filename`, `offset`, `origin`, `fd`, `len` | Файловый поток, байтовый буфер и его длина; offset/origin выбирают позицию, filename или fd — источник. |
| `lenLimit`, `curMatch`, `pos`, `son`, `distances`, `maxLen`, `numItems`, `subValue` | Состояние поиска повторов: предел длины, текущая позиция и кандидат совпадения; distances принимает найденные длины и расстояния. |

- [`archive\Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L6844)

  Delta.h — Дельта-конвертер 2023-03-03 : Игорь Павлов: Общественное достояние

  **Форма вызова [`Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L6844):**

  ```lm2
  archive\lzma_sdk\Delta_Init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Delta.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=ru#line-8)

  Источник: [Delta.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.c#L1) · [Delta.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L1)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a5ff9fe9acfe68f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L4874)

  **Форма вызова [`GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L4874):**

  ```lm2
  archive\lzma_sdk\GetMatchesSpec1(input_lenLimit input_curMatch input_pos input_buffer input_son input__cyclicBufferPos input__cyclicBufferSize input__cutValue input_distances input_maxLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_76e59a883c275a6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L7509)

  #pragma message(" ==== _GNU_SOURCE set") нам нужен _GNU_SOURCE для cpu_set_t, если мы компилируем для MUSL

  **Форма вызова [`HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L7509):**

  ```lm2
  archive\lzma_sdk\HandlePtr_Close(input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L21) · [Threads.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_231a075e47eb45ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L6442)

  Sort.h — function сортировки: Игорь Павлов: Public Domain

  **Форма вызова [`HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L6442):**

  ```lm2
  archive\lzma_sdk\HeapSort(input_p input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sort.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L1) · [Sort.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c92c38cdfc7401b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\initStream`](../../docs/core_catalog/bindings/archive.lm2#L2518)

  v1.9.0+ structure LZ4_stream_t должна быть инициализирована хотя бы один раз. Это делается автоматически при вызове LZ4_createStream(), но не тогда, когда structure просто объявлена в stack (например).

  **Форма вызова [`LZ4_initStream`](../../docs/core_catalog/bindings/archive.lm2#L2518):**

  ```lm2
  archive\lz4\initStream(input_stateBuffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4.c:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1682)

  Источник: [lz4.h:752](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L752) · [lz4.h:766](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L766)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4d134e20d5a29623).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_initStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L766)

- [`archive\initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2505)

  v1.9.0+ Требуется перед первым использованием статически выделенного LZ4_streamHC_t. До версии 1.9.0: вместо этого используйте LZ4_resetStreamHC().

  **Форма вызова [`LZ4_initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2505):**

  ```lm2
  archive\lz4\initStreamHC(input_buffer input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4hc.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1675)

  Источник: [lz4hc.h:281](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L281) · [lz4hc.h:285](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2ca520f16aa82984).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\resetStream`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4a91aca907d594e4)

  устаревший (v1.11.0) LZ4_resetStream(s) заменяется на LZ4_initStream(s, sizeof(*s)) : поведение такое же, @s может содержать мусор. Чтобы запустить новый stream в уже инициализированном состоянии, LZ4_resetStream_fast(s) работает быстрее.

  **Форма вызова `LZ4_resetStream`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [lz4.c:1694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1694)

  Источник: [lz4.c:1692](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1692) · [lz4.h:859](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4a91aca907d594e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_resetStream](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L863)

- [`archive\resetStreamHC`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_61605422b5ff3e24)

  устаревший (v1.11.0) LZ4_resetStreamHC(s, уровень) заменяется на: LZ4_initStreamHC(s, sizeof(*s)); LZ4_resetStreamHC_fast(s, уровень); То же поведение: @s может содержать мусор и инициализируется как состояние sizeof(LZ4_streamHC_t) byte. Чтобы запустить новый stream в уже инициализированном состоянии, можно использовать только LZ4_resetStreamHC_fast(s, level).

  **Форма вызова `LZ4_resetStreamHC`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [lz4hc.c:1698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1698)

  Источник: [lz4hc.c:1697](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1697) · [lz4hc.h:297](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_61605422b5ff3e24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L2136)

  Эти function сжимают данные последовательными блоками любого размера, используя предыдущие блоки в качестве словаря, чтобы улучшить степень сжатия. Одним из ключевых предположений является то, что предыдущие блоки (вплоть до 64 KB) ) остаются доступными для чтения при сжатии следующих блоков. Существует исключение для ring buffer, которые могут быть меньше, чем 64 KB. . Сценарий ring buffer автоматически обнаруживается и обрабатывается в LZ4_compress_HC_continue().

  **Форма вызова [`LZ4_resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L2136):**

  ```lm2
  archive\lz4\resetStreamHC_fast(input_streamHCPtr input_compressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4hc.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1704)

  Источник: [lz4hc.h:115](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L115) · [lz4hc.h:160](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_d6d68f9b9b0081ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L2882)

  v1.9.0+ Используйте это, чтобы подготовить LZ4_stream_t для новой цепочки зависимых блоков (например, LZ4_compress_fast_continue()).

  **Форма вызова [`LZ4_resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L2882):**

  ```lm2
  archive\lz4\resetStream_fast(input_streamPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lz4.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-1700)

  Источник: [lz4.h:345](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L345) · [lz4.h:367](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_c044169c122a1ba6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_resetStream_fast](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L367)

- [`archive\LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L6774)

  **Форма вызова [`LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L6774):**

  ```lm2
  archive\lzma_sdk\LoadSecurityDlls()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [DllSecur.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0c8db74485af222b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6779)

  **Форма вызова [`LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L6779):**

  ```lm2
  archive\lzma_sdk\LzFindPrepare()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [LzFind.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_83e70464d4cc3ad9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7143)

  только для части горы

  **Форма вызова [`MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7143):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Construct(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L100) · [LzFindMt.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2decd468b05e047f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5575)

  **Форма вызова [`MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5575):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Destruct(input_p input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f85d5c0243dc442b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L7134)

  вызовите MatchFinderMt_InitMt() перед IMatchFinder::Init()

  **Форма вызова [`MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L7134):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_InitMt(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L108) · [LzFindMt.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_653465804516f13d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L7148)

  **Форма вызова [`MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L7148):**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_ReleaseStream(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3f477c10165e161d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7097)

  **Форма вызова [`MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7097):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Construct(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9386629ab08056eb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L6828)

  void MatchFinder_Init(CMatchFinder *p);

  **Форма вызова [`MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L6828):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L147) · [LzFind.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c4a4fe4a12ab3a91).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L7102)

  **Форма вызова [`MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L7102):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_4(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7c5847136ffb4713).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L7089)

  #define Inline_MatchFinder_IsFinishedOK(p) \ ((p)->streamEndWasReached \ && (p)->streamPos == (p)->pos \ && (!(p)->directInput || (p)->directInputRem == 0))

  **Форма вызова [`MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L7089):**

  ```lm2
  archive\lzma_sdk\MatchFinder_NeedMove(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L60) · [LzFind.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5101770240f841b1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L4913)

  **Форма вызова [`MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L4913):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Normalize3(input_subValue input_items input_numItems)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_04364e121ba41e3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L7123)

  **Форма вызова [`MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L7123):**

  ```lm2
  archive\lzma_sdk\MatchFinder_ReadIfRequired(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_89f4e0a903af3406).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L6750)

  DllSecur.h -- DLL загрузка для безопасности 2023-03-03 : Игорь Павлов : Public Domain

  **Форма вызова [`My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L6750):**

  ```lm2
  archive\lzma_sdk\My_SetDefaultDllDirectories()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [DllSecur.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L1) · [DllSecur.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e9065355e35f6e3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7271)

  **Форма вызова [`Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7271):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Construct(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Ppmd7.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-52)

  Источник: [Ppmd7.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4ad7b33260f1f11d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L5781)

  **Форма вызова [`Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L5781):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Init(input_p input_maxOrder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Ppmd7.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-431)

  Источник: [Ppmd7.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_463e36d7276ad98c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L5795)

  **Форма вызова [`Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L5795):**

  ```lm2
  archive\lzma_sdk\Ppmd7_MakeEscFreq(input_p input_numMasked input_scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Ppmd7.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-930)

  Источник: [Ppmd7.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_268116de36e5df14).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L7276)

  **Форма вызова [`Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L7276):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update1(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Ppmd7.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-970)

  Источник: [Ppmd7.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9a420dc2b9529c3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L7281)

  **Форма вызова [`Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L7281):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update1_0(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Ppmd7.c:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-988)

  Источник: [Ppmd7.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_67008ba256df9164).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L7288)

  void Ppmd7_UpdateBin(CPpmd7 *p) { unsigned freq = p->FoundState->Freq; p->FoundState->Freq = (Byte)(freq + (freq < 128)); p->PrevSuccess = 1; p->RunLength++; Ppmd7_NextContext(p); }

  **Форма вызова [`Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L7288):**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update2(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [Ppmd7.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7.c&lang=ru#line-1016)

  Источник: [Ppmd7.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.c#L1005) · [Ppmd7.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f4cfc7d0816c0c7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L6130)

  **Форма вызова [`XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L6130):**

  ```lm2
  archive\lzma_sdk\XzCheck_Final(input_p input_digest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L97) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_87cb8e97d322f752).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L6141)

  **Форма вызова [`XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L6141):**

  ```lm2
  archive\lzma_sdk\XzCheck_Init(input_p input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L95) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_722b45497f850207).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L6118)

  **Форма вызова [`XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L6118):**

  ```lm2
  archive\lzma_sdk\XzCheck_Update(input_p input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L96) · [Xz.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L93)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_49f8f083c267fd22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L7459)

  **Форма вызова [`XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L7459):**

  ```lm2
  archive\lzma_sdk\XzStatInfo_Clear(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L502) · [Xz.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_50f69c9e8bc1bf20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7468)

  **Форма вызова [`Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7468):**

  ```lm2
  archive\lzma_sdk\Xz_Construct(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L125) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fcdd9923d1554325).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L6165)

  **Форма вызова [`Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L6165):**

  ```lm2
  archive\lzma_sdk\Xz_ParseHeader(input_p input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_204286e8e6b2c457).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6153)

  **Форма вызова [`Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6153):**

  ```lm2
  archive\lzma_sdk\Xz_ReadHeader(input_p input_inStream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_208413b13a59d0cf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L6485)

  Xz.h - Интерфейс Xz Игорь Павлов : Общественное достояние

  **Форма вызова [`Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L6485):**

  ```lm2
  archive\lzma_sdk\Xz_ReadVarInt(input_p input_maxSize input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L1) · [Xz.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ee478932fdf30738).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L6310)

  **Форма вызова [`Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L6310):**

  ```lm2
  archive\lzma_sdk\Xz_StateCoder_Bc_SetFromMethod_Func(input_p input_id input_func input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fc3533fc3bb7331a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L5121)

  **Форма вызова [`Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L5121):**

  ```lm2
  archive\lzma_sdk\Xz_WriteVarInt(input_buf input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e35c24a860241f74).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7498)

  **Форма вызова [`Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7498):**

  ```lm2
  archive\lzma_sdk\Xzs_Construct(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L141) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5abc4ae0f7388288).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L6283)

  Xzs_ReadBackward() необходимо вызывать для пустого object CXzs. Xzs_ReadBackward() может возвращать непустой object с (p->num != 0) даже в случае ошибки.

  **Форма вызова [`Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L6283):**

  ```lm2
  archive\lzma_sdk\Xzs_ReadBackward(input_p input_inStream input_startOffset input_progress input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L143) · [Xz.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3d5563a82d6a5a9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L14482)

  Существуют 2 различные вещи, которые можно сбросить независимо или совместно: - Сеанс: прекратит сжатие текущего frame и подготовит CCtx к запуску нового. Полезно после ошибки или для прерывания текущего сжатия. Любые внутренние данные, которые еще не очищены, удаляются. С nbWorkers >= 1, it ожидает завершения уже начатых заданий. parameter сжатия и словарь остаются неизменными. Они будут использоваться для сжатия следующего frame. Сброс сеанса никогда не дает сбоя. - parameter: изменяет все parameter обратно на "default". При этом также удаляются любые ссылки на любой словарь или внешний производитель последовательностей. parameter можно изменять только между сеансами 2 (т. е. в настоящее время сжатие не происходит), в противном случае сброс не удастся, и function вернет значение ошибки (которое можно проверить с помощью ZSTD_isError()) - Оба: аналогично сбросу сеанса с последующим сбросом parameter.

  **Форма вызова [`ZSTD_CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L14482):**

  ```lm2
  archive\zstd\CCtx_reset(input_cctx input_reset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:24966](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-24966)

  Источник: [zstd.h:620](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L620) · [zstd.h:635](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L635)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d7bc88eb5f8d7f87).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_CCtx_reset](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L635)

- [`archive\DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L15058)

  Верните DCtx в чистое состояние. Сессия и parameter могут быть сброшены вместе или по отдельности. ZSTD_reset_parameters можно использовать только в том случае, если ни один frame не распаковывается; в противном случае возвращается ZSTD_error_stage_wrong без сброса parameter. ZSTD_reset_session_and_parameters также удаляет любой активный frame. Успешный сброс parameter отбрасывает любой ссылочный префикс или словарь. См. ZSTD_DCtx_refPrefix(), чтобы узнать о влиянии сброса только сеанса на префикс.

  **Результат:** : 0 или error code, который можно проверить с помощью ZSTD_isError().

  **Форма вызова [`ZSTD_DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L15058):**

  ```lm2
  archive\zstd\DCtx_reset(input_dctx input_reset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:45155](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45155)

  Источник: [zstd.h:714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L714) · [zstd.h:724](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L724)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_49eb19328ba53014).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_DCtx_reset](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L724)

- [`archive\defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15865)

  < уровень сжатия по умолчанию, указанный ZSTD_CLEVEL_DEFAULT, требует v1.5.0+

  **Форма вызова [`ZSTD_defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15865):**

  ```lm2
  archive\zstd\defaultCLevel()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:31933](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31933)

  Источник: [zstd.h:286](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_dfaf2482220625de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_defaultCLevel](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286)

- [`archive\endStream`](../../docs/core_catalog/bindings/archive.lm2#L15017)

  Эквивалент ZSTD_compressStream2(zcs, выход, &emptyInput, ZSTD_e_end).

  **Форма вызова [`ZSTD_endStream`](../../docs/core_catalog/bindings/archive.lm2#L15017):**

  ```lm2
  archive\zstd\endStream(input_zcs input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:31777](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31777)

  Источник: [zstd.h:902](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L902) · [zstd.h:903](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L903)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fe1d50c3f54854fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_endStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L903)

- [`archive\flushStream`](../../docs/core_catalog/bindings/archive.lm2#L15024)

  Эквивалент ZSTD_compressStream2(zcs, выход, &emptyInput, ZSTD_e_flush).

  **Форма вызова [`ZSTD_flushStream`](../../docs/core_catalog/bindings/archive.lm2#L15024):**

  ```lm2
  archive\zstd\flushStream(input_zcs input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:31770](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31770)

  Источник: [zstd.h:900](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L900) · [zstd.h:901](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L901)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0edae9e26573f9c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_flushStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L901)

- [`archive\initCStream`](../../docs/core_catalog/bindings/archive.lm2#L15004)

  Эквивалентно:

  **Форма вызова [`ZSTD_initCStream`](../../docs/core_catalog/bindings/archive.lm2#L15004):**

  ```lm2
  archive\zstd\initCStream(input_zcs input_compressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29669](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29669)

  Источник: [zstd.h:882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L882) · [zstd.h:892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L892)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fe3cad5a76fe302e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L892)

- [`archive\initCStream_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_36ff9e540b219002)

  **Форма вызова `ZSTD_initCStream_advanced`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29627](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29627)

  Источник: [zstd.h:2750](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2750)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_36ff9e540b219002).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initCStream_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2750)

- [`archive\initDStream`](../../docs/core_catalog/bindings/archive.lm2#L16099)

  Инициализируйте/сбросьте состояние DStream для новой операции распаковки. Вызов перед новой операцией декомпрессии с использованием того же DStream.

  **Форма вызова [`ZSTD_initDStream`](../../docs/core_catalog/bindings/archive.lm2#L16099):**

  ```lm2
  archive\zstd\initDStream(input_zds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44948](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44948)

  Источник: [zstd.h:946](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L946) · [zstd.h:954](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4b578587d85d89db).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L954)

- [`archive\initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15440)

  ZSTD_initStatic*() : Инициализировать object, используя предварительно выделенный buffer фиксированного размера. Предоставленный pointer *должен быть выровнен по byte 8*. buffer должен пережить object. насколько большим должно быть рабочее пространство для поддержки целевого сценария.

  **Результат:** : pointer на object (тот же адрес, что и в рабочей области, но другой type) или NULL в случае ошибки (слишком маленький размер, неправильное alignment и т. д.). Примечание: zstd никогда не будет изменять размер или malloc() при использовании статического buffer.
  Если object требуется больше memory, чем доступно, zstd просто выдаст ошибку (обычно ZSTD_error_memory_allocation).
  Примечание 2: соответствующая function "free" отсутствует.
  Поскольку рабочее пространство выделяется извне, его также необходимо освободить извне.
  Примечание. 3 : cParams : . Используйте ZSTD_getCParams() для преобразования уровня сжатия в связанный с ним cParams.
  Ограничение 1: в настоящее время несовместимо с созданием внутреннего словаря, инициируемым ZSTD_CCtx_loadDictionary(), ZSTD_DCtx_loadDictionary(), ZSTD_DCtx_refPrefix(),
  ZSTD_initCStream_usingDict()  или ZSTD_initDStream_usingDict().
  Для однократной декомпрессии ZSTD_decompress_usingDict() не требует выделения.
  В противном случае используйте ZSTD_initStaticDDict() + ZSTD_DCtx_refDDict().
  Ограничение 2: статический cctx в настоящее время несовместим с многопоточностью.
  Ограничение 3: статический dctx несовместим с устаревшей поддержкой.

  **Форма вызова [`ZSTD_initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15440):**

  ```lm2
  archive\zstd\initStaticCCtx(input_workspace input_workspaceSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:23699](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-23699)

  Источник: [zstd.h:1895](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1895) · [zstd.h:1919](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1919)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b674299c1eca324c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initStaticCCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1919)

- [`archive\initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L15452)

  < то же, что ZSTD_initStaticCCtx()

  **Форма вызова [`ZSTD_initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L15452):**

  ```lm2
  archive\zstd\initStaticCStream(input_workspace input_workspaceSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:29525](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29525)

  Источник: [zstd.h:1920](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920) · [zstd.c:29525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L29525)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_bcd3b262c5c0ff73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initStaticCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920)

- [`archive\initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15463)

  **Форма вызова [`ZSTD_initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15463):**

  ```lm2
  archive\zstd\initStaticDCtx(input_workspace input_workspaceSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:43408](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43408)

  Источник: [zstd.h:1922](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1922)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_eb12b2fe87c7e12e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initStaticDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1922)

- [`archive\initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L15475)

  < то же, что ZSTD_initStaticDCtx()

  **Форма вызова [`ZSTD_initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L15475):**

  ```lm2
  archive\zstd\initStaticDStream(input_workspace input_workspaceSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44873](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44873)

  Источник: [zstd.h:1923](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_956e2742c7fd5dd6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_initStaticDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923)

- [`archive\isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L15874)

  Возвращает 1, если библиотека собрана с использованием стандартных flag компиляции и участвует в гарантиях детерминизма с другими сборками той же версии. Если эта function возвращает 0, это означает, что библиотека была скомпилирована с нестандартными flag компиляции, которые изменяют выходные данные компрессора. В основном это используется для набора тестов детерминизма Zstd, который запускается только тогда, когда эта function возвращает 1.

  **Форма вызова [`ZSTD_isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L15874):**

  ```lm2
  archive\zstd\isDeterministicBuild()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:16067](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-16067)

  Источник: [zstd.h:3226](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3226) · [zstd.h:3236](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3236)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b631dccf97cf6f6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_isDeterministicBuild](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3236)

- [`archive\maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15880)

  < максимально доступный уровень сжатия

  **Форма вызова [`ZSTD_maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15880):**

  ```lm2
  archive\zstd\maxCLevel()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:31931](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31931)

  Источник: [zstd.h:285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4e215c2c331de2c6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_maxCLevel](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285)

- [`archive\minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15886)

  < минимально допустимый уровень отрицательного сжатия, требуется v1.4.0+

  **Форма вызова [`ZSTD_minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15886):**

  ```lm2
  archive\zstd\minCLevel()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zstd.c:31932](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-31932)

  Источник: [zstd.h:284](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_97ca6b7d954da259).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_minCLevel](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284)

- [`archive\nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L16046)

  **Форма вызова [`ZSTD_nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L16046):**

  ```lm2
  archive\zstd\nextInputType(input_dctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:44414](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44414)

  Источник: [zstd.h:3222](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3222)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_43befd72b02b80f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_nextInputType](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3222)

- [`archive\resetCStream`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_29cc3122c194a213)

  **Форма вызова `ZSTD_resetCStream`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:29561](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-29561)

  Источник: [zstd.h:2806](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2806)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_29cc3122c194a213).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_resetCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2806)

- [`archive\resetDStream`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8a854b1a8d75c682)

  **Форма вызова `ZSTD_resetDStream`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:44970](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44970)

  Источник: [zstd.h:2874](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2874)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8a854b1a8d75c682).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_resetDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2874)

- [`archive\toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L15997)

  Сообщите, сколько byte готовы к немедленному сбросу. Полезно для многопоточных сценариев (nbWorkers >= 1). Проверьте самое старое активное задание, определенное как самое старое задание, еще не полностью очищенное, и проверьте его output buffer.

  **Результат:** : объем данных, хранящихся в самом старом задании и готовых к немедленной очистке.
  если @return == 0, это означает либо:
  + нет активного задания (можно проверить с помощью ZSTD_frameProgression()), или + самое старое задание все еще активно сжимает данные, но все, что оно создало, также было сброшено, поэтому скорость очистки ограничена скоростью производства самого старого задания, независимо от скорости параллельных (и более новых) заданий.

  **Форма вызова [`ZSTD_toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L15997):**

  ```lm2
  archive\zstd\toFlushNow(input_cctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zstd.c:25505](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-25505)

  Источник: [zstd.h:2826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2826) · [zstd.h:2839](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2839)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4838977939ca9de9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_toFlushNow](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2839)

- [`archive\call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L10940)

  #define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

  **Форма вызова [`call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L10940):**

  ```lm2
  archive\minizip\call_zopen64(input_pfilefunc input_filename input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ioapi.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-31)

  Источник: [ioapi.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.c#L18) · [ioapi.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_543c76eec78cad8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L10968)

  **Форма вызова [`call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L10968):**

  ```lm2
  archive\minizip\call_zseek64(input_pfilefunc input_filestream input_offset input_origin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ioapi.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-40)

  Источник: [ioapi.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_ec8ac7575e83e714).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L10952)

  **Форма вызова [`call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L10952):**

  ```lm2
  archive\minizip\call_ztell64(input_pfilefunc input_filestream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [ioapi.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcontrib%2Fminizip%2Fioapi.c&lang=ru#line-53)

  Источник: [ioapi.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1b1f2f90001348d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: minizip](https://github.com/madler/zlib)

- [`archive\gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L12342)

  Свяжите gzFile с file descriptor fd. file descriptor получаются из таких вызовов, как open, dup, creat, pipe или fileno (если файл ранее был открыт с помощью fopen). parameter режима такой же, как в gzopen. 'e' в режиме установит flag fd для закрытия файла при вызове execve(). 'N' в режиме установит flag неблокировки fd.

  **Форма вызова [`gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L12342):**

  ```lm2
  archive\zlib\gzbuffer(input_file input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzlib.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-327)

  Источник: [gzlib.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L326) · [zlib.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a1e00c410ab43255).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L12134)

  Возвращайте true (1), если индикатор конца файла был установлен во время чтения, и false (0) в противном случае. Обратите внимание, что индикатор конца файла устанавливается только в том случае, если чтение пыталось пройти за конец ввода, но не удалось. Следовательно, как и feof(), gzeof() может возвращать false, даже если больше нет данных для чтения, в случае, если последний запрос на чтение был для точного количества byte, оставшихся во входном файле. Это произойдет, если размер входного файла точно кратен размеру buffer.

  **Форма вызова [`gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L12134):**

  ```lm2
  archive\zlib\gzdirect(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzread.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-684)

  Источник: [gzread.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L683) · [zlib.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1721)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_0a6af755a632c4c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L12419)

  ZEXTERN gzFile ZEXPORT gzopen(const char *path, const char *mode);

  **Форма вызова [`gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L12419):**

  ```lm2
  archive\zlib\gzdopen(input_fd input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzlib.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-303)

  Источник: [gzlib.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L302) · [zlib.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1360)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_9a76d5faa4712f98).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzfread`](../../docs/core_catalog/bindings/archive.lm2#L12694)

  Чтение и распаковка до len несжатых byte из файла в buf. Если входной файл не в format gzip, gzread копирует заданное количество byte в buffer непосредственно из файла.

  **Форма вызова [`gzfread`](../../docs/core_catalog/bindings/archive.lm2#L12694):**

  ```lm2
  archive\zlib\gzfread(input_buf input_size input_nitems input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzread.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-474)

  Источник: [gzread.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L473) · [zlib.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_9098d5c5caac5b42).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L12713)

  Сжать и записать несжатые byte len в buf в файл. gzwrite возвращает количество записанных несжатых byte или 0 в случае ошибки или если len равен 0. Если место назначения записи неблокирующее, то gzwrite() может вернуть количество записанных byte, отличное от 0 и меньшее len.

  **Форма вызова [`gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L12713):**

  ```lm2
  archive\zlib\gzfwrite(input_buf input_size input_nitems input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzwrite.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-295)

  Источник: [gzwrite.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L294) · [zlib.h:1527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1527)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a868d4771011d947).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzgets`](../../docs/core_catalog/bindings/archive.lm2#L12310)

  Сжать и записать в файл заданную string s с null terminator, исключая null terminator.

  **Форма вызова [`gzgets`](../../docs/core_catalog/bindings/archive.lm2#L12310):**

  ```lm2
  archive\zlib\gzgets(input_file input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzread.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-618)

  Источник: [gzread.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L617) · [zlib.h:1583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1583)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_286f3946baacb07a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L12094)

  -- см. zlib.h --

  **Форма вызова [`gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L12094):**

  ```lm2
  archive\zlib\gzoffset(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzlib.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-494)

  Источник: [gzlib.c:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L493) · [zlib.h:2029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2029)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_823ffe2616e2fc21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L12078)

  -- см. zlib.h --

  **Форма вызова [`gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L12078):**

  ```lm2
  archive\zlib\gzoffset64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzlib.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-473)

  Источник: [gzlib.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L472) · [zlib.h:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1992)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_18ac386cd974b6da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L12159)

  ZEXTERN z_off_t ZEXPORT gzseek (файл gzFile, offset z_off_t, откуда int);

  **Форма вызова [`gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L12159):**

  ```lm2
  archive\zlib\gzrewind(input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzlib.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzlib.c&lang=ru#line-351)

  Источник: [gzlib.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L350) · [zlib.h:1669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_39d5fe2fcc1c1a22).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L12434)

  Прочитайте и распакуйте один byte из файла. gzgetc возвращает этот byte или -1 в случае конца файла или ошибки. Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов вернет -1, чтобы сигнализировать об ошибке.

  **Форма вызова [`gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L12434):**

  ```lm2
  archive\zlib\gzungetc(input_c input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzread.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzread.c&lang=ru#line-551)

  Источник: [gzread.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L550) · [zlib.h:1621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1621)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_4ae43767855c2781).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L12246)

  -- см. zlib.h --

  **Форма вызова [`gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L12246):**

  ```lm2
  archive\zlib\gzvprintf(input_file input_format input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [gzwrite.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=ru#line-420)

  Источник: [gzwrite.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L419) · [zlib.h:2058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2058)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a065b82e35cc92ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L13125)

  Вся memory, выделенная inflateBackInit(), освобождается.

  **Форма вызова [`zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L13125):**

  ```lm2
  archive\zlib\zlibCompileFlags()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [zutil.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzutil.c&lang=ru#line-31)

  Источник: [zlib.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1213) · [zlib.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_348355c35ddef6e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L7107)

  **Форма вызова [`MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L7107):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_HighHash(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a85fa87d89593bbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L7112)

  **Форма вызова [`MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L7112):**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_LowHash(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c4d3981d8c654952).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
