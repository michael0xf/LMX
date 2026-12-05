# Сжатие

Сжатие — библиотеки heatshrink, LZ4, LZMA SDK, miniz, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `ivAes`, `aes`, `key`, `keySize` | `ivAes` хранит состояние CBC и развёрнутый ключ. `Aes_SetKey_Enc` подготавливает `aes` по входному `key`; `keySize` — 16, 24 или 32 байта. |
| `data`, `numBlocks`, `state`, `delta`, `size` | AES изменяет `data` на месте, `numBlocks` считает 16-байтовые блоки. Delta также изменяет `data` на месте: `size` — число байтов, `delta` — расстояние до предыдущего байта, `state` сохраняет историю между порциями. |
| `p` | Состояние BCJ2: содержит позиции его входных и выходных потоков. `Init` подготавливает состояние, `Encode` или `Decode` обрабатывает доступные данные. |

- [`archive\AesCbc_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2792)
- [`archive\AesCbc_Encode_HW`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2806)
- [`archive\Aes_SetKey_Enc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2900)
- [`archive\Bcj2Enc_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2987) — Кодировать BCJ2; итоговое `State` указывает на нехватку выходного буфера, входных данных или завершение потока.
- [`archive\Bcj2Enc_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2999)
- [`archive\Delta_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3413)

### Оценка размеров и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `sourceLen`, `source_len`, `inputSize` | `src` — входной буфер; остальные параметры задают размер входа в байтах. `compressBound` оценивает выходную ёмкость, а `ZSTD_sequenceBound` — число элементов `ZSTD_Sequence`. |
| `dst`, `targetDstSize` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `p`, `strm`, `pStream`, `LZ4_streamHCPtr`, `stateHC`, `state` | Рабочее состояние кодера. В `*Props_Init` и `*Props_Normalize` параметр `p` обозначает изменяемый набор настроек, в `Xz_GetPackSize` — описание потока XZ. |
| `props`, `props2`, `compressionLevel`, `level`, `acceleration`, `preferencesPtr`, `prefsPtr`, `params`, `strategy` | Входные настройки сжатия: уровень и стратегия, параметры LZMA либо кадра LZ4. `acceleration` выбирает скорость поиска совпадений LZ4. |
| `srcSizePtr` | В `LZ4_*_destSize` перед вызовом содержит доступную длину `src`, после — число использованных байтов. `targetDstSize` ограничивает выход; возвращённое значение сообщает число записанных байтов. |
| `sequenceProducer`, `sequenceProducerState` | Callback Zstandard строит последовательности литералов и совпадений; ему передаётся связанное пользовательское состояние. |
| `expectedDataSiize` | Ожидаемый полный размер исходных данных LZMA/XZ в байтах. Имя `expectedDataSiize` сохранено как в адаптере. |
| `properties`, `size` | `LzmaEnc_WriteProperties` записывает свойства формата в `properties`; `size` сначала задаёт ёмкость, затем получает записанный размер. |
| `good_length`, `max_lazy`, `nice_length`, `max_chain` | Параметры `deflateTune`: длины совпадений и пределы поиска. `max_chain` ограничивает число проверяемых звеньев цепочки. |

- [`archive\LZ4F_compressBound`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1069)
- [`archive\LZ4F_compressFrameBound`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1113) — Получить максимальный размер кадра для `srcSize` и необязательных параметров `preferencesPtr`.
- [`archive\LZ4_compressBound`](../../docs/core_catalog/bindings/systems_lz4.lm3#L967) — Получить максимальный размер результата LZ4 для несжимаемых данных, чтобы выделить выходной буфер.
- [`archive\LZ4_compress_HC_continue_destSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1652) — Сжать максимально возможную часть `src` в пределах `targetDstSize`, продолжая поток HC.
- [`archive\LZ4_compress_HC_destSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1668) — Сжать максимально возможную часть `src` в пределах `targetDstSize`.
- [`archive\LZ4_compress_destSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1734) — Сжать максимально возможную часть `src` в готовый буфер `dst` ёмкостью не менее `dstCapacity`.
- [`archive\LZ4_compress_destSize_extState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1749) — Сжать данные как `LZ4_compress_destSize()`, используя внешнее состояние.
- [`archive\Lzma2EncProps_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4058)
- [`archive\Lzma2EncProps_Normalize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4070)
- [`archive\Lzma2Enc_SetDataSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4126)
- [`archive\Lzma2Enc_SetProps`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4139)
- [`archive\Lzma2Enc_WriteProperties`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4152)
- [`archive\LzmaEncProps_GetDictSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4358)
- [`archive\LzmaEncProps_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4370)
- [`archive\LzmaEncProps_Normalize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4382)
- [`archive\LzmaEnc_IsWriteEndMark`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4437)
- [`archive\LzmaEnc_SetDataSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4469)
- [`archive\LzmaEnc_SetProps`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4482)
- [`archive\LzmaEnc_WriteProperties`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4495)
- [`archive\XzEnc_SetDataSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5968)
- [`archive\XzEnc_SetProps`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5981)
- [`archive\XzFilterProps_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5994)
- [`archive\XzProps_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6018)
- [`archive\Xz_GetPackSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6230)
- [`archive\ZSTD_CCtxParams_registerSequenceProducer`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1865) — Зарегистрировать формирователь последовательностей в `ZSTD_CCtx_params`.
- [`archive\ZSTD_compressBound`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1555)
- [`archive\ZSTD_findFrameCompressedSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3182)
- [`archive\ZSTD_sequenceBound`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1634) — Оценить границу числа последовательностей по размеру входного буфера `srcSize`.
- [`archive\compressBound_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L988) — Получить верхнюю границу размера результата сжатия `sourceLen` байтов.
- [`archive\deflateBound_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L1135) — Получить верхнюю границу размера результата deflate для `sourceLen` байтов.
- [`archive\deflateParams`](../../docs/core_catalog/bindings/base_zlib.lm3#L1221) — Изменить уровень и стратегию сжатия во время работы.
- [`archive\deflateTune`](../../docs/core_catalog/bindings/base_zlib.lm3#L1314) — Точно настроить внутренние параметры сжатия deflate.
- [`archive\miniz__compressBound`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1260)
- [`archive\miniz__deflateBound`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1299)
- [`archive\mz_compressBound`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1515) — Получить консервативную верхнюю границу размера результата `mz_compress()`.
- [`archive\mz_deflateBound`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1554) — Получить консервативную верхнюю границу результата deflate при `MZ_NO_FLUSH` или `MZ_FINISH`.
- [`archive\zlib__compressBound`](../../docs/core_catalog/bindings/base_zlib.lm3#L976)
- [`archive\zlib__deflateBound`](../../docs/core_catalog/bindings/base_zlib.lm3#L1122)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dst`, `dstCapacity` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `pStream`, `strm`, `p`, `hse`, `cctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `level`, `strategy`, `window_bits`, `compressionLevel`, `acceleration`, `windowBits`, `method`, `mem_level`, `memLevel` | Уровень и стратегия задают сжатие. В zlib/miniz `method` выбирает метод, `windowBits`/`window_bits` — размер окна и формат потока, `memLevel`/`mem_level` — объём рабочей памяти. |
| `alloc`, `allocBig`, `customMem`, `pPut_buf_func`, `pPut_buf_user` | `alloc` и дополнительные аллокаторы управляют памятью LZMA/XZ; `customMem` задаёт выделение и освобождение памяти LZ4F. В miniz `pPut_buf_func` принимает готовые выходные порции вместе с `pPut_buf_user`. |
| `window_sz2`, `lookahead_sz2` | Heatshrink задаёт размер окна и буфера поиска как степени двойки: значение `n` означает `2^n` байтов. |
| `cctxPtr`, `version`, `stream_size` | `cctxPtr` принимает созданный контекст LZ4F, `version` передаёт `LZ4F_VERSION`. В zlib `version` — строка `ZLIB_VERSION`, `stream_size` — размер структуры `z_stream`. |
| `d`, `pComp`, `flags` | `d`/`pComp` — состояние miniz tdefl; `flags` настраивает кодирование при `tdefl_init`. |

- [`archive\LZ4F_createCompressionContext`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1188) — Создать контекст, хранящий состояние потокового сжатия.
- [`archive\LZ4F_createCompressionContext_advanced`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1201)
- [`archive\LZ4F_freeCompressionContext`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1315)
- [`archive\LZ4_compress_HC_extStateHC_fastReset`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1702) — Вариант `LZ4_compress_HC_extStateHC()`.
- [`archive\LZ4_compress_fast_extState_fastReset`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1816) — Вариант `LZ4_compress_fast_extState()`.
- [`archive\Lzma2Enc_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4082)
- [`archive\Lzma2Enc_Destroy`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4095)
- [`archive\LzmaEnc_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4394)
- [`archive\LzmaEnc_Destroy`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4406)
- [`archive\XzEnc_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5928)
- [`archive\XzEnc_Destroy`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5941)
- [`archive\deflateInit`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1324)
- [`archive\deflateInit2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1337)
- [`archive\deflateInit2_`](../../docs/core_catalog/bindings/base_zlib.lm3#L1187)
- [`archive\deflateInit_`](../../docs/core_catalog/bindings/base_zlib.lm3#L1206)
- [`archive\deflateResetKeep`](../../docs/core_catalog/bindings/base_zlib.lm3#L1275)
- [`archive\heatshrink_encoder_alloc`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L197)
- [`archive\heatshrink_encoder_free`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L222)
- [`archive\heatshrink_encoder_reset`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L249)
- [`archive\miniz__deflateReset`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1354)
- [`archive\mz_deflateInit`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1579)
- [`archive\mz_deflateInit2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1592)
- [`archive\mz_deflateReset`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1609)
- [`archive\tdefl_compressor_alloc`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2880)
- [`archive\tdefl_compressor_free`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2891)
- [`archive\tdefl_init`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2941)
- [`archive\zlib__deflateReset`](../../docs/core_catalog/bindings/base_zlib.lm3#L1263) — Сбросить состояние сжатия как `deflateEnd` и `deflateInit`, сохранив выделенную внутреннюю память.

### Словари и подготовленные состояния

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dstCapacity`, `dst`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `cctx`, `cdict`, `strm` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictBuffer`, `dictSize`, `dictionary`, `dictLength` | Входной словарь и его размер в байтах. В `deflateSetDictionary`/`inflateSetDictionary` читаются `dictionary` и `dictLength`; в `*GetDictionary` оба параметра принимают результат: байты текущего словаря и их число. |
| `compressionLevel`, `prefsPtr`, `preferencesPtr` | Уровень, скорость и параметры формата. props/propsSize передают свойства LZMA, а preferences/params — настройки конкретного кодека. |
| `sequenceProducer`, `sequenceProducerState` | Callback Zstandard формирует последовательности литералов и совпадений; вторым параметром передаётся его пользовательское состояние. |
| `cdict`, `fParams`, `pledgedSrcSize` | `cdict` — подготовленный словарь сжатия. `fParams` задаёт параметры кадра Zstandard, `pledgedSrcSize` — обещанный полный размер входа в байтах. |

- [`archive\LZ4F_compressBegin_usingCDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1036)
- [`archive\LZ4F_compressBegin_usingDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1052)
- [`archive\LZ4F_compressFrame_usingCDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1126)
- [`archive\ZSTD_compressBegin_usingCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2362)
- [`archive\ZSTD_compressBegin_usingCDict_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2375)
- [`archive\ZSTD_compressBegin_usingDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2390)
- [`archive\ZSTD_compress_usingCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2575) — Сжать данные с предварительно обработанным словарём.
- [`archive\ZSTD_compress_usingCDict_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2592)
- [`archive\ZSTD_compress_usingDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2610) — Сжать данные со словарём и явно заданным уровнем сжатия.
- [`archive\ZSTD_registerSequenceProducer`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3831) — Задать внешнюю функцию формирования последовательностей на уровне блоков zstd.
- [`archive\deflateGetDictionary`](../../docs/core_catalog/bindings/base_zlib.lm3#L1173)
- [`archive\deflateSetDictionary`](../../docs/core_catalog/bindings/base_zlib.lm3#L1287) — Инициализировать словарь сжатия заданной последовательностью байтов без выдачи сжатых данных.

### Обработка последовательных порций

| Аргументы | Назначение и использование |
| --- | --- |
| `srcSize`, `src`, `srcBuffer`, `input`, `in_buf` | Исходные данные и доступная длина в байтах. В Zstandard `input` хранит буфер, размер и текущую позицию `pos`, которую вызов обновляет. |
| `dstCapacity`, `dst`, `dstBuffer`, `output`, `out_buf`, `maxDstSize` | Выходной буфер и его ёмкость в байтах. Zstandard обновляет `output.pos`. В `inflateCopy`/`deflateCopy` параметры `source` и `dest` обозначают исходный поток и место для копии его состояния. |
| `cctx`, `strm`, `hse`, `pStream`, `streamPtr`, `streamHCPtr`, `zcs` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `compressionLevel`, `acceleration`, `prefsPtr`, `params` | Уровень, скорость и параметры формата. props/propsSize передают свойства LZMA, а preferences/params — настройки конкретного кодека. |
| `endOp`, `input_size`, `output_size`, `srcPos`, `dstPos` | `srcPos` и `dstPos` — позиции чтения и записи в байтах; Zstandard обновляет их после вызова. `endOp` выбирает продолжение, flush или завершение. В Heatshrink `input_size` и `output_size` принимают число использованных и выданных байтов. |
| `in_buf`, `size`, `out_buf`, `out_buf_size` | Heatshrink `sink` читает не более `size` байтов из `in_buf`; `poll` записывает не более `out_buf_size` байтов в `out_buf`. |
| `bits`, `value` | В `*Prime` значение `bits` задаёт число младших битов `value`, добавляемых в битовый буфер потока. |
| `pending`, `head` | `deflatePending` записывает в `pending` число ожидающих байтов, а в `bits` — оставшиеся биты. `deflateUsed` записывает число использованных битов последнего байта. `head` передаёт заголовок gzip для записи. |
| `cOptPtr`, `pledgedSrcSize` | `cOptPtr` задаёт настройки порции LZ4F; `pledgedSrcSize` — обещанный полный размер потока Zstandard в байтах. |

- [`archive\LZ4F_compressBegin`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1021) — Записать заголовок кадра в `dstBuffer`.
- [`archive\LZ4F_compressEnd`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1082) — Завершить кадр LZ4.
- [`archive\LZ4F_compressUpdate`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1144) — Сжимать очередную порцию данных; метод допускает повторные вызовы.
- [`archive\LZ4F_uncompressedUpdate`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1522)
- [`archive\LZ4_compress_HC_continue`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1636)
- [`archive\LZ4_compress_fast_continue`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1782) — Сжать `src` с использованием предыдущих блоков для улучшения сжатия; буфер `dst` должен быть выделен заранее.
- [`archive\ZSTD_compressBegin`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2333)
- [`archive\ZSTD_compressBegin_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2346)
- [`archive\ZSTD_compressContinue`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2438)
- [`archive\ZSTD_compressEnd`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2454)
- [`archive\ZSTD_compressStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2508) — Вариант `ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue)`.
- [`archive\ZSTD_compressStream2`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2522)
- [`archive\ZSTD_compressStream2_simpleArgs`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2537) — Вариант `ZSTD_compressStream2()` только с целочисленными аргументами.
- [`archive\deflateCopy`](../../docs/core_catalog/bindings/base_zlib.lm3#L1148) — Полностью скопировать исходный поток в поток назначения.
- [`archive\deflatePending`](../../docs/core_catalog/bindings/base_zlib.lm3#L1235) — Получить число сформированных выходных байтов и битов, ещё не переданных в выходной буфер.
- [`archive\deflatePrime`](../../docs/core_catalog/bindings/base_zlib.lm3#L1249) — Вставить биты в выходной поток deflate.
- [`archive\deflateSetHeader`](../../docs/core_catalog/bindings/base_zlib.lm3#L1301) — Задать заголовок gzip после `deflateInit2()` или `deflateReset()` и до первого `deflate()`.
- [`archive\deflateUsed`](../../docs/core_catalog/bindings/base_zlib.lm3#L1330) — Получить через `bits` число использованных битов последнего байта при последнем выравнивании потока на границу байта.
- [`archive\heatshrink_encoder_finish`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L210)
- [`archive\heatshrink_encoder_poll`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L234)
- [`archive\heatshrink_encoder_sink`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L261)
- [`archive\miniz__deflateEnd`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1312)
- [`archive\mz_deflateEnd`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1567)
- [`archive\zlib__deflateEnd`](../../docs/core_catalog/bindings/base_zlib.lm3#L1161) — Освободить все динамически выделенные структуры данных потока.

### Обработка готового блока

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `source`, `pSource`, `sourceLen`, `inStream`, `srcLen`, `pSrc_buf` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dst`, `dest`, `dstCapacity`, `destLen`, `pDest`, `outStream`, `dstBuffer`, `maxDstSize` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `cctx`, `p`, `pStream`, `strm` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dictSize`, `dict` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `level`, `compressionLevel`, `acceleration`, `props`, `propsSize`, `preferencesPtr`, `params` | Уровень, скорость и параметры формата. props/propsSize передают свойства LZMA, а preferences/params — настройки конкретного кодека. |
| `destLen`, `pDest_len`, `pSource_len`, `pIn_buf_size`, `pOut_buf_size`, `flush` | Указатель длины назначения сначала содержит ёмкость, затем записанный размер. В `uncompress2` указатель длины источника также получает использованное число байтов. `tdefl_compress` обновляет оба счётчика буферов; `flush` управляет выдачей и завершением потока. |
| `progress`, `alloc`, `allocBig`, `pPut_buf_func`, `pPut_buf_user` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |
| `inSeqs`, `inSeqsSize`, `nbSequences`, `outSeqs`, `outSeqsCapacity` | Последовательности Zstandard: `inSeqs` — вход, `outSeqs` — назначение при генерации; размеры этих массивов считаются в элементах `ZSTD_Sequence`. |
| `literals`, `litSize`, `litBufCapacity`, `decompressedSize` | Вариант `compressSequencesAndLiterals` читает готовые литералы: `litSize` — их длина, `litBufCapacity` — ёмкость с запасом не менее 8 байтов, `decompressedSize` — полный исходный размер. |
| `outProps`, `outPropsSize`, `propsEncoded`, `propsSize` | Байты свойств LZMA записываются в `outProps` или `propsEncoded`; соответствующий указатель размера задаёт ёмкость и получает записанную длину. |
| `data`, `size`, `pc`, `state` | Фильтры `z7_BranchConv*` изменяют инструкции в `data` на месте: `size` — число байтов, `pc` — начальный адрес. X86-вариант сохраняет состояние между порциями в `state`. |
| `writeEndMark`, `filterMode`, `lc`, `lp`, `pb`, `fb`, `numThreads` | Параметры LZMA: маркер конца, x86-фильтр, биты контекста литералов/позиции, длина поиска быстрых совпадений и число потоков. |

- [`archive\LZ4F_compressFrame`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1097) — Сжать содержимое `srcBuffer` в кадр LZ4.
- [`archive\LZ4F_compressionLevel_max`](../../docs/core_catalog/bindings/systems_lz4.lm3#L949)
- [`archive\LZ4_compress_HC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1620) — Сжать `src` алгоритмом HC с более высокой степенью сжатия в заранее выделенный `dst`.
- [`archive\LZ4_compress_HC_extStateHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1685)
- [`archive\LZ4_compress_default`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1719) — Сжать `srcSize` байтов из `src` в заранее выделенный `dst` ёмкостью `dstCapacity`.
- [`archive\LZ4_compress_fast`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1766) — Сжать данные как `LZ4_compress_default()`, задав коэффициент ускорения.
- [`archive\LZ4_compress_fast_extState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1799)
- [`archive\LZ4_setCompressionLevel`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2188) — Изменить уровень сжатия между последовательными вызовами `LZ4_compress_HC_continue*()`.
- [`archive\Lzma2Enc_Encode2`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4107)
- [`archive\Lzma86_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4179)
- [`archive\LzmaCompress`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4211)
- [`archive\LzmaEnc_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4420)
- [`archive\LzmaEnc_MemEncode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4449)
- [`archive\LzmaEncode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4509)
- [`archive\XzEnc_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5953)
- [`archive\Xz_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6190)
- [`archive\Xz_EncodeEmpty`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6205)
- [`archive\ZSTD_compress`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2301) — Сжать `src` в один кадр zstd в заранее выделенный `dst`.
- [`archive\ZSTD_compress2`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2317) — Выполнить сжатие как `ZSTD_compressCCtx()`, используя параметры расширенного API.
- [`archive\ZSTD_compressBlock`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2405)
- [`archive\ZSTD_compressCCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2421) — Выполнить сжатие как `ZSTD_compress()`, используя явно переданный `ZSTD_CCtx`.
- [`archive\ZSTD_compressSequences`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2470) — Сжать массив `ZSTD_Sequence` и связанные полные входные данные `src` в `dst`.
- [`archive\ZSTD_compressSequencesAndLiterals`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2488) — Сжать последовательности с уже извлечёнными литералами в одном непрерывном буфере `literals` размера `litSize`.
- [`archive\ZSTD_compress_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2556)
- [`archive\ZSTD_generateSequences`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3317)
- [`archive\compress2_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L960) — Сжать исходный буфер в буфер назначения.
- [`archive\compress_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L1000) — Сжать `sourceLen` байтов исходного буфера в буфер назначения.
- [`archive\miniz__compress`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1229)
- [`archive\miniz__compress2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1244)
- [`archive\miniz__deflate`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1286)
- [`archive\miniz__uncompress`](../../docs/core_catalog/bindings/systems_miniz.lm3#L3078)
- [`archive\miniz__uncompress2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L3093)
- [`archive\mz_compress`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1484)
- [`archive\mz_compress2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1499)
- [`archive\mz_deflate`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1541)
- [`archive\mz_uncompress`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1707)
- [`archive\mz_uncompress2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1722)
- [`archive\tdefl_compress`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2801)
- [`archive\tdefl_compress_buffer`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2818) — Сжать входной буфер целиком.
- [`archive\tdefl_compress_mem_to_heap`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2833)
- [`archive\tdefl_compress_mem_to_mem`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2848)
- [`archive\tdefl_compress_mem_to_output`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2864)
- [`archive\tdefl_get_prev_return_status`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2929)
- [`archive\uncompress2_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L2089) — Распаковать данные как `uncompress`, передав длину источника через указатель `sourceLen`.
- [`archive\uncompress_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L2104) — Распаковать `sourceLen` байтов исходного буфера в буфер назначения.
- [`archive\z7_BranchConvSt_X86_Enc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6426)
- [`archive\z7_BranchConv_ARM64_Enc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6455)
- [`archive\z7_BranchConv_ARMT_Enc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6483)
- [`archive\z7_BranchConv_ARM_Enc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6511)
- [`archive\z7_BranchConv_IA64_Enc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6539)
- [`archive\z7_BranchConv_PPC_Enc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6567)
- [`archive\z7_BranchConv_RISCV_Enc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6595)
- [`archive\z7_BranchConv_SPARC_Enc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6623)
- [`archive\zlib__compress`](../../docs/core_catalog/bindings/base_zlib.lm3#L929)
- [`archive\zlib__compress2`](../../docs/core_catalog/bindings/base_zlib.lm3#L944)
- [`archive\zlib__deflate`](../../docs/core_catalog/bindings/base_zlib.lm3#L1109) — Сжать максимально возможный объём до опустошения входного или заполнения выходного буфера.
- [`archive\zlib__uncompress`](../../docs/core_catalog/bindings/base_zlib.lm3#L2059)
- [`archive\zlib__uncompress2`](../../docs/core_catalog/bindings/base_zlib.lm3#L2074)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
