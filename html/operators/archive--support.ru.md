# Буферы и служебные операции

Буферы и служебные операции — библиотеки LZ4, LZMA SDK, miniz, MiniZip, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_zstd.lm3) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_zlib.lm3) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_lz4.lm3) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_miniz.lm3) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |
| MiniZip | [Справка](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/xlsxio_minizip.lm3) | Чтение и запись ZIP-архивов и поиск записей по имени. |

<a id="purpose-support"></a>
## Буферы и служебные операции

Контексты кодеков, буферы, таблицы поиска и средства параллельной обработки обслуживают основной цикл сжатия. Создание и освобождение должны относиться к одному семейству; сведения о версии и возможностях читаются отдельно.

### Выделение памяти и контексты

- `archive\AlignOffsetAlloc_CreateVTable`
- `archive\AutoResetEvent_Create`
- `archive\AutoResetEvent_CreateNotSignaled`
- `archive\AutoResetEvent_OptCreate_And_Reset`
- `archive\BigAlloc`
- `archive\BigFree`
- `archive\LZ4_createStream`
- `archive\LZ4_createStreamHC` — Создать или освободить память состояния потокового сжатия LZ4 HC.
- `archive\LZ4_freeStream`
- `archive\LZ4_freeStreamHC`
- `archive\ManualResetEvent_Create`
- `archive\ManualResetEvent_CreateNotSignaled`
- `archive\MatchFinderMt_Create`
- `archive\MatchFinderMt_CreateVTable`
- `archive\MatchFinder_Create`
- `archive\MatchFinder_CreateVTable`
- `archive\MatchFinder_Free`
- `archive\MidAlloc`
- `archive\MidFree`
- `archive\MtProgressThunk_CreateVTable`
- `archive\MyAlloc`
- `archive\MyFree`
- `archive\MyRealloc`
- `archive\Ppmd7_Alloc`
- `archive\Ppmd7_Free`
- `archive\Semaphore_Create`
- `archive\Semaphore_OptCreateInit`
- `archive\Thread_Create`
- `archive\Thread_Create_With_Affinity`
- `archive\Thread_Create_With_CpuSet`
- `archive\Thread_Create_With_Group`
- `archive\Xz_Free`
- `archive\Xzs_Free`
- `archive\ZSTD_createCCtx`
- `archive\ZSTD_createCCtx_advanced`
- `archive\ZSTD_createCStream`
- `archive\ZSTD_createCStream_advanced`
- `archive\ZSTD_createDCtx`
- `archive\ZSTD_createDCtx_advanced`
- `archive\ZSTD_createDStream`
- `archive\ZSTD_createDStream_advanced`
- `archive\ZSTD_createThreadPool`
- `archive\ZSTD_freeCCtx`
- `archive\ZSTD_freeCStream`
- `archive\ZSTD_freeDCtx`
- `archive\ZSTD_freeDStream`
- `archive\ZSTD_freeThreadPool`
- `archive\miniz_def_alloc_func`
- `archive\miniz_def_free_func`
- `archive\miniz_def_realloc_func`
- `archive\mz_free` — Освободить блок памяти через `MZ_FREE()`.
- `archive\z7_AlignedAlloc`
- `archive\z7_AlignedFree`

### Потоки, события и синхронизация

- `archive\CriticalSection_Delete`
- `archive\CriticalSection_Enter`
- `archive\CriticalSection_Init`
- `archive\CriticalSection_Leave`
- `archive\Event_Close`
- `archive\Event_Reset`
- `archive\Event_Set`
- `archive\Event_Wait`
- `archive\Handle_WaitObject`
- `archive\InterlockedDecrement`
- `archive\InterlockedIncrement`
- `archive\MtCoder_Code`
- `archive\MtCoder_Construct`
- `archive\MtCoder_Destruct`
- `archive\MtProgress_GetError`
- `archive\MtProgress_Init`
- `archive\MtProgress_ProgressAdd`
- `archive\MtProgress_Progress_ST`
- `archive\MtProgress_SetError`
- `archive\Semaphore_Close`
- `archive\Semaphore_Release1`
- `archive\Semaphore_ReleaseN`
- `archive\Semaphore_Wait`
- `archive\ThreadNextGroup_GetNext`
- `archive\ThreadNextGroup_Init`
- `archive\Thread_Close`
- `archive\Thread_Wait_Close`
- `archive\ZSTD_CCtx_refThreadPool`

### Возможности процессора

- `archive\CPU_IsSupported_AES`
- `archive\CPU_IsSupported_AVX`
- `archive\CPU_IsSupported_AVX2`
- `archive\CPU_IsSupported_AVX512F_AVX512VL`
- `archive\CPU_IsSupported_CMOV`
- `archive\CPU_IsSupported_CRYPTO`
- `archive\CPU_IsSupported_NEON`
- `archive\CPU_IsSupported_PageGB`
- `archive\CPU_IsSupported_SSE`
- `archive\CPU_IsSupported_SSE2`
- `archive\CPU_IsSupported_SSE41`
- `archive\CPU_IsSupported_SSSE3`
- `archive\CPU_IsSupported_VAES_AVX2`
- `archive\z7_BranchConvSt_X86_Dec`
- `archive\z7_BranchConv_ARM64_Dec`
- `archive\z7_BranchConv_ARMT_Dec`
- `archive\z7_BranchConv_ARM_Dec`
- `archive\z7_BranchConv_IA64_Dec`
- `archive\z7_BranchConv_PPC_Dec`
- `archive\z7_BranchConv_RISCV_Dec`
- `archive\z7_BranchConv_SPARC_Dec`
- `archive\z7_LargePage_Set`
- `archive\z7_SwapBytes2`
- `archive\z7_SwapBytes4`
- `archive\z7_SwapBytesPrepare`
- `archive\z7_sysctlbyname_Get`
- `archive\z7_sysctlbyname_Get_UInt32`
- `archive\z7_x86_cpuid`
- `archive\z7_x86_cpuid_GetMaxFunc`

### Ключи и блочное шифрование

- `archive\AesCbc_Init`
- `archive\AesCtr_Code`
- `archive\AesCtr_Code_HW`
- `archive\AesCtr_Code_HW_256`
- `archive\AesGenTables`
- `archive\Aes_SetKey_Dec`

### Параметры кодека и сведения о версии

- `archive\LZ4_sizeofState`
- `archive\LZ4_sizeofStateHC`
- `archive\LZ4_versionNumber`
- `archive\LZ4_versionString`
- `archive\XzFlags_GetCheckSize`
- `archive\ZSTD_CCtx_setPledgedSrcSize` — Задать общий размер исходных данных для одного сжатого кадра.
- `archive\ZSTD_CStreamInSize`
- `archive\ZSTD_CStreamOutSize`
- `archive\ZSTD_DStreamInSize`
- `archive\ZSTD_DStreamOutSize`
- `archive\ZSTD_estimateCCtxSize` — Оценить потребление памяти контекстом сжатия или распаковки до его создания.
- `archive\ZSTD_estimateCStreamSize` — Оценить память потокового сжатия для любого уровня до заданного максимального.
- `archive\ZSTD_estimateDCtxSize`
- `archive\ZSTD_estimateDStreamSize`
- `archive\ZSTD_getErrorCode`
- `archive\ZSTD_getErrorName`
- `archive\ZSTD_getErrorString`
- `archive\ZSTD_initCStream_srcSize`
- `archive\ZSTD_isError` — Проверить, означает ли возвращённое значение `size_t` ошибку zstd.
- `archive\ZSTD_sizeof_CCtx`
- `archive\ZSTD_sizeof_CStream`
- `archive\ZSTD_sizeof_DCtx`
- `archive\ZSTD_sizeof_DStream`
- `archive\ZSTD_versionNumber` — Получить номер версии во время выполнения: `MAJOR*100*100 + MINOR*100 + RELEASE`.
- `archive\ZSTD_versionString`
- `archive\miniz__zError`
- `archive\mz_error`
- `archive\mz_version`
- `archive\zlibVersion` — Получить версию zlib для сравнения с `ZLIB_VERSION`.
- `archive\zlib__zError`

<a id="example-capi_4ff949c990ba23b6"></a>
#### Пример: `archive\ZSTD_versionNumber`

Чтение точного номера версии Zstandard.

```lmx
Examples:
    usage:
        return: unsigned
        run:
            return: C99Direct_capi_4ff949c990ba23b6\invoke()
```

В проверке примера ожидается: `10600`.

[Пример на LMX](../../docs/core_catalog/bindings/archives_zstd.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/archives_zstd.help.lmx#L56)

### Состояние потока и алгоритмические помощники

- `archive\Delta_Init`
- `archive\GetMatchesSpec1`
- `archive\HandlePtr_Close`
- `archive\HeapSort`
- `archive\LZ4_initStream` — Инициализировать `LZ4_stream_t` перед первым использованием.
- `archive\LZ4_initStreamHC` — Инициализировать статически выделенный `LZ4_streamHC_t` перед первым использованием.
- `archive\LZ4_resetStream`
- `archive\LZ4_resetStreamHC`
- `archive\LZ4_resetStreamHC_fast`
- `archive\LZ4_resetStream_fast` — Подготовить `LZ4_stream_t` к новой цепочке зависимых блоков.
- `archive\LoadSecurityDlls`
- `archive\LzFindPrepare`
- `archive\MatchFinderMt_Construct`
- `archive\MatchFinderMt_Destruct`
- `archive\MatchFinderMt_InitMt`
- `archive\MatchFinderMt_ReleaseStream`
- `archive\MatchFinder_Construct`
- `archive\MatchFinder_Init`
- `archive\MatchFinder_Init_4`
- `archive\MatchFinder_NeedMove`
- `archive\MatchFinder_Normalize3`
- `archive\MatchFinder_ReadIfRequired`
- `archive\My_SetDefaultDllDirectories`
- `archive\Ppmd7_Construct`
- `archive\Ppmd7_Init`
- `archive\Ppmd7_MakeEscFreq`
- `archive\Ppmd7_Update1`
- `archive\Ppmd7_Update1_0`
- `archive\Ppmd7_Update2`
- `archive\XzCheck_Final`
- `archive\XzCheck_Init`
- `archive\XzCheck_Update`
- `archive\XzStatInfo_Clear`
- `archive\Xz_Construct`
- `archive\Xz_ParseHeader`
- `archive\Xz_ReadHeader`
- `archive\Xz_ReadVarInt`
- `archive\Xz_StateCoder_Bc_SetFromMethod_Func`
- `archive\Xz_WriteVarInt`
- `archive\Xzs_Construct`
- `archive\Xzs_ReadBackward` — Читать архивы в обратном направлении; объект `CXzs` должен быть пустым.
- `archive\ZSTD_CCtx_reset` — Сбросить сеанс или параметры `CCtx`; сброс сеанса завершает текущий кадр и готовит контекст к новому.
- `archive\ZSTD_DCtx_reset` — Сбросить контекст распаковки `DCtx`.
- `archive\ZSTD_defaultCLevel`
- `archive\ZSTD_endStream` — Выполнить `ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end)`.
- `archive\ZSTD_flushStream` — Выполнить `ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush)`.
- `archive\ZSTD_initCStream`
- `archive\ZSTD_initCStream_advanced`
- `archive\ZSTD_initDStream` — Инициализировать или сбросить `DStream` для новой распаковки.
- `archive\ZSTD_initStaticCCtx` — Инициализировать объект в заранее выделенном буфере фиксированного размера.
- `archive\ZSTD_initStaticCStream`
- `archive\ZSTD_initStaticDCtx`
- `archive\ZSTD_initStaticDStream`
- `archive\ZSTD_isDeterministicBuild` — Вернуть `1`, если сборка использует стандартные параметры и обеспечивает детерминированность с другими такими сборками той же версии.
- `archive\ZSTD_maxCLevel`
- `archive\ZSTD_minCLevel`
- `archive\ZSTD_nextInputType`
- `archive\ZSTD_resetCStream`
- `archive\ZSTD_resetDStream`
- `archive\ZSTD_toFlushNow` — Получить число байтов, готовых к немедленному сбросу.
- `archive\call_zopen64`
- `archive\call_zseek64`
- `archive\call_ztell64`
- `archive\gzbuffer`
- `archive\gzdirect`
- `archive\gzdopen` — Связать `gzFile` с файловым дескриптором `fd`.
- `archive\gzfread` — Прочитать и распаковать до `nitems` элементов размера `size` в `buf` по правилам `gzread()`.
- `archive\gzfwrite` — Сжать и записать из `buf` `nitems` элементов размера `size`; размеры и результат имеют тип `size_t`.
- `archive\gzgets` — Читать и распаковывать данные в `buf` до `len-1` символов, перевода строки включительно или конца файла.
- `archive\gzoffset`
- `archive\gzoffset64`
- `archive\gzrewind`
- `archive\gzungetc`
- `archive\gzvprintf`
- `archive\zlibCompileFlags`
- `archive\MatchFinder_Init_HighHash`
- `archive\MatchFinder_Init_LowHash`

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
