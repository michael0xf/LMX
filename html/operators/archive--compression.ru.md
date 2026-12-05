# Сжатие

Сжатие — библиотеки heatshrink, LZ4, LZMA SDK, miniz, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_zstd.lm3) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_zlib.lm3) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| heatshrink | [Справка](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3) | Потоковое сжатие для ограниченных систем с состояниями sink, poll и finish. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_lz4.lm3) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_miniz.lm3) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |

<a id="purpose-compression"></a>
## Сжатие

Однократное сжатие обрабатывает готовый буфер; потоковое — последовательность порций с сохранением контекста. Размер назначения выбирают по функции оценки, а после сжатия сохраняют фактическое число полученных байтов.

### Преобразования и шифрование блоков

AES, BCJ2 и Delta преобразуют блоки своими алгоритмами; их состояние отделено от состояния кодека сжатия.

- `archive\AesCbc_Encode`
- `archive\AesCbc_Encode_HW`
- `archive\Aes_SetKey_Enc`
- `archive\Bcj2Enc_Encode` — Кодировать BCJ2; итоговое `State` указывает на нехватку выходного буфера, входных данных или завершение потока.
- `archive\Bcj2Enc_Init`
- `archive\Delta_Encode`

### Оценка размеров и параметры

- `archive\LZ4F_compressBound`
- `archive\LZ4F_compressFrameBound` — Получить максимальный размер кадра для `srcSize` и необязательных параметров `preferencesPtr`.
- `archive\LZ4_compressBound` — Получить максимальный размер результата LZ4 для несжимаемых данных, чтобы выделить выходной буфер.
- `archive\LZ4_compress_HC_continue_destSize` — Сжать максимально возможную часть `src` в пределах `targetDstSize`, продолжая поток HC.
- `archive\LZ4_compress_HC_destSize` — Сжать максимально возможную часть `src` в пределах `targetDstSize`.
- `archive\LZ4_compress_destSize` — Сжать максимально возможную часть `src` в готовый буфер `dst` ёмкостью не менее `dstCapacity`.
- `archive\LZ4_compress_destSize_extState` — Сжать данные как `LZ4_compress_destSize()`, используя внешнее состояние.
- `archive\Lzma2EncProps_Init`
- `archive\Lzma2EncProps_Normalize`
- `archive\Lzma2Enc_SetDataSize`
- `archive\Lzma2Enc_SetProps`
- `archive\Lzma2Enc_WriteProperties`
- `archive\LzmaEncProps_GetDictSize`
- `archive\LzmaEncProps_Init`
- `archive\LzmaEncProps_Normalize`
- `archive\LzmaEnc_IsWriteEndMark`
- `archive\LzmaEnc_SetDataSize`
- `archive\LzmaEnc_SetProps`
- `archive\LzmaEnc_WriteProperties`
- `archive\XzEnc_SetDataSize`
- `archive\XzEnc_SetProps`
- `archive\XzFilterProps_Init`
- `archive\XzProps_Init`
- `archive\Xz_GetPackSize`
- `archive\ZSTD_CCtxParams_registerSequenceProducer` — Зарегистрировать формирователь последовательностей в `ZSTD_CCtx_params`.
- `archive\ZSTD_compressBound`
- `archive\ZSTD_findFrameCompressedSize`
- `archive\ZSTD_sequenceBound` — Оценить границу числа последовательностей по размеру входного буфера `srcSize`.
- `archive\compressBound_z` — Получить верхнюю границу размера результата сжатия `sourceLen` байтов.
- `archive\deflateBound_z` — Получить верхнюю границу размера результата deflate для `sourceLen` байтов.
- `archive\deflateParams` — Изменить уровень и стратегию сжатия во время работы.
- `archive\deflateTune` — Точно настроить внутренние параметры сжатия deflate.
- `archive\miniz__compressBound`
- `archive\miniz__deflateBound`
- `archive\mz_compressBound` — Получить консервативную верхнюю границу размера результата `mz_compress()`.
- `archive\mz_deflateBound` — Получить консервативную верхнюю границу результата deflate при `MZ_NO_FLUSH` или `MZ_FINISH`.
- `archive\zlib__compressBound`
- `archive\zlib__deflateBound`

<a id="example-capi_0ee85d15bc2c0093"></a>
#### Пример: `archive\LZ4_compressBound`

Расчёт выходного буфера перед сжатием блока из десяти байтов.

```lmx
Examples:
    usage:
        int: inputSize 10
        return: int
        run:
            return: C99Direct_capi_0ee85d15bc2c0093\invoke(inputSize := inputSize)
```

Условия примера:

- Положительный результат `compressBound` задаёт безопасную ёмкость назначения для API сырых блоков. Это не число сжатых байтов и не размер кадра LZ4.

В проверке примера ожидается: `26`.

[Пример на LMX](../../docs/core_catalog/bindings/systems_lz4.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/systems_lz4.help.lmx#L58)

Проверки в справке охватывают следующие входные значения:

| Аргументы | Результат |
| --- | --- |
| `inputSize := 0` | `16` |
| `inputSize := 10` | `26` |
| `inputSize := 257` | `274` |

<a id="example-capi_c96172ff21b7735e"></a>
#### Пример: `archive\zlib__compressBound`

Вычисление гарантированно достаточной выходной ёмкости для 100 исходных байтов.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_zlib\capi_c96172ff21b7735e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `sourceLen` | `100` — Длина источника в байтах. |

В проверке примера ожидается: `113`.

[Пример на LMX](../../docs/core_catalog/bindings/base_zlib.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/base_zlib.help.lmx#L65)

### Создание, сброс и освобождение контекста

- `archive\LZ4F_createCompressionContext` — Создать контекст, хранящий состояние потокового сжатия.
- `archive\LZ4F_createCompressionContext_advanced`
- `archive\LZ4F_freeCompressionContext`
- `archive\LZ4_compress_HC_extStateHC_fastReset` — Вариант `LZ4_compress_HC_extStateHC()`.
- `archive\LZ4_compress_fast_extState_fastReset` — Вариант `LZ4_compress_fast_extState()`.
- `archive\Lzma2Enc_Create`
- `archive\Lzma2Enc_Destroy`
- `archive\LzmaEnc_Create`
- `archive\LzmaEnc_Destroy`
- `archive\XzEnc_Create`
- `archive\XzEnc_Destroy`
- `archive\deflateInit`
- `archive\deflateInit2`
- `archive\deflateInit2_`
- `archive\deflateInit_`
- `archive\deflateResetKeep`
- `archive\heatshrink_encoder_alloc`
- `archive\heatshrink_encoder_free`
- `archive\heatshrink_encoder_reset`
- `archive\miniz__deflateReset`
- `archive\mz_deflateInit`
- `archive\mz_deflateInit2`
- `archive\mz_deflateReset`
- `archive\tdefl_compressor_alloc`
- `archive\tdefl_compressor_free`
- `archive\tdefl_init`
- `archive\zlib__deflateReset` — Сбросить состояние сжатия как `deflateEnd` и `deflateInit`, сохранив выделенную внутреннюю память.

### Словари и подготовленные состояния

- `archive\LZ4F_compressBegin_usingCDict`
- `archive\LZ4F_compressBegin_usingDict`
- `archive\LZ4F_compressFrame_usingCDict`
- `archive\ZSTD_compressBegin_usingCDict`
- `archive\ZSTD_compressBegin_usingCDict_advanced`
- `archive\ZSTD_compressBegin_usingDict`
- `archive\ZSTD_compress_usingCDict` — Сжать данные с предварительно обработанным словарём.
- `archive\ZSTD_compress_usingCDict_advanced`
- `archive\ZSTD_compress_usingDict` — Сжать данные со словарём и явно заданным уровнем сжатия.
- `archive\ZSTD_registerSequenceProducer` — Задать внешнюю функцию формирования последовательностей на уровне блоков zstd.
- `archive\deflateGetDictionary`
- `archive\deflateSetDictionary` — Инициализировать словарь сжатия заданной последовательностью байтов без выдачи сжатых данных.

### Обработка последовательных порций

- `archive\LZ4F_compressBegin` — Записать заголовок кадра в `dstBuffer`.
- `archive\LZ4F_compressEnd` — Завершить кадр LZ4.
- `archive\LZ4F_compressUpdate` — Сжимать очередную порцию данных; метод допускает повторные вызовы.
- `archive\LZ4F_uncompressedUpdate`
- `archive\LZ4_compress_HC_continue`
- `archive\LZ4_compress_fast_continue` — Сжать `src` с использованием предыдущих блоков для улучшения сжатия; буфер `dst` должен быть выделен заранее.
- `archive\ZSTD_compressBegin`
- `archive\ZSTD_compressBegin_advanced`
- `archive\ZSTD_compressContinue`
- `archive\ZSTD_compressEnd`
- `archive\ZSTD_compressStream` — Вариант `ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue)`.
- `archive\ZSTD_compressStream2`
- `archive\ZSTD_compressStream2_simpleArgs` — Вариант `ZSTD_compressStream2()` только с целочисленными аргументами.
- `archive\deflateCopy` — Полностью скопировать исходный поток в поток назначения.
- `archive\deflatePending` — Получить число сформированных выходных байтов и битов, ещё не переданных в выходной буфер.
- `archive\deflatePrime` — Вставить биты в выходной поток deflate.
- `archive\deflateSetHeader` — Задать заголовок gzip после `deflateInit2()` или `deflateReset()` и до первого `deflate()`.
- `archive\deflateUsed` — Получить через `bits` число использованных битов последнего байта при последнем выравнивании потока на границу байта.
- `archive\heatshrink_encoder_finish`
- `archive\heatshrink_encoder_poll`
- `archive\heatshrink_encoder_sink`
- `archive\miniz__deflateEnd`
- `archive\mz_deflateEnd`
- `archive\zlib__deflateEnd` — Освободить все динамически выделенные структуры данных потока.

### Обработка готового блока

- `archive\LZ4F_compressFrame` — Сжать содержимое `srcBuffer` в кадр LZ4.
- `archive\LZ4F_compressionLevel_max`
- `archive\LZ4_compress_HC` — Сжать `src` алгоритмом HC с более высокой степенью сжатия в заранее выделенный `dst`.
- `archive\LZ4_compress_HC_extStateHC`
- `archive\LZ4_compress_default` — Сжать `srcSize` байтов из `src` в заранее выделенный `dst` ёмкостью `dstCapacity`.
- `archive\LZ4_compress_fast` — Сжать данные как `LZ4_compress_default()`, задав коэффициент ускорения.
- `archive\LZ4_compress_fast_extState`
- `archive\LZ4_setCompressionLevel` — Изменить уровень сжатия между последовательными вызовами `LZ4_compress_HC_continue*()`.
- `archive\Lzma2Enc_Encode2`
- `archive\Lzma86_Encode`
- `archive\LzmaCompress`
- `archive\LzmaEnc_Encode`
- `archive\LzmaEnc_MemEncode`
- `archive\LzmaEncode`
- `archive\XzEnc_Encode`
- `archive\Xz_Encode`
- `archive\Xz_EncodeEmpty`
- `archive\ZSTD_compress` — Сжать `src` в один кадр zstd в заранее выделенный `dst`.
- `archive\ZSTD_compress2` — Выполнить сжатие как `ZSTD_compressCCtx()`, используя параметры расширенного API.
- `archive\ZSTD_compressBlock`
- `archive\ZSTD_compressCCtx` — Выполнить сжатие как `ZSTD_compress()`, используя явно переданный `ZSTD_CCtx`.
- `archive\ZSTD_compressSequences` — Сжать массив `ZSTD_Sequence` и связанные полные входные данные `src` в `dst`.
- `archive\ZSTD_compressSequencesAndLiterals` — Сжать последовательности с уже извлечёнными литералами в одном непрерывном буфере `literals` размера `litSize`.
- `archive\ZSTD_compress_advanced`
- `archive\ZSTD_generateSequences`
- `archive\compress2_z` — Сжать исходный буфер в буфер назначения.
- `archive\compress_z` — Сжать `sourceLen` байтов исходного буфера в буфер назначения.
- `archive\miniz__compress`
- `archive\miniz__compress2`
- `archive\miniz__deflate`
- `archive\miniz__uncompress`
- `archive\miniz__uncompress2`
- `archive\mz_compress`
- `archive\mz_compress2`
- `archive\mz_deflate`
- `archive\mz_uncompress`
- `archive\mz_uncompress2`
- `archive\tdefl_compress`
- `archive\tdefl_compress_buffer` — Сжать входной буфер целиком.
- `archive\tdefl_compress_mem_to_heap`
- `archive\tdefl_compress_mem_to_mem`
- `archive\tdefl_compress_mem_to_output`
- `archive\tdefl_get_prev_return_status`
- `archive\uncompress2_z` — Распаковать данные как `uncompress`, передав длину источника через указатель `sourceLen`.
- `archive\uncompress_z` — Распаковать `sourceLen` байтов исходного буфера в буфер назначения.
- `archive\z7_BranchConvSt_X86_Enc`
- `archive\z7_BranchConv_ARM64_Enc`
- `archive\z7_BranchConv_ARMT_Enc`
- `archive\z7_BranchConv_ARM_Enc`
- `archive\z7_BranchConv_IA64_Enc`
- `archive\z7_BranchConv_PPC_Enc`
- `archive\z7_BranchConv_RISCV_Enc`
- `archive\z7_BranchConv_SPARC_Enc`
- `archive\zlib__compress`
- `archive\zlib__compress2`
- `archive\zlib__deflate` — Сжать максимально возможный объём до опустошения входного или заполнения выходного буфера.
- `archive\zlib__uncompress`
- `archive\zlib__uncompress2`

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
