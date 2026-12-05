# Буферы и служебные операции

Буферы и служебные операции — библиотеки LZ4, LZMA SDK, miniz, MiniZip, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3111) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L13821) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12116) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L1010) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L8374) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |
| MiniZip | [Справка](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L10933) | Чтение и запись ZIP-архивов и поиск записей по имени. |

<a id="purpose-support"></a>
## Буферы и служебные операции

Контексты кодеков, буферы, таблицы поиска и средства параллельной обработки обслуживают основной цикл сжатия. Создание и освобождение должны относиться к одному семейству; сведения о версии и возможностях читаются отдельно.

### Выделение памяти и контексты

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `cctx`, `dctx`, `zcs`, `zds`, `pool`, `streamPtr`, `streamHCPtr` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `size`, `alloc`, `address`, `customMem` | Память, её ёмкость и выбранный аллокатор. Workspace предоставляют на всё время использования размещённого в нём состояния. |
| `func`, `param`, `opaque`, `signaled`, `initCount`, `maxCount`, `numThreads`, `affinity` | Функция потока с пользовательским параметром, начальное состояние события/семафора и параметры размещения потоков. |

- [`archive\AlignOffsetAlloc_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L4894)
- [`archive\AutoResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L3464)
- [`archive\AutoResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L4899)
- [`archive\AutoResetEvent_OptCreate_And_Reset`](../../docs/core_catalog/bindings/archive.lm2#L4904)
- [`archive\BigAlloc`](../../docs/core_catalog/bindings/archive.lm2#L5517)
- [`archive\BigFree`](../../docs/core_catalog/bindings/archive.lm2#L4786)
- [`archive\createStream`](../../docs/core_catalog/bindings/archive.lm2#L1850)
- [`archive\createStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L1860) — Создать или освободить память состояния потокового сжатия LZ4 HC.
- [`archive\freeStream`](../../docs/core_catalog/bindings/archive.lm2#L2084)
- [`archive\freeStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L2074)
- [`archive\ManualResetEvent_Create`](../../docs/core_catalog/bindings/archive.lm2#L3469)
- [`archive\ManualResetEvent_CreateNotSignaled`](../../docs/core_catalog/bindings/archive.lm2#L5029)
- [`archive\MatchFinderMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L3817)
- [`archive\MatchFinderMt_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5471)
- [`archive\MatchFinder_Create`](../../docs/core_catalog/bindings/archive.lm2#L3822)
- [`archive\MatchFinder_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5476)
- [`archive\MatchFinder_Free`](../../docs/core_catalog/bindings/archive.lm2#L3573)
- [`archive\MidAlloc`](../../docs/core_catalog/bindings/archive.lm2#L5522)
- [`archive\MidFree`](../../docs/core_catalog/bindings/archive.lm2#L4791)
- [`archive\MtProgressThunk_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5129)
- [`archive\MyAlloc`](../../docs/core_catalog/bindings/archive.lm2#L5527)
- [`archive\MyFree`](../../docs/core_catalog/bindings/archive.lm2#L4796)
- [`archive\MyRealloc`](../../docs/core_catalog/bindings/archive.lm2#L4302)
- [`archive\Ppmd7_Alloc`](../../docs/core_catalog/bindings/archive.lm2#L3953)
- [`archive\Ppmd7_Free`](../../docs/core_catalog/bindings/archive.lm2#L3578)
- [`archive\Semaphore_Create`](../../docs/core_catalog/bindings/archive.lm2#L3936)
- [`archive\Semaphore_OptCreateInit`](../../docs/core_catalog/bindings/archive.lm2#L3941)
- [`archive\Thread_Create`](../../docs/core_catalog/bindings/archive.lm2#L3525)
- [`archive\Thread_Create_With_Affinity`](../../docs/core_catalog/bindings/archive.lm2#L3483)
- [`archive\Thread_Create_With_CpuSet`](../../docs/core_catalog/bindings/archive.lm2#L3497)
- [`archive\Thread_Create_With_Group`](../../docs/core_catalog/bindings/archive.lm2#L3512)
- [`archive\Xz_Free`](../../docs/core_catalog/bindings/archive.lm2#L3593)
- [`archive\Xzs_Free`](../../docs/core_catalog/bindings/archive.lm2#L3598)
- [`archive\createCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15056)
- [`archive\createCCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15127)
- [`archive\createCStream`](../../docs/core_catalog/bindings/archive.lm2#L15066)
- [`archive\createCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15132)
- [`archive\createDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15071)
- [`archive\createDCtx_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15137)
- [`archive\createDStream`](../../docs/core_catalog/bindings/archive.lm2#L15076)
- [`archive\createDStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15142)
- [`archive\createThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L15490)
- [`archive\freeCCtx`](../../docs/core_catalog/bindings/archive.lm2#L15183)
- [`archive\freeCStream`](../../docs/core_catalog/bindings/archive.lm2#L15367)
- [`archive\freeDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15271)
- [`archive\freeDStream`](../../docs/core_catalog/bindings/archive.lm2#L15421)
- [`archive\freeThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L15357)
- [`archive\miniz_def_alloc_func`](../../docs/core_catalog/bindings/archive.lm2#L9170)
- [`archive\miniz_def_free_func`](../../docs/core_catalog/bindings/archive.lm2#L9585)
- [`archive\miniz_def_realloc_func`](../../docs/core_catalog/bindings/archive.lm2#L8987)
- [`archive\mz_free`](../../docs/core_catalog/bindings/archive.lm2#L9595) — Освободить блок памяти через `MZ_FREE()`.
- [`archive\z7_AlignedAlloc`](../../docs/core_catalog/bindings/archive.lm2#L5532)
- [`archive\z7_AlignedFree`](../../docs/core_catalog/bindings/archive.lm2#L5329)

### Потоки, события и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `cs`, `cctx`, `pool`, `h` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `addend`, `progress`, `inSize`, `outSize`, `res`, `num`, `numGroups`, `startGroup` | Счётчик или сведения о прогрессе: обработанные входные/выходные объёмы, результат и выбранная группа рабочих потоков. |

- [`archive\CriticalSection_Delete`](../../docs/core_catalog/bindings/archive.lm2#L4806)
- [`archive\CriticalSection_Enter`](../../docs/core_catalog/bindings/archive.lm2#L4811)
- [`archive\CriticalSection_Init`](../../docs/core_catalog/bindings/archive.lm2#L4934)
- [`archive\CriticalSection_Leave`](../../docs/core_catalog/bindings/archive.lm2#L4816)
- [`archive\Event_Close`](../../docs/core_catalog/bindings/archive.lm2#L4949)
- [`archive\Event_Reset`](../../docs/core_catalog/bindings/archive.lm2#L4954)
- [`archive\Event_Set`](../../docs/core_catalog/bindings/archive.lm2#L4959)
- [`archive\Event_Wait`](../../docs/core_catalog/bindings/archive.lm2#L4964)
- [`archive\Handle_WaitObject`](../../docs/core_catalog/bindings/archive.lm2#L4643)
- [`archive\InterlockedDecrement`](../../docs/core_catalog/bindings/archive.lm2#L4771)
- [`archive\InterlockedIncrement`](../../docs/core_catalog/bindings/archive.lm2#L4776)
- [`archive\MtCoder_Code`](../../docs/core_catalog/bindings/archive.lm2#L5089)
- [`archive\MtCoder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5094)
- [`archive\MtCoder_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5099)
- [`archive\MtProgress_GetError`](../../docs/core_catalog/bindings/archive.lm2#L5134)
- [`archive\MtProgress_Init`](../../docs/core_catalog/bindings/archive.lm2#L3652)
- [`archive\MtProgress_ProgressAdd`](../../docs/core_catalog/bindings/archive.lm2#L3924)
- [`archive\MtProgress_Progress_ST`](../../docs/core_catalog/bindings/archive.lm2#L5139)
- [`archive\MtProgress_SetError`](../../docs/core_catalog/bindings/archive.lm2#L3453)
- [`archive\Semaphore_Close`](../../docs/core_catalog/bindings/archive.lm2#L5204)
- [`archive\Semaphore_Release1`](../../docs/core_catalog/bindings/archive.lm2#L5209)
- [`archive\Semaphore_ReleaseN`](../../docs/core_catalog/bindings/archive.lm2#L3641)
- [`archive\Semaphore_Wait`](../../docs/core_catalog/bindings/archive.lm2#L5214)
- [`archive\ThreadNextGroup_GetNext`](../../docs/core_catalog/bindings/archive.lm2#L5234)
- [`archive\ThreadNextGroup_Init`](../../docs/core_catalog/bindings/archive.lm2#L4475)
- [`archive\Thread_Close`](../../docs/core_catalog/bindings/archive.lm2#L5239)
- [`archive\Thread_Wait_Close`](../../docs/core_catalog/bindings/archive.lm2#L5244)
- [`archive\CCtx_refThreadPool`](../../docs/core_catalog/bindings/archive.lm2#L15241)

### Возможности процессора

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size`, `pc`, `state` | Для преобразования инструкций data — изменяемые байты, size — их число, pc — адрес начала блока; state переносит состояние между порциями. |
| `name`, `numItems`, `buf`, `bufSize`, `val`, `function`, `a`, `flags` | Аргументы системного запроса или настройки: строковый буфер, выбранная функция CPUID, параметры страниц и порог выделения памяти. |

- [`archive\CPU_IsSupported_AES`](../../docs/core_catalog/bindings/archive.lm2#L4490)
- [`archive\CPU_IsSupported_AVX`](../../docs/core_catalog/bindings/archive.lm2#L4495)
- [`archive\CPU_IsSupported_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L4500)
- [`archive\CPU_IsSupported_AVX512F_AVX512VL`](../../docs/core_catalog/bindings/archive.lm2#L4505)
- [`archive\CPU_IsSupported_CMOV`](../../docs/core_catalog/bindings/archive.lm2#L4510)
- [`archive\CPU_IsSupported_CRYPTO`](../../docs/core_catalog/bindings/archive.lm2#L4520)
- [`archive\CPU_IsSupported_NEON`](../../docs/core_catalog/bindings/archive.lm2#L4525)
- [`archive\CPU_IsSupported_PageGB`](../../docs/core_catalog/bindings/archive.lm2#L4530)
- [`archive\CPU_IsSupported_SSE`](../../docs/core_catalog/bindings/archive.lm2#L4555)
- [`archive\CPU_IsSupported_SSE2`](../../docs/core_catalog/bindings/archive.lm2#L4560)
- [`archive\CPU_IsSupported_SSE41`](../../docs/core_catalog/bindings/archive.lm2#L4565)
- [`archive\CPU_IsSupported_SSSE3`](../../docs/core_catalog/bindings/archive.lm2#L4570)
- [`archive\CPU_IsSupported_VAES_AVX2`](../../docs/core_catalog/bindings/archive.lm2#L4575)
- [`archive\z7_BranchConvSt_X86_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3796)
- [`archive\z7_BranchConv_ARM64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3835)
- [`archive\z7_BranchConv_ARMT_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3845)
- [`archive\z7_BranchConv_ARM_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3855)
- [`archive\z7_BranchConv_IA64_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3865)
- [`archive\z7_BranchConv_PPC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3875)
- [`archive\z7_BranchConv_RISCV_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3885)
- [`archive\z7_BranchConv_SPARC_Dec`](../../docs/core_catalog/bindings/archive.lm2#L3895)
- [`archive\z7_LargePage_Set`](../../docs/core_catalog/bindings/archive.lm2#L3394)
- [`archive\z7_SwapBytes2`](../../docs/core_catalog/bindings/archive.lm2#L4313)
- [`archive\z7_SwapBytes4`](../../docs/core_catalog/bindings/archive.lm2#L4318)
- [`archive\z7_SwapBytesPrepare`](../../docs/core_catalog/bindings/archive.lm2#L5570)
- [`archive\z7_sysctlbyname_Get`](../../docs/core_catalog/bindings/archive.lm2#L4873)
- [`archive\z7_sysctlbyname_Get_UInt32`](../../docs/core_catalog/bindings/archive.lm2#L4884)
- [`archive\z7_x86_cpuid`](../../docs/core_catalog/bindings/archive.lm2#L3118)
- [`archive\z7_x86_cpuid_GetMaxFunc`](../../docs/core_catalog/bindings/archive.lm2#L4590)

### Ключи и блочное шифрование

| Аргументы | Назначение и использование |
| --- | --- |
| `ivAes`, `aes`, `iv`, `key`, `keySize` | Состояние AES, начальный вектор и ключ. keySize измеряется в байтах и допускает 16, 24 или 32; iv содержит 16 байтов. |
| `data`, `numBlocks` | AES изменяет `data` на месте; `numBlocks` — число 16-байтовых блоков. |

- [`archive\AesCbc_Init`](../../docs/core_catalog/bindings/archive.lm2#L4861)
- [`archive\AesCtr_Code`](../../docs/core_catalog/bindings/archive.lm2#L4188)
- [`archive\AesCtr_Code_HW`](../../docs/core_catalog/bindings/archive.lm2#L4193)
- [`archive\AesCtr_Code_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L4198)
- [`archive\AesGenTables`](../../docs/core_catalog/bindings/archive.lm2#L4485)
- [`archive\Aes_SetKey_Dec`](../../docs/core_catalog/bindings/archive.lm2#L4254)

### Параметры кодека и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `cctx`, `zcs`, `dctx`, `zds` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `pledgedSrcSize`, `maxCompressionLevel`, `maxWindowSize`, `compressionLevel` | Ожидаемый размер входа, предел окна или уровень сжатия. Эти параметры задают работу контекста и расчёт требуемой памяти. |
| `result`, `err`, `functionResult`, `code` | Результат, проверяемый на ошибку, или код для получения диагностического текста. |

- [`archive\sizeofState`](../../docs/core_catalog/bindings/archive.lm2#L2166)
- [`archive\sizeofStateHC`](../../docs/core_catalog/bindings/archive.lm2#L2168)
- [`archive\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2170)
- [`archive\versionString`](../../docs/core_catalog/bindings/archive.lm2#L1865)
- [`archive\XzFlags_GetCheckSize`](../../docs/core_catalog/bindings/archive.lm2#L5554)
- [`archive\CCtx_setPledgedSrcSize`](../../docs/core_catalog/bindings/archive.lm2#L15010) — Задать общий размер исходных данных для одного сжатого кадра.
- [`archive\CStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15549)
- [`archive\CStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15551)
- [`archive\DStreamInSize`](../../docs/core_catalog/bindings/archive.lm2#L15553)
- [`archive\DStreamOutSize`](../../docs/core_catalog/bindings/archive.lm2#L15555)
- [`archive\estimateCCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L15522) — Оценить потребление памяти контекстом сжатия или распаковки до его создания.
- [`archive\estimateCStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L15524) — Оценить память потокового сжатия для любого уровня до заданного максимального.
- [`archive\estimateDCtxSize`](../../docs/core_catalog/bindings/archive.lm2#L15557)
- [`archive\estimateDStreamSize`](../../docs/core_catalog/bindings/archive.lm2#L16755)
- [`archive\getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L15480)
- [`archive\getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L15500)
- [`archive\getErrorString`](../../docs/core_catalog/bindings/archive.lm2#L15117)
- [`archive\initCStream_srcSize`](../../docs/core_catalog/bindings/archive.lm2#L13894)
- [`archive\isError`](../../docs/core_catalog/bindings/archive.lm2#L16761) — Проверить, означает ли возвращённое значение `size_t` ошибку zstd.
- [`archive\sizeof_CCtx`](../../docs/core_catalog/bindings/archive.lm2#L15198)
- [`archive\sizeof_CStream`](../../docs/core_catalog/bindings/archive.lm2#L15372)
- [`archive\sizeof_DCtx`](../../docs/core_catalog/bindings/archive.lm2#L15286)
- [`archive\sizeof_DStream`](../../docs/core_catalog/bindings/archive.lm2#L15436)
- [`archive\zstd\versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L15562) — Получить номер версии во время выполнения: `MAJOR*100*100 + MINOR*100 + RELEASE`.
- [`archive\zstd\versionString`](../../docs/core_catalog/bindings/archive.lm2#L15081)
- [`archive\zError`](../../docs/core_catalog/bindings/archive.lm2#L8385)
- [`archive\mz_error`](../../docs/core_catalog/bindings/archive.lm2#L8380)
- [`archive\mz_version`](../../docs/core_catalog/bindings/archive.lm2#L9482)
- [`archive\zlibVersion`](../../docs/core_catalog/bindings/archive.lm2#L12703) — Получить версию zlib для сравнения с `ZLIB_VERSION`.
- [`archive\zlib\zError`](../../docs/core_catalog/bindings/archive.lm2#L12122)

<a id="example-capi_4ff949c990ba23b6"></a>
#### Пример: `archive\zstd\versionNumber`

Чтение точного номера версии Zstandard.

```lmx
Examples:
    usage:
        return: unsigned
        run:
            return: archive\zstd\versionNumber()
```

В проверке примера ожидается: `10600`.

[Пример на LMX](../../docs/core_catalog/bindings/archives_zstd.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/archives_zstd.help.lmx#L58)

### Состояние потока и алгоритмические помощники

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `zcs`, `cctx`, `dctx`, `zds`, `streamPtr`, `streamHCPtr`, `h` | Объект, с которым работает выбранный метод: состояние кодека, пул, поток или средство синхронизации. Его передают между операциями одного семейства. |
| `size`, `workspace`, `workspaceSize`, `alloc`, `buffer`, `stateBuffer` | Память, её ёмкость и выбранный аллокатор. Workspace предоставляют на всё время использования размещённого в нём состояния. |
| `file`, `size`, `buf`, `filename`, `offset`, `origin`, `fd`, `len` | Файловый поток, байтовый буфер и его длина; offset/origin выбирают позицию, filename или fd — источник. |
| `lenLimit`, `curMatch`, `pos`, `son`, `distances`, `maxLen`, `numItems`, `subValue` | Состояние поиска повторов: предел длины, текущая позиция и кандидат совпадения; distances принимает найденные длины и расстояния. |

- [`archive\Delta_Init`](../../docs/core_catalog/bindings/archive.lm2#L5496)
- [`archive\GetMatchesSpec1`](../../docs/core_catalog/bindings/archive.lm2#L3152)
- [`archive\HandlePtr_Close`](../../docs/core_catalog/bindings/archive.lm2#L4850)
- [`archive\HeapSort`](../../docs/core_catalog/bindings/archive.lm2#L4340)
- [`archive\initStream`](../../docs/core_catalog/bindings/archive.lm2#L1698) — Инициализировать `LZ4_stream_t` перед первым использованием.
- [`archive\initStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L1665) — Инициализировать статически выделенный `LZ4_streamHC_t` перед первым использованием.
- [`archive\resetStream`](../../docs/core_catalog/bindings/archive.lm2#L2089)
- [`archive\resetStreamHC`](../../docs/core_catalog/bindings/archive.lm2#L1069)
- [`archive\resetStreamHC_fast`](../../docs/core_catalog/bindings/archive.lm2#L1074)
- [`archive\resetStream_fast`](../../docs/core_catalog/bindings/archive.lm2#L2094) — Подготовить `LZ4_stream_t` к новой цепочке зависимых блоков.
- [`archive\LoadSecurityDlls`](../../docs/core_catalog/bindings/archive.lm2#L5564)
- [`archive\LzFindPrepare`](../../docs/core_catalog/bindings/archive.lm2#L5566)
- [`archive\MatchFinderMt_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5034)
- [`archive\MatchFinderMt_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L3568)
- [`archive\MatchFinderMt_InitMt`](../../docs/core_catalog/bindings/archive.lm2#L5039)
- [`archive\MatchFinderMt_ReleaseStream`](../../docs/core_catalog/bindings/archive.lm2#L5044)
- [`archive\MatchFinder_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5049)
- [`archive\MatchFinder_Init`](../../docs/core_catalog/bindings/archive.lm2#L5054)
- [`archive\MatchFinder_Init_4`](../../docs/core_catalog/bindings/archive.lm2#L5059)
- [`archive\MatchFinder_NeedMove`](../../docs/core_catalog/bindings/archive.lm2#L5079)
- [`archive\MatchFinder_Normalize3`](../../docs/core_catalog/bindings/archive.lm2#L3350)
- [`archive\MatchFinder_ReadIfRequired`](../../docs/core_catalog/bindings/archive.lm2#L5084)
- [`archive\My_SetDefaultDllDirectories`](../../docs/core_catalog/bindings/archive.lm2#L4585)
- [`archive\Ppmd7_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5144)
- [`archive\Ppmd7_Init`](../../docs/core_catalog/bindings/archive.lm2#L4419)
- [`archive\Ppmd7_MakeEscFreq`](../../docs/core_catalog/bindings/archive.lm2#L4443)
- [`archive\Ppmd7_Update1`](../../docs/core_catalog/bindings/archive.lm2#L5149)
- [`archive\Ppmd7_Update1_0`](../../docs/core_catalog/bindings/archive.lm2#L5154)
- [`archive\Ppmd7_Update2`](../../docs/core_catalog/bindings/archive.lm2#L5159)
- [`archive\XzCheck_Final`](../../docs/core_catalog/bindings/archive.lm2#L5385)
- [`archive\XzCheck_Init`](../../docs/core_catalog/bindings/archive.lm2#L4430)
- [`archive\XzCheck_Update`](../../docs/core_catalog/bindings/archive.lm2#L4215)
- [`archive\XzStatInfo_Clear`](../../docs/core_catalog/bindings/archive.lm2#L5264)
- [`archive\Xz_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5299)
- [`archive\Xz_ParseHeader`](../../docs/core_catalog/bindings/archive.lm2#L5340)
- [`archive\Xz_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L3620)
- [`archive\Xz_ReadVarInt`](../../docs/core_catalog/bindings/archive.lm2#L4378)
- [`archive\Xz_StateCoder_Bc_SetFromMethod_Func`](../../docs/core_catalog/bindings/archive.lm2#L3782)
- [`archive\Xz_WriteVarInt`](../../docs/core_catalog/bindings/archive.lm2#L3537)
- [`archive\Xzs_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5314)
- [`archive\Xzs_ReadBackward`](../../docs/core_catalog/bindings/archive.lm2#L3702) — Читать архивы в обратном направлении; объект `CXzs` должен быть пустым.
- [`archive\CCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L13950) — Сбросить сеанс или параметры `CCtx`; сброс сеанса завершает текущий кадр и готовит контекст к новому.
- [`archive\DCtx_reset`](../../docs/core_catalog/bindings/archive.lm2#L13972) — Сбросить контекст распаковки `DCtx`.
- [`archive\defaultCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15538)
- [`archive\endStream`](../../docs/core_catalog/bindings/archive.lm2#L15394) — Выполнить `ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end)`.
- [`archive\flushStream`](../../docs/core_catalog/bindings/archive.lm2#L15399) — Выполнить `ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush)`.
- [`archive\initCStream`](../../docs/core_catalog/bindings/archive.lm2#L13881)
- [`archive\initCStream_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14524)
- [`archive\initDStream`](../../docs/core_catalog/bindings/archive.lm2#L15426) — Инициализировать или сбросить `DStream` для новой распаковки.
- [`archive\initStaticCCtx`](../../docs/core_catalog/bindings/archive.lm2#L14730) — Инициализировать объект в заранее выделенном буфере фиксированного размера.
- [`archive\initStaticCStream`](../../docs/core_catalog/bindings/archive.lm2#L14735)
- [`archive\initStaticDCtx`](../../docs/core_catalog/bindings/archive.lm2#L14740)
- [`archive\initStaticDStream`](../../docs/core_catalog/bindings/archive.lm2#L14745)
- [`archive\isDeterministicBuild`](../../docs/core_catalog/bindings/archive.lm2#L15540) — Вернуть `1`, если сборка использует стандартные параметры и обеспечивает детерминированность с другими такими сборками той же версии.
- [`archive\maxCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15542)
- [`archive\minCLevel`](../../docs/core_catalog/bindings/archive.lm2#L15544)
- [`archive\nextInputType`](../../docs/core_catalog/bindings/archive.lm2#L15276)
- [`archive\resetCStream`](../../docs/core_catalog/bindings/archive.lm2#L15021)
- [`archive\resetDStream`](../../docs/core_catalog/bindings/archive.lm2#L15431)
- [`archive\toFlushNow`](../../docs/core_catalog/bindings/archive.lm2#L15203) — Получить число байтов, готовых к немедленному сбросу.
- [`archive\call_zopen64`](../../docs/core_catalog/bindings/archive.lm2#L11406)
- [`archive\call_zseek64`](../../docs/core_catalog/bindings/archive.lm2#L11381)
- [`archive\call_ztell64`](../../docs/core_catalog/bindings/archive.lm2#L11367)
- [`archive\gzbuffer`](../../docs/core_catalog/bindings/archive.lm2#L12537)
- [`archive\gzdirect`](../../docs/core_catalog/bindings/archive.lm2#L12823)
- [`archive\gzdopen`](../../docs/core_catalog/bindings/archive.lm2#L12146) — Связать `gzFile` с файловым дескриптором `fd`.
- [`archive\gzfread`](../../docs/core_catalog/bindings/archive.lm2#L12772) — Прочитать и распаковать до `nitems` элементов размера `size` в `buf` по правилам `gzread()`.
- [`archive\gzfwrite`](../../docs/core_catalog/bindings/archive.lm2#L12777) — Сжать и записать из `buf` `nitems` элементов размера `size`; размеры и результат имеют тип `size_t`.
- [`archive\gzgets`](../../docs/core_catalog/bindings/archive.lm2#L12440) — Читать и распаковывать данные в `buf` до `len-1` символов, перевода строки включительно или конца файла.
- [`archive\gzoffset`](../../docs/core_catalog/bindings/archive.lm2#L12729)
- [`archive\gzoffset64`](../../docs/core_catalog/bindings/archive.lm2#L12734)
- [`archive\gzrewind`](../../docs/core_catalog/bindings/archive.lm2#L12843)
- [`archive\gzungetc`](../../docs/core_catalog/bindings/archive.lm2#L12134)
- [`archive\gzvprintf`](../../docs/core_catalog/bindings/archive.lm2#L12495)
- [`archive\zlibCompileFlags`](../../docs/core_catalog/bindings/archive.lm2#L12698)
- [`archive\MatchFinder_Init_HighHash`](../../docs/core_catalog/bindings/archive.lm2#L5064)
- [`archive\MatchFinder_Init_LowHash`](../../docs/core_catalog/bindings/archive.lm2#L5069)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
