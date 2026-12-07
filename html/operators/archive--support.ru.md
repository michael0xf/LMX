# Буферы и служебные операции

Буферы и служебные операции — библиотеки LZ4, LZMA SDK, miniz, MiniZip, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L2748) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L11280) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L9878) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L838) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L6768) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |
| MiniZip | [Справка](../../docs/core_catalog/bindings/xlsxio_minizip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L8789) | Чтение и запись ZIP-архивов и поиск записей по имени. |

<a id="purpose-support"></a>
## Буферы и служебные операции

Контексты кодеков, буферы, таблицы поиска и средства параллельной обработки обслуживают основной цикл сжатия. Создание и освобождение должны относиться к одному семейству; сведения о версии и возможностях читаются отдельно.

### Выделение памяти и контексты

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `cctx`, `dctx`, `zcs`, `zds`, `pool`, `streamPtr`, `streamHCPtr` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `size`, `alloc`, `address`, `customMem` | Память, её ёмкость и выбранный аллокатор. Workspace предоставляют на всё время использования размещённого в нём состояния. |
| `func`, `param`, `opaque`, `signaled`, `initCount`, `maxCount`, `numThreads`, `affinity` | Функция потока с пользовательским параметром, начальное состояние события/семафора и параметры размещения потоков. |

- [`archive\AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5373)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AlignOffsetAlloc_CreateVTable(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a840e354f802908e).

- [`archive\AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L4015)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_Create(p := input_p; signaled := input_signaled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_90914f9d3a13ff56).

- [`archive\AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L5383)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_CreateNotSignaled(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_45ec1972e46fec82).

- [`archive\AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L5388)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AutoResetEvent_OptCreate_And_Reset(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_28d847c3263ec752).

- [`archive\BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L6052)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\BigAlloc(size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_eae20e335b424a73).

- [`archive\BigFree`](../../docs/core_catalog/bindings/archive.lm2#L5329)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\BigFree(address := input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_81c2d4af3b85613f).

- [`archive\createStream`](../../docs/core_catalog/bindings/archive.lm2#L2363)

  -****************************** function потоковой передачи ******************************

  **Форма вызова:**

  ```lm2
  archive\lz4\createStream()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [lz4.c:1656](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1656) · [lz4.h:340](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L340)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_3ba7b90f4e0e1228).

- [`archive\createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2354)

  Эти function создают и освобождают memory для состояния потоковой передачи LZ4 HC . Вновь созданные состояния автоматически инициализируются. Одно и то же состояние можно использовать несколько раз подряд, начиная с LZ4_resetStreamHC_fast() для запуска нового stream блоков.

  **Форма вызова:**

  ```lm2
  archive\lz4\createStreamHC()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [lz4hc.c:1653](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1653) · [lz4hc.h:106](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_67b9f928e1b7b43e).

- [`archive\freeStream`](../../docs/core_catalog/bindings/archive.lm2#L2485)

  **Форма вызова:**

  ```lm2
  archive\lz4\freeStream(streamPtr := input_streamPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4.h:341](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_44ea28d740122cb9).

- [`archive\freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2475)

  **Форма вызова:**

  ```lm2
  archive\lz4\freeStreamHC(streamHCPtr := input_streamHCPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4hc.h:113](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L113)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f4a4e9f9feb23246).

- [`archive\ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L4284)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\ManualResetEvent_Create(p := input_p; signaled := input_signaled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fc64aeac41e0f916).

- [`archive\ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L5597)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\ManualResetEvent_CreateNotSignaled(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4d3679c85b996b1f).

- [`archive\MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4315)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Create(p := input_p; historySize := input_historySize; keepAddBufferBefore := input_keepAddBufferBefore; matchMaxLen := input_matchMaxLen; keepAddBufferAfter := input_keepAddBufferAfter; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_15551a859b7b8309).

- [`archive\MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L4326)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_CreateVTable(p := input_p; vTable := input_vTable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_02ae59eb95277dff).

- [`archive\MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L4374)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_Create(p := input_p; historySize := input_historySize; keepAddBufferBefore := input_keepAddBufferBefore; matchMaxLen := input_matchMaxLen; keepAddBufferAfter := input_keepAddBufferAfter; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ec1d568e1489a8eb).

- [`archive\MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L4385)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_CreateVTable(p := input_p; vTable := input_vTable)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9aee373ca7867b61).

- [`archive\MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L4337)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_Free(p := input_p; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c2cdd034a93dcdfa).

- [`archive\MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L6057)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MidAlloc(size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_35ec9d373ef14646).

- [`archive\MidFree`](../../docs/core_catalog/bindings/archive.lm2#L5334)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MidFree(address := input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6dca5f3800472f9b).

- [`archive\MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5767)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtProgressThunk_CreateVTable(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtCoder.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9f871b498a7b2046).

- [`archive\MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L6043)

  разрешено, так как free(NULL) MyAlloc(0) : возвращает NULL : но malloc(0) разрешено возвращать NULL или non_NULL MyRealloc(NULL, 0) : returns NULL : но realloc(NULL, 0) может возвращать NULL или non_NULL. MyRealloc() аналогичен realloc() в следующих случаях: MyRealloc(non_NULL, 0) :  возвращает NULL и всегда вызывает MyFree(ptr) MyRealloc(NULL, non_ZERO) :  возвращает NULL, если выделение не удалось. MyRealloc(non_NULL, non_ZERO) :  возвращает NULL, если не удалось перераспределение.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MyAlloc(size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L11) · [Alloc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fdaaec6546c064eb).

- [`archive\MyFree`](../../docs/core_catalog/bindings/archive.lm2#L5339)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MyFree(address := input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_50edf92c04c9fa3d).

- [`archive\MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L3708)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MyRealloc(address := input_address; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_995b18af81b1d421).

- [`archive\Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L4476)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7_Alloc(p := input_p; size := input_size; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a4393a2a7c06427f).

- [`archive\Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L4462)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7_Free(p := input_p; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_66ee8b34b2b5e9a7).

- [`archive\Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L4541)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Semaphore_Create(p := input_p; initCount := input_initCount; maxCount := input_maxCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_50f6fe8945c11884).

- [`archive\Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L4548)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Semaphore_OptCreateInit(p := input_p; initCount := input_initCount; maxCount := input_maxCount)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L182)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_643fd9fea1b0664d).

- [`archive\Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L4747)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Thread_Create(p := input_p; func := input_func; param := input_param)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_001f7fa8d8478dc0).

- [`archive\Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L4763)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_Affinity(p := input_p; func := input_func; param := input_param; affinity := input_affinity)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d2724a75ee394086).

- [`archive\Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L4779)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_CpuSet(p := input_p; func := input_func; param := input_param; cpuSet := input_cpuSet)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5f33c35acd21637f).

- [`archive\Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L4797)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Thread_Create_With_Group(p := input_p; func := input_func; param := input_param; group := input_group; affinityMask := input_affinityMask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b9ee5d4d4e242871).

- [`archive\Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L4896)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xz_Free(p := input_p; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_63e63a3775cbcf5b).

- [`archive\Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L5009)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xzs_Free(p := input_p; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1f42c4c91a787cc2).

- [`archive\createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L13277)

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

  Источник: [zstd.h:303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L303) · [dictionary_compression.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_48a996bd5f8619db).

- [`archive\createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L11339)

  **Форма вызова:**

  ```lm2
  archive\zstd\createCCtx_advanced(customMem := input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1960](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1960)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_2ef482ee099ffa8e).

- [`archive\createCStream`](../../docs/core_catalog/bindings/archive.lm2#L13297)

  **Форма вызова:**

  ```lm2
  archive\zstd\createCStream()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [zstd.h:809](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L809)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_de49286640ae8dd7).

- [`archive\createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L11348)

  **Форма вызова:**

  ```lm2
  archive\zstd\createCStream_advanced(customMem := input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1961](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1961)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0c816f0d0bef0ce0).

- [`archive\createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L13305)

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

  Источник: [zstd.h:326](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L326) · [dictionary_decompression.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9717a8c1ea09e8b2).

- [`archive\createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L11357)

  **Форма вызова:**

  ```lm2
  archive\zstd\createDCtx_advanced(customMem := input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1962](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1962)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b0b8b0ddbe49a107).

- [`archive\createDStream`](../../docs/core_catalog/bindings/archive.lm2#L13313)

  **Форма вызова:**

  ```lm2
  archive\zstd\createDStream()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [zstd.h:941](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L941)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_27799ab343d77f2b).

- [`archive\createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L11366)

  **Форма вызова:**

  ```lm2
  archive\zstd\createDStream_advanced(customMem := input_customMem)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1963](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1963)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_23d5343fcde9726c).

- [`archive\createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L13539)

  **Форма вызова:**

  ```lm2
  archive\zstd\createThreadPool(numThreads := input_numThreads)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1983)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_90a57ad6d60eae0c).

- [`archive\freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L13369)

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

  Источник: [zstd.h:304](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304) · [zstd.h:304](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e3f5c3c6e141fcc6).

- [`archive\freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L13419)

  принять pointer NULL

  **Форма вызова:**

  ```lm2
  archive\zstd\freeCStream(zcs := input_zcs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:810](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810) · [zstd.h:810](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e48f3c63ea7fe5c7).

- [`archive\freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L13448)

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

  Источник: [zstd.h:327](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327) · [zstd.h:327](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9519bc16376e96aa).

- [`archive\freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L13475)

  принять pointer NULL

  **Форма вызова:**

  ```lm2
  archive\zstd\freeDStream(zds := input_zds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:942](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942) · [zstd.h:942](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_529d7b119ee8f933).

- [`archive\freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L13492)

  принять pointer NULL

  **Форма вызова:**

  ```lm2
  archive\zstd\freeThreadPool(pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984) · [zstd.h:1984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b625862812a3c2ab).

- [`archive\miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L7426)

  **Форма вызова:**

  ```lm2
  archive\miniz\miniz_def_alloc_func(opaque := input_opaque; items := input_items; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_common.h:80](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_7687a9cdfa1ee41d).

- [`archive\miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L8370)

  **Форма вызова:**

  ```lm2
  archive\miniz\miniz_def_free_func(opaque := input_opaque; address := input_address)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_common.h:81](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_58f211be646b16de).

- [`archive\miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L7383)

  **Форма вызова:**

  ```lm2
  archive\miniz\miniz_def_realloc_func(opaque := input_opaque; address := input_address; items := input_items; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_common.h:82](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_common.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0ffb49fc8737b301).

- [`archive\mz_free`](../../docs/core_catalog/bindings/archive.lm2#L8380)

  mz_free() внутренне использует макрос MZ_FREE() (который по умолчанию вызывает free(), если вы не изменили макрос MZ_MALLOC) для освобождения блока, выделенного из heap.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_free(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz.h:245](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L245) · [miniz.h:246](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L246)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0ec4fb639fcb5067).

- [`archive\z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L6062)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_AlignedAlloc(size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f1defc5b6872b893).

- [`archive\z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L5353)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_AlignedFree(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bbdda0adf6b5f3a9).

### Потоки, события и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `cs`, `cctx`, `pool`, `h` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `addend`, `progress`, `inSize`, `outSize`, `res`, `num`, `numGroups`, `startGroup` | Счётчик или сведения о прогрессе: обработанные входные/выходные объёмы, результат и выбранная группа рабочих потоков. |

- [`archive\CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L5445)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CriticalSection_Delete(cs := input_cs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f75c164ad7ec90b1).

- [`archive\CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L5450)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CriticalSection_Enter(cs := input_cs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2c069425a15a5aea).

- [`archive\CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L5464)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CriticalSection_Init(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L187)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0e29c4cc0e1cc50d).

- [`archive\CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L5455)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CriticalSection_Leave(cs := input_cs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_154423e34bfa02f4).

- [`archive\Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L5489)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Event_Close(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L218)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_019441e4d53cf820).

- [`archive\Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L5494)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Event_Reset(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a6c750fdea97b767).

- [`archive\Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L5499)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Event_Set(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_42860ba0a64c2595).

- [`archive\Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L5504)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Event_Wait(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1ccd7fff138dfe5b).

- [`archive\Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L2821)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Handle_WaitObject(h := input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0e9f6d0a4fac6cf0).

- [`archive\InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L2899)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\InterlockedDecrement(addend := input_addend)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b50c3dff15bacb2e).

- [`archive\InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L2904)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\InterlockedIncrement(addend := input_addend)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8619afe34679b9b0).

- [`archive\MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L5678)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtCoder_Code(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtCoder.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L136)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c1e196b2e7279b82).

- [`archive\MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5686)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtCoder_Construct(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtCoder.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_996a3b21e3253d90).

- [`archive\MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5691)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtCoder_Destruct(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtCoder.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtCoder.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_24b6c73f3d88ef09).

- [`archive\MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L5753)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtProgress_GetError(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtDec.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0572204ee180fa13).

- [`archive\MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L4426)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtProgress_Init(p := input_p; progress := input_progress)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtDec.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_378cd2be3c74be7f).

- [`archive\MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L4451)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtProgress_ProgressAdd(p := input_p; inSize := input_inSize; outSize := input_outSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtDec.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_700ad6e3c0bcadef).

- [`archive\MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L5758)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtProgress_Progress_ST(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtDec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d634784551208bb4).

- [`archive\MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L4437)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtProgress_SetError(p := input_p; res := input_res)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [MtDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1c7a3683e020d9ab).

- [`archive\Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L5863)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Semaphore_Close(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cbbac3ae80ea81f9).

- [`archive\Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L5868)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Semaphore_Release1(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5066e7d365b195a9).

- [`archive\Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L4527)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Semaphore_ReleaseN(p := input_p; num := input_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2db4164d6bc8d494).

- [`archive\Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L5873)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Semaphore_Wait(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L237)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c2112f2f32071215).

- [`archive\ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L5943)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\ThreadNextGroup_GetNext(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e78321a45061d3f5).

- [`archive\ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L4733)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\ThreadNextGroup_Init(p := input_p; numGroups := input_numGroups; startGroup := input_startGroup)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a024fae4902e247a).

- [`archive\Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L5928)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Thread_Close(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_256df3f9057a57c2).

- [`archive\Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L5933)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Thread_Wait_Close(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2264742d1be4ffc3).

- [`archive\CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L12762)

  **Форма вызова:**

  ```lm2
  archive\zstd\CCtx_refThreadPool(cctx := input_cctx; pool := input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1985](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1985)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_7e3f469b101f525b).

### Возможности процессора

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size`, `pc`, `state` | Для преобразования инструкций data — изменяемые байты, size — их число, pc — адрес начала блока; state переносит состояние между порциями. |
| `name`, `numItems`, `buf`, `bufSize`, `val`, `function`, `a`, `flags` | Аргументы системного запроса или настройки: строковый буфер, выбранная функция CPUID, параметры страниц и порог выделения памяти. |

- [`archive\CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L5166)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AES()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L679)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c582f59ae58c28ad).

- [`archive\CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L5174)

  #define MY_PF_SSSE3_INSTRUCTIONS_AVAILABLE 36 #define MY_PF_SSE4_1_INSTRUCTIONS_AVAILABLE 37 #define MY_PF_SSE4_2_INSTRUCTIONS_AVAILABLE 38 #define MY_PF_AVX_INSTRUCTIONS_AVAILABLE 39 #define MY_PF_AVX2_INSTRUCTIONS_AVAILABLE 40 #define MY_PF_AVX512F_INSTRUCTIONS_AVAILABLE 41

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.c:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L638) · [CpuArch.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_52cfaa9f009e8a94).

- [`archive\CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L5179)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L681)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a47506ef3bc93ebb).

- [`archive\CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L5184)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_AVX512F_AVX512VL()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L682)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d7824457f35ea9ff).

- [`archive\CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L5189)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CMOV()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L684)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f04d01dd518d977e).

- [`archive\CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L5199)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRYPTO()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_565a367ae57cb878).

- [`archive\CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L5204)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_NEON()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L696)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c8150c777608f132).

- [`archive\CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L5209)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_PageGB()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L691)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7c7518aadd760ace).

- [`archive\CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L5235)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L685)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9da3ab7cee06be3a).

- [`archive\CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L5240)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L686)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4af4cf51e493b35e).

- [`archive\CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L5245)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSE41()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ffccfa8f4b710e81).

- [`archive\CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L5250)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SSSE3()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L687)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bb2ed2a38975b3de).

- [`archive\CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L5255)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_VAES_AVX2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L683)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8010c6263cdb9338).

- [`archive\z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3829)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_BranchConvSt_X86_Dec(data := input_data; size := input_size; pc := input_pc; state := input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ff151bc923abdc1f).

- [`archive\z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3722)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM64_Dec(data := input_data; size := input_size; pc := input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0c9ce546919d813e).

- [`archive\z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3736)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARMT_Dec(data := input_data; size := input_size; pc := input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_35bfc5d3cd7c5b31).

- [`archive\z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3750)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_ARM_Dec(data := input_data; size := input_size; pc := input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_eef83e40d737c30b).

- [`archive\z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3764)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_IA64_Dec(data := input_data; size := input_size; pc := input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_83b03597fad83491).

- [`archive\z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3778)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_PPC_Dec(data := input_data; size := input_size; pc := input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_18ed28288f3866e2).

- [`archive\z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3792)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_RISCV_Dec(data := input_data; size := input_size; pc := input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_dc33850622dff097).

- [`archive\z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3806)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_BranchConv_SPARC_Dec(data := input_data; size := input_size; pc := input_pc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Bra.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bra.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_faec3c867d44ea03).

- [`archive\z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L3457)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_LargePage_Set(flags := input_flags; pageSize := input_pageSize; threshold := input_threshold)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Alloc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Alloc.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c062609fa27ee2a7).

- [`archive\z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L5038)

  SwapBytes.h — фильтр преобразования байтового обмена 2023-04-02 : Игорь Павлов: Public Domain

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_SwapBytes2(data := input_data; numItems := input_numItems)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SwapBytes.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L1) · [SwapBytes.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_af4a9199a63fb5ff).

- [`archive\z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L5145)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_SwapBytes4(data := input_data; numItems := input_numItems)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [SwapBytes.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5458b0869ad0b376).

- [`archive\z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L5320)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_SwapBytesPrepare()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [SwapBytes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/SwapBytes.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5a9b04cfcbe9285d).

- [`archive\z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L3610)

  MY_HWCAP_CHECK_FUNC (SHA3)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_sysctlbyname_Get(name := input_name; buf := input_buf; bufSize := input_bufSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [CpuArch.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L942) · [CpuArch.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L713)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_19e9ddf857a22d2f).

- [`archive\z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L3622)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_sysctlbyname_Get_UInt32(name := input_name; val := input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [CpuArch.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3108367a2ce8d9cc).

- [`archive\z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L3484)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_x86_cpuid(a := input_a; function := input_function)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [CpuArch.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L671)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_63c63ab0931369dd).

- [`archive\z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L5287)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_x86_cpuid_GetMaxFunc()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L672)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ca4d8666c20ba872).

### Ключи и блочное шифрование

| Аргументы | Назначение и использование |
| --- | --- |
| `ivAes`, `aes`, `iv`, `key`, `keySize` | Состояние AES, начальный вектор и ключ. keySize измеряется в байтах и допускает 16, 24 или 32; iv содержит 16 байтов. |
| `data`, `numBlocks` | AES изменяет `data` на месте; `numBlocks` — число 16-байтовых блоков. |

- [`archive\AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L5050)

  ivAes - 16-байтовый pointer на iv+keyMode+roundKeys последовательность: UInt32[AES_NUM_IVMRK_WORDS]

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AesCbc_Init(ivAes := input_ivAes; iv := input_iv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Aes.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L27) · [Aes.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2676b74105034e19).

- [`archive\AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L5120)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AesCtr_Code(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Aes.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_20946b57b8db9665).

- [`archive\AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L5127)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AesCtr_Code_HW(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Aes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_05da4b3a9aca36f0).

- [`archive\AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L5134)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AesCtr_Code_HW_256(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Aes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a0c674a8a37988a6).

- [`archive\AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L5264)

  Вызовите AesGenTables один раз перед другими function AES.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AesGenTables()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [Aes.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L13) · [Aes.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fc7b57454c26dcce).

- [`archive\Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L5064)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Aes_SetKey_Dec(aes := input_aes; key := input_key; keySize := input_keySize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Aes.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7892b6e326a9b602).

### Параметры кодека и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `cctx`, `zcs`, `dctx`, `zds` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `pledgedSrcSize`, `maxCompressionLevel`, `maxWindowSize`, `compressionLevel` | Ожидаемый размер входа, предел окна или уровень сжатия. Эти параметры задают работу контекста и расчёт требуемой памяти. |
| `result`, `err`, `functionResult`, `code` | Результат, проверяемый на ошибку, или код для получения диагностического текста. |

- [`archive\sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L2320)

  То же, что и LZ4_compress_fast(), использует для своего состояния внешне выделенное пространство memory. Используйте LZ4_sizeofState(), чтобы узнать, сколько memory необходимо выделить, и выделяйте ее на границах 8-byte (обычно используя `malloc()`). Затем предоставьте этот buffer как `void* state` для function сжатия.

  **Форма вызова:**

  ```lm2
  archive\lz4\sizeofState()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [lz4.h:246](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L246) · [lz4.h:252](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_a3e61d7d0c1b5b30).

- [`archive\sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2328)

  То же, что и LZ4_compress_HC(), но использование выделенного извне сегмента memory для `state`. `state` size обеспечивается LZ4_sizeofStateHC(). Сегмент memory должен быть выровнен по границам byte 8 (что обычный malloc() должен делать правильно).

  **Форма вызова:**

  ```lm2
  archive\lz4\sizeofStateHC()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [lz4hc.h:77](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L77) · [lz4hc.h:82](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_1622b4c3fd922208).

- [`archive\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2334)

  < номер версии библиотеки; полезно проверить версию dll; требуется версия 1.3.0+

  **Форма вызова:**

  ```lm2
  archive\lz4\versionNumber()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [lz4.c:774](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L774) · [lz4.h:146](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f872f19f87a72ee1).

- [`archive\versionString`](../../docs/core_catalog/bindings/archive.lm2#L2303)

  < string версии библиотеки; полезно проверить версию dll; требуется версия 1.7.5+

  **Форма вызова:**

  ```lm2
  archive\lz4\versionString()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [lz4.h:147](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L147) · [lz4.h:147](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_0e8e0a9aaf11a490).

- [`archive\XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L2811)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzFlags_GetCheckSize(f := input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_35830e5254859224).

- [`archive\CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L12469)

  Общий размер входных данных, подлежащих сжатию в один frame. Значение будет записано в заголовке frame, если только использование ZSTD_c_contentSizeFlag явно не запрещено. Это значение также будет контролироваться в конце frame и вызывать ошибку, если оно не будет соблюдено.

  **Результат:** : 0 или error code (который можно проверить с помощью ZSTD_isError()).
  Примечание. 1 : pledgedSrcSize==0  на самом деле означает ноль, то есть пустой frame.
  Чтобы обозначить "unknown content size", передайте константу ZSTD_CONTENTSIZE_UNKNOWN.
  ZSTD_CONTENTSIZE_UNKNOWN  — значение по умолчанию для любого нового frame.
  Примечание. 2 : pledgedSrcSize  действителен только один раз для следующего frame.
  Он удаляется в конце frame и заменяется на ZSTD_CONTENTSIZE_UNKNOWN.
  Примечание 3: всякий раз, когда все входные данные предоставляются и используются в одном раунде, например, с помощью ZSTD_compress2() или немедленного вызова ZSTD_compressStream2(,,,ZSTD_e_end),
  , вместо этого это значение автоматически переопределяется srcSize.

  **Форма вызова:**

  ```lm2
  archive\zstd\CCtx_setPledgedSrcSize(cctx := input_cctx; pledgedSrcSize := input_pledgedSrcSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:597](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L597) · [zstd.h:612](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L612)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e32c63bc2283ddaf).

- [`archive\CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L13325)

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

  Источник: [zstd.h:859](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L859) · [zstd.h:872](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L872)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4ae0e367a636eb2e).

- [`archive\CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L13331)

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

  Источник: [zstd.h:873](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873) · [zstd.h:873](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_1ba8316f8ac7e521).

- [`archive\DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L13337)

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

  Источник: [zstd.h:983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983) · [zstd.h:983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4d8d9157edf28331).

- [`archive\DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L13344)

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

  Источник: [zstd.h:984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984) · [zstd.h:984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_c144a9956e42118b).

- [`archive\estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L11519)

  ZSTD_estimate*() : эти function позволяют оценить использование memory будущим {D,C}Ctx до его создания. Это полезно в сочетании с ZSTD_initStatic(), что позволяет использовать статический buffer для состояния ZSTD_CCtx*.

  **Форма вызова:**

  ```lm2
  archive\zstd\estimateCCtxSize(maxCompressionLevel := input_maxCompressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1826) · [zstd.h:1853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1853)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_71d2b336e05d254d).

- [`archive\estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L11528)

  ZSTD_estimateCStreamSize() предоставит достаточно большой бюджет memory для потокового сжатия с использованием любого уровня сжатия вплоть до указанного максимального. Он также будет считать размер src произвольным "large", что является наихудшим сценарием. Если известно, что srcSize всегда мал, ZSTD_estimateCStreamSize_usingCParams() может обеспечить более точную оценку. ZSTD_estimateCStreamSize_usingCParams() можно использовать в тандеме с ZSTD_getCParams() для создания cParams из compressionLevel. ZSTD_estimateCStreamSize_usingCCtxParams()  можно использовать в тандеме с ZSTD_CCtxParams_setParameter(). Поддерживается только однопоточное сжатие. Эта function вернет error code, если ZSTD_c_nbWorkers >= 1. Примечание. Оценка размера CStream верна только для однопоточного сжатия. ZSTD_estimateCStreamSize_usingCCtxParams() вернет error code, если ZSTD_c_nbWorkers >= 1. Примечание. function 2 : ZSTD_estimateCStreamSize*  в настоящее время несовместимы с производителем последовательностей на уровне блоков API. Оценки размера предполагают, что внешний производитель последовательности не зарегистрирован.

  **Форма вызова:**

  ```lm2
  archive\zstd\estimateCStreamSize(maxCompressionLevel := input_maxCompressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1858](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1858) · [zstd.h:1878](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1878)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_54b1dee9d87ca3d2).

- [`archive\estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L13349)

  **Форма вызова:**

  ```lm2
  archive\zstd\estimateDCtxSize()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [zstd.h:1856](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1856)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4593046add561c9c).

- [`archive\estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L13530)

  **Форма вызова:**

  ```lm2
  archive\zstd\estimateDStreamSize(maxWindowSize := input_maxWindowSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1881](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1881)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b12d9dc9727f1800).

- [`archive\getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L13521)

  преобразовать результат в error code, который можно сравнить со списком перечисления ошибок

  **Форма вызова:**

  ```lm2
  archive\zstd\getErrorCode(functionResult := input_functionResult)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:282](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282) · [zstd.h:282](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_76814638b8f45501).

- [`archive\getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L13549)

  < предоставляет читаемую string из результата function

  **Форма вызова:**

  ```lm2
  archive\zstd\getErrorName(result := input_result)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283) · [zstd.h:283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_44bbfeb8d8ce01cb).

- [`archive\getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L11289)

  < То же, что ZSTD_getErrorName, но с использованием argument перечисления `ZSTD_ErrorCode`.

  **Форма вызова:**

  ```lm2
  archive\zstd\getErrorString(code := input_code)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd_errors.h:100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100) · [zstd_errors.h:100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_58f634ae736cf2c3).

- [`archive\initCStream_srcSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e78c155bac5860e5)

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  Источник: [zstd.h:2714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2714)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e78c155bac5860e5).

- [`archive\isError`](../../docs/core_catalog/bindings/archive.lm2#L13560)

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

  Источник: [zstd.h:276](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L276) · [zstd.h:281](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9dd75f33780541a0).

- [`archive\sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L11404)

  ZSTD_sizeof_*() : требуется версия 1.4.0+. Эти function определяют использование memory _current_ для выбранного object. Обратите внимание, что использование объектной memory может меняться (увеличиваться или уменьшаться) с течением времени.

  **Форма вызова:**

  ```lm2
  archive\zstd\sizeof_CCtx(cctx := input_cctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1303) · [zstd.h:1306](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1306)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_94accdbfaea32920).

- [`archive\sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L11451)

  **Форма вызова:**

  ```lm2
  archive\zstd\sizeof_CStream(zcs := input_zcs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1308](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1308)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_ca2a92c5df8c382a).

- [`archive\sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L11461)

  **Форма вызова:**

  ```lm2
  archive\zstd\sizeof_DCtx(dctx := input_dctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1307](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1307)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0831aef15fc5b10a).

- [`archive\sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L11493)

  **Форма вызова:**

  ```lm2
  archive\zstd\sizeof_DStream(zds := input_zds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1309](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1309)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_df7c54bc0fbf57d6).

- [`archive\zstd\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L13358)

  Возвращает версию библиотеки времени выполнения, значение (MAJOR*100*100 + MINOR*100 + RELEASE).

  **Пример LMX:**

  ```lm2
  archive\zstd\versionNumber()
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 10600. Пример не запускался (NOT_RUN).

  Источник: [zstd.h:117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L117) · [zstd.h:119](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4ff949c990ba23b6).

- [`archive\zstd\versionString`](../../docs/core_catalog/bindings/archive.lm2#L13239)

  Вернуть версию библиотеки времени выполнения, например "1.4.5". Требуется версия 1.3.0+.

  **Форма вызова:**

  ```lm2
  archive\zstd\versionString()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [zstd.h:126](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L126) · [zstd.h:128](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fb3d37ab8d5de945).

- [`archive\zError`](../../docs/core_catalog/bindings/archive.lm2#L6872)

  **Форма вызова:**

  ```lm2
  archive\miniz\zError(err := input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz.h:591](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L591)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_60cab15d4f2f811e).

- [`archive\mz_error`](../../docs/core_catalog/bindings/archive.lm2#L6867)

  Возвращает строковое описание указанного error code или NULL, если error code недействителен.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_error(err := input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz.h:447](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L447) · [miniz.h:448](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L448)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_4b26e7e3cf4f523a).

- [`archive\mz_version`](../../docs/core_catalog/bindings/archive.lm2#L8341)

  Возвращает string версии miniz.c.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_version()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [miniz.h:351](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L351) · [miniz.h:352](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_52afddc21123888e).

- [`archive\zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L11096)

  основные function

  **Форма вызова:**

  ```lm2
  archive\zlib\zlibVersion()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [zlib.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L222) · [zlib.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_c55900f765c0a145).

- [`archive\zlib\zError`](../../docs/core_catalog/bindings/archive.lm2#L10192)

  недокументированные function (не являются частью zlib API)

  **Форма вызова:**

  ```lm2
  archive\zlib\zError(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zutil.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zutil.c#L136) · [zlib.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2043)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_8b91dc377e55149b).

<a id="example-capi_4ff949c990ba23b6"></a>
#### Пример: `archive\zstd\versionNumber`

Чтение точного номера версии Zstandard.

```lm2
Examples:
    usage:
        return: unsigned
        run:
            return: archive\zstd\versionNumber()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_archives_zstd\Examples\usage\run()
```

Проверка ожидает нативный результат: `10600`.

[Пример LMX](../../docs/core_catalog/bindings/archives_zstd.help.lm2#L44) · [Проверка LMX](../../docs/core_catalog/bindings/archives_zstd.help.lm2#L56)

Статус исполнения проверок: `NOT_RUN`.

### Состояние потока и алгоритмические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `zcs`, `cctx`, `dctx`, `zds`, `streamPtr`, `streamHCPtr`, `h` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `size`, `workspace`, `workspaceSize`, `alloc`, `buffer`, `stateBuffer` | Память, её ёмкость и выбранный аллокатор. Workspace предоставляют на всё время использования размещённого в нём состояния. |
| `file`, `size`, `buf`, `filename`, `offset`, `origin`, `fd`, `len` | Файловый поток, байтовый буфер и его длина; offset/origin выбирают позицию, filename или fd — источник. |
| `lenLimit`, `curMatch`, `pos`, `son`, `distances`, `maxLen`, `numItems`, `subValue` | Состояние поиска повторов: предел длины, текущая позиция и кандидат совпадения; distances принимает найденные длины и расстояния. |

- [`archive\Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L5364)

  Delta.h — Дельта-конвертер 2023-03-03 : Игорь Павлов: Общественное достояние

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Delta_Init(state := input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Delta.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.c#L1) · [Delta.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L1)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a5ff9fe9acfe68f4).

- [`archive\GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L3417)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\GetMatchesSpec1(lenLimit := input_lenLimit; curMatch := input_curMatch; pos := input_pos; buffer := input_buffer; son := input_son; _cyclicBufferPos := input__cyclicBufferPos; _cyclicBufferSize := input__cyclicBufferSize; _cutValue := input__cutValue; distances := input_distances; maxLen := input_maxLen)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L117)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_76e59a883c275a6a).

- [`archive\HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L6029)

  #pragma message(" ==== _GNU_SOURCE set") нам нужен _GNU_SOURCE для cpu_set_t, если мы компилируем для MUSL

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\HandlePtr_Close(h := input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Threads.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L21) · [Threads.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Threads.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_231a075e47eb45ea).

- [`archive\HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L5157)

  Sort.h — function сортировки: Игорь Павлов: Public Domain

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\HeapSort(p := input_p; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sort.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L1) · [Sort.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sort.h#L11)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c92c38cdfc7401b4).

- [`archive\initStream`](../../docs/core_catalog/bindings/archive.lm2#L1421)

  v1.9.0+ structure LZ4_stream_t должна быть инициализирована хотя бы один раз. Это делается автоматически при вызове LZ4_createStream(), но не тогда, когда structure просто объявлена в stack (например).

  **Форма вызова:**

  ```lm2
  archive\lz4\initStream(stateBuffer := input_stateBuffer; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4.h:752](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L752) · [lz4.h:766](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L766)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4d134e20d5a29623).

- [`archive\initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L1408)

  v1.9.0+ Требуется перед первым использованием статически выделенного LZ4_streamHC_t. До версии 1.9.0: вместо этого используйте LZ4_resetStreamHC().

  **Форма вызова:**

  ```lm2
  archive\lz4\initStreamHC(buffer := input_buffer; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4hc.h:281](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L281) · [lz4hc.h:285](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2ca520f16aa82984).

- [`archive\resetStream`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4a91aca907d594e4)

  устаревший (v1.11.0) LZ4_resetStream(s) заменяется на LZ4_initStream(s, sizeof(*s)) : поведение такое же, @s может содержать мусор. Чтобы запустить новый stream в уже инициализированном состоянии, LZ4_resetStream_fast(s) работает быстрее.

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  Источник: [lz4.c:1692](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1692) · [lz4.h:859](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L859)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4a91aca907d594e4).

- [`archive\resetStreamHC`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_61605422b5ff3e24)

  устаревший (v1.11.0) LZ4_resetStreamHC(s, уровень) заменяется на: LZ4_initStreamHC(s, sizeof(*s)); LZ4_resetStreamHC_fast(s, уровень); То же поведение: @s может содержать мусор и инициализируется как состояние sizeof(LZ4_streamHC_t) byte. Чтобы запустить новый stream в уже инициализированном состоянии, можно использовать только LZ4_resetStreamHC_fast(s, level).

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  Источник: [lz4hc.c:1697](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1697) · [lz4hc.h:297](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_61605422b5ff3e24).

- [`archive\resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L1925)

  Эти function сжимают данные последовательными блоками любого размера, используя предыдущие блоки в качестве словаря, чтобы улучшить степень сжатия. Одним из ключевых предположений является то, что предыдущие блоки (вплоть до 64 KB) ) остаются доступными для чтения при сжатии следующих блоков. Существует исключение для ring buffer, которые могут быть меньше, чем 64 KB. . Сценарий ring buffer автоматически обнаруживается и обрабатывается в LZ4_compress_HC_continue().

  **Форма вызова:**

  ```lm2
  archive\lz4\resetStreamHC_fast(streamHCPtr := input_streamHCPtr; compressionLevel := input_compressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4hc.h:115](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L115) · [lz4hc.h:160](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_d6d68f9b9b0081ca).

- [`archive\resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L2495)

  v1.9.0+ Используйте это, чтобы подготовить LZ4_stream_t для новой цепочки зависимых блоков (например, LZ4_compress_fast_continue()).

  **Форма вызова:**

  ```lm2
  archive\lz4\resetStream_fast(streamPtr := input_streamPtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lz4.h:345](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L345) · [lz4.h:367](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_c044169c122a1ba6).

- [`archive\LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L5303)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LoadSecurityDlls()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [DllSecur.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0c8db74485af222b).

- [`archive\LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L5308)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzFindPrepare()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [LzFind.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_83e70464d4cc3ad9).

- [`archive\MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5663)

  только для части горы

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Construct(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L100) · [LzFindMt.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2decd468b05e047f).

- [`archive\MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L4295)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_Destruct(p := input_p; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L102)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f85d5c0243dc442b).

- [`archive\MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L5654)

  вызовите MatchFinderMt_InitMt() перед IMatchFinder::Init()

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_InitMt(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L108) · [LzFindMt.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_653465804516f13d).

- [`archive\MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L5668)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinderMt_ReleaseStream(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFindMt.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFindMt.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3f477c10165e161d).

- [`archive\MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5617)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_Construct(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9386629ab08056eb).

- [`archive\MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L5348)

  void MatchFinder_Init(CMatchFinder *p);

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L147) · [LzFind.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c4a4fe4a12ab3a91).

- [`archive\MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L5622)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_4(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7c5847136ffb4713).

- [`archive\MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L5609)

  #define Inline_MatchFinder_IsFinishedOK(p) \ ((p)->streamEndWasReached \ && (p)->streamPos == (p)->pos \ && (!(p)->directInput || (p)->directInputRem == 0))

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_NeedMove(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L60) · [LzFind.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5101770240f841b1).

- [`archive\MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L3444)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_Normalize3(subValue := input_subValue; items := input_items; numItems := input_numItems)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L103)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_04364e121ba41e3d).

- [`archive\MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L5643)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_ReadIfRequired(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_89f4e0a903af3406).

- [`archive\My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L5270)

  DllSecur.h -- DLL загрузка для безопасности 2023-03-03 : Игорь Павлов : Public Domain

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\My_SetDefaultDllDirectories()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [DllSecur.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L1) · [DllSecur.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/DllSecur.h#L13)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e9065355e35f6e3e).

- [`archive\Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5791)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7_Construct(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4ad7b33260f1f11d).

- [`archive\Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L4501)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7_Init(p := input_p; maxOrder := input_maxOrder)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_463e36d7276ad98c).

- [`archive\Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L4515)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7_MakeEscFreq(p := input_p; numMasked := input_numMasked; scale := input_scale)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L135)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_268116de36e5df14).

- [`archive\Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L5796)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update1(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L119)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9a420dc2b9529c3e).

- [`archive\Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L5801)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update1_0(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L120)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_67008ba256df9164).

- [`archive\Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L5808)

  void Ppmd7_UpdateBin(CPpmd7 *p) { unsigned freq = p->FoundState->Freq; p->FoundState->Freq = (Byte)(freq + (freq < 128)); p->PrevSuccess = 1; p->RunLength++; Ppmd7_NextContext(p); }

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7_Update2(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Ppmd7.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.c#L1005) · [Ppmd7.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L121)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f4cfc7d0816c0c7f).

- [`archive\XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L4850)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzCheck_Final(p := input_p; digest := input_digest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_87cb8e97d322f752).

- [`archive\XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L4861)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzCheck_Init(p := input_p; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_722b45497f850207).

- [`archive\XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L4838)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzCheck_Update(p := input_p; data := input_data; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L96)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_49f8f083c267fd22).

- [`archive\XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L5979)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzStatInfo_Clear(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_50f69c9e8bc1bf20).

- [`archive\Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5988)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xz_Construct(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fcdd9923d1554325).

- [`archive\Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L4885)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xz_ParseHeader(p := input_p; buf := input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_204286e8e6b2c457).

- [`archive\Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L4873)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xz_ReadHeader(p := input_p; inStream := input_inStream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_208413b13a59d0cf).

- [`archive\Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L3515)

  Xz.h - Интерфейс Xz Игорь Павлов : Общественное достояние

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xz_ReadVarInt(p := input_p; maxSize := input_maxSize; value := input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L1) · [Xz.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ee478932fdf30738).

- [`archive\Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L5025)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xz_StateCoder_Bc_SetFromMethod_Func(p := input_p; id := input_id; func := input_func; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_fc3533fc3bb7331a).

- [`archive\Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L3849)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xz_WriteVarInt(buf := input_buf; v := input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_e35c24a860241f74).

- [`archive\Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6018)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xzs_Construct(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5abc4ae0f7388288).

- [`archive\Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L4998)

  Xzs_ReadBackward() необходимо вызывать для пустого object CXzs. Xzs_ReadBackward() может возвращать непустой object с (p->num != 0) даже в случае ошибки.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xzs_ReadBackward(p := input_p; inStream := input_inStream; startOffset := input_startOffset; progress := input_progress; alloc := input_alloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Xz.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L143) · [Xz.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3d5563a82d6a5a9c).

- [`archive\CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L12253)

  Существуют 2 различные вещи, которые можно сбросить независимо или совместно: - Сеанс: прекратит сжатие текущего frame и подготовит CCtx к запуску нового. Полезно после ошибки или для прерывания текущего сжатия. Любые внутренние данные, которые еще не очищены, удаляются. С nbWorkers >= 1, it ожидает завершения уже начатых заданий. parameter сжатия и словарь остаются неизменными. Они будут использоваться для сжатия следующего frame. Сброс сеанса никогда не дает сбоя. - parameter: изменяет все parameter обратно на "default". При этом также удаляются любые ссылки на любой словарь или внешний производитель последовательностей. parameter можно изменять только между сеансами 2 (т. е. в настоящее время сжатие не происходит), в противном случае сброс не удастся, и function вернет значение ошибки (которое можно проверить с помощью ZSTD_isError()) - Оба: аналогично сбросу сеанса с последующим сбросом parameter.

  **Форма вызова:**

  ```lm2
  archive\zstd\CCtx_reset(cctx := input_cctx; reset := input_reset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:620](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L620) · [zstd.h:635](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L635)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_d7bc88eb5f8d7f87).

- [`archive\DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L12829)

  Верните DCtx в чистое состояние. Сессия и parameter могут быть сброшены вместе или по отдельности. ZSTD_reset_parameters можно использовать только в том случае, если ни один frame не распаковывается; в противном случае возвращается ZSTD_error_stage_wrong без сброса parameter. ZSTD_reset_session_and_parameters также удаляет любой активный frame. Успешный сброс parameter отбрасывает любой ссылочный префикс или словарь. См. ZSTD_DCtx_refPrefix(), чтобы узнать о влиянии сброса только сеанса на префикс.

  **Результат:** : 0 или error code, который можно проверить с помощью ZSTD_isError().

  **Форма вызова:**

  ```lm2
  archive\zstd\DCtx_reset(dctx := input_dctx; reset := input_reset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L714) · [zstd.h:724](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L724)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_49eb19328ba53014).

- [`archive\defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L13248)

  < уровень сжатия по умолчанию, указанный ZSTD_CLEVEL_DEFAULT, требует v1.5.0+

  **Форма вызова:**

  ```lm2
  archive\zstd\defaultCLevel()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [zstd.h:286](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286) · [zstd.h:286](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_dfaf2482220625de).

- [`archive\endStream`](../../docs/core_catalog/bindings/archive.lm2#L12788)

  Эквивалент ZSTD_compressStream2(zcs, выход, &emptyInput, ZSTD_e_end).

  **Форма вызова:**

  ```lm2
  archive\zstd\endStream(zcs := input_zcs; output := input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:902](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L902) · [zstd.h:903](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L903)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fe1d50c3f54854fe).

- [`archive\flushStream`](../../docs/core_catalog/bindings/archive.lm2#L12795)

  Эквивалент ZSTD_compressStream2(zcs, выход, &emptyInput, ZSTD_e_flush).

  **Форма вызова:**

  ```lm2
  archive\zstd\flushStream(zcs := input_zcs; output := input_output)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:900](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L900) · [zstd.h:901](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L901)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_0edae9e26573f9c2).

- [`archive\initCStream`](../../docs/core_catalog/bindings/archive.lm2#L12775)

  Эквивалентно:

  **Форма вызова:**

  ```lm2
  archive\zstd\initCStream(zcs := input_zcs; compressionLevel := input_compressionLevel)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L882) · [zstd.h:892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L892)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_fe3cad5a76fe302e).

- [`archive\initCStream_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_36ff9e540b219002)

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  Источник: [zstd.h:2750](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2750)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_36ff9e540b219002).

- [`archive\initDStream`](../../docs/core_catalog/bindings/archive.lm2#L13482)

  Инициализируйте/сбросьте состояние DStream для новой операции распаковки. Вызов перед новой операцией декомпрессии с использованием того же DStream.

  **Форма вызова:**

  ```lm2
  archive\zstd\initDStream(zds := input_zds)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:946](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L946) · [zstd.h:954](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4b578587d85d89db).

- [`archive\initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L11910)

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

  **Форма вызова:**

  ```lm2
  archive\zstd\initStaticCCtx(workspace := input_workspace; workspaceSize := input_workspaceSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1895](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1895) · [zstd.h:1919](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1919)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b674299c1eca324c).

- [`archive\initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L11922)

  < то же, что ZSTD_initStaticCCtx()

  **Форма вызова:**

  ```lm2
  archive\zstd\initStaticCStream(workspace := input_workspace; workspaceSize := input_workspaceSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1920](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920) · [zstd.h:1920](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_bcd3b262c5c0ff73).

- [`archive\initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L11933)

  **Форма вызова:**

  ```lm2
  archive\zstd\initStaticDCtx(workspace := input_workspace; workspaceSize := input_workspaceSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1922](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1922)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_eb12b2fe87c7e12e).

- [`archive\initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L11945)

  < то же, что ZSTD_initStaticDCtx()

  **Форма вызова:**

  ```lm2
  archive\zstd\initStaticDStream(workspace := input_workspace; workspaceSize := input_workspaceSize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:1923](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923) · [zstd.h:1923](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_956e2742c7fd5dd6).

- [`archive\isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L13257)

  Возвращает 1, если библиотека собрана с использованием стандартных flag компиляции и участвует в гарантиях детерминизма с другими сборками той же версии. Если эта function возвращает 0, это означает, что библиотека была скомпилирована с нестандартными flag компиляции, которые изменяют выходные данные компрессора. В основном это используется для набора тестов детерминизма Zstd, который запускается только тогда, когда эта function возвращает 1.

  **Форма вызова:**

  ```lm2
  archive\zstd\isDeterministicBuild()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [zstd.h:3226](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3226) · [zstd.h:3236](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3236)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b631dccf97cf6f6a).

- [`archive\maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L13263)

  < максимально доступный уровень сжатия

  **Форма вызова:**

  ```lm2
  archive\zstd\maxCLevel()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [zstd.h:285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285) · [zstd.h:285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4e215c2c331de2c6).

- [`archive\minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L13269)

  < минимально допустимый уровень отрицательного сжатия, требуется v1.4.0+

  **Форма вызова:**

  ```lm2
  archive\zstd\minCLevel()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [zstd.h:284](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284) · [zstd.h:284](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_97ca6b7d954da259).

- [`archive\nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L13429)

  **Форма вызова:**

  ```lm2
  archive\zstd\nextInputType(dctx := input_dctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:3222](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3222)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_43befd72b02b80f0).

- [`archive\resetCStream`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_29cc3122c194a213)

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  Источник: [zstd.h:2806](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2806)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_29cc3122c194a213).

- [`archive\resetDStream`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8a854b1a8d75c682)

  **Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  Источник: [zstd.h:2874](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2874)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_8a854b1a8d75c682).

- [`archive\toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L13380)

  Сообщите, сколько byte готовы к немедленному сбросу. Полезно для многопоточных сценариев (nbWorkers >= 1). Проверьте самое старое активное задание, определенное как самое старое задание, еще не полностью очищенное, и проверьте его output buffer.

  **Результат:** : объем данных, хранящихся в самом старом задании и готовых к немедленной очистке.
  если @return == 0, это означает либо:
  + нет активного задания (можно проверить с помощью ZSTD_frameProgression()), или + самое старое задание все еще активно сжимает данные, но все, что оно создало, также было сброшено, поэтому скорость очистки ограничена скоростью производства самого старого задания, независимо от скорости параллельных (и более новых) заданий.

  **Форма вызова:**

  ```lm2
  archive\zstd\toFlushNow(cctx := input_cctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zstd.h:2826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2826) · [zstd.h:2839](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2839)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4838977939ca9de9).

- [`archive\call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L9078)

  #define ZSEEK64(filefunc,filestream,pos,mode) ((*((filefunc).zseek64_file)) ((filefunc).opaque,filestream,pos,mode))

  **Форма вызова:**

  ```lm2
  archive\minizip\call_zopen64(pfilefunc := input_pfilefunc; filename := input_filename; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ioapi.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.c#L18) · [ioapi.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_543c76eec78cad8d).

- [`archive\call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L9062)

  **Форма вызова:**

  ```lm2
  archive\minizip\call_zseek64(pfilefunc := input_pfilefunc; filestream := input_filestream; offset := input_offset; origin := input_origin)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ioapi.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L170)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_ec8ac7575e83e714).

- [`archive\call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L9090)

  **Форма вызова:**

  ```lm2
  archive\minizip\call_ztell64(pfilefunc := input_pfilefunc; filestream := input_filestream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ioapi.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/xlsxio_minizip.ru.md#method-capi_1b1f2f90001348d1).

- [`archive\gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L10383)

  Свяжите gzFile с file descriptor fd. file descriptor получаются из таких вызовов, как open, dup, creat, pipe или fileno (если файл ранее был открыт с помощью fopen). parameter режима такой же, как в gzopen. 'e' в режиме установит flag fd для закрытия файла при вызове execve(). 'N' в режиме установит flag неблокировки fd.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzbuffer(file := input_file; size := input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L326) · [zlib.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a1e00c410ab43255).

- [`archive\gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L9943)

  Возвращайте true (1), если индикатор конца файла был установлен во время чтения, и false (0) в противном случае. Обратите внимание, что индикатор конца файла устанавливается только в том случае, если чтение пыталось пройти за конец ввода, но не удалось. Следовательно, как и feof(), gzeof() может возвращать false, даже если больше нет данных для чтения, в случае, если последний запрос на чтение был для точного количества byte, оставшихся во входном файле. Это произойдет, если размер входного файла точно кратен размеру buffer.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzdirect(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzread.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L683) · [zlib.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1721)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_0a6af755a632c4c0).

- [`archive\gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L10950)

  ZEXTERN gzFile ZEXPORT gzopen(const char *path, const char *mode);

  **Форма вызова:**

  ```lm2
  archive\zlib\gzdopen(fd := input_fd; mode := input_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L302) · [zlib.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1360)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_9a76d5faa4712f98).

- [`archive\gzfread`](../../docs/core_catalog/bindings/archive.lm2#L10520)

  Чтение и распаковка до len несжатых byte из файла в buf. Если входной файл не в format gzip, gzread копирует заданное количество byte в buffer непосредственно из файла.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzfread(buf := input_buf; size := input_size; nitems := input_nitems; file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzread.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L473) · [zlib.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_9098d5c5caac5b42).

- [`archive\gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L10539)

  Сжать и записать несжатые byte len в buf в файл. gzwrite возвращает количество записанных несжатых byte или 0 в случае ошибки или если len равен 0. Если место назначения записи неблокирующее, то gzwrite() может вернуть количество записанных byte, отличное от 0 и меньшее len.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzfwrite(buf := input_buf; size := input_size; nitems := input_nitems; file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzwrite.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L294) · [zlib.h:1527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1527)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a868d4771011d947).

- [`archive\gzgets`](../../docs/core_catalog/bindings/archive.lm2#L10351)

  Сжать и записать в файл заданную string s с null terminator, исключая null terminator.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzgets(file := input_file; buf := input_buf; len := input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzread.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L617) · [zlib.h:1583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1583)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_286f3946baacb07a).

- [`archive\gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L9903)

  -- см. zlib.h --

  **Форма вызова:**

  ```lm2
  archive\zlib\gzoffset(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L493) · [zlib.h:2029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2029)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_823ffe2616e2fc21).

- [`archive\gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L9887)

  -- см. zlib.h --

  **Форма вызова:**

  ```lm2
  archive\zlib\gzoffset64(arg1 := input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L472) · [zlib.h:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1992)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_18ac386cd974b6da).

- [`archive\gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L9968)

  ZEXTERN z_off_t ZEXPORT gzseek (файл gzFile, offset z_off_t, откуда int);

  **Форма вызова:**

  ```lm2
  archive\zlib\gzrewind(file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzlib.c:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzlib.c#L350) · [zlib.h:1669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_39d5fe2fcc1c1a22).

- [`archive\gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L10937)

  Прочитайте и распакуйте один byte из файла. gzgetc возвращает этот byte или -1 в случае конца файла или ошибки. Если какие-то данные были прочитаны до ошибки, то эти данные возвращаются до тех пор, пока не будут исчерпаны, после чего следующий вызов вернет -1, чтобы сигнализировать об ошибке.

  **Форма вызова:**

  ```lm2
  archive\zlib\gzungetc(c := input_c; file := input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzread.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzread.c#L550) · [zlib.h:1621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1621)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_4ae43767855c2781).

- [`archive\gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L10223)

  -- см. zlib.h --

  **Форма вызова:**

  ```lm2
  archive\zlib\gzvprintf(file := input_file; format := input_format; va := input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [gzwrite.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L419) · [zlib.h:2058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2058)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a065b82e35cc92ed).

- [`archive\zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L11115)

  Вся memory, выделенная inflateBackInit(), освобождается.

  **Форма вызова:**

  ```lm2
  archive\zlib\zlibCompileFlags()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [zlib.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1213) · [zlib.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_348355c35ddef6e6).

- [`archive\MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L5627)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_HighHash(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L145)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a85fa87d89593bbb).

- [`archive\MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L5632)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MatchFinder_Init_LowHash(p := input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [LzFind.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c4d3981d8c654952).

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
