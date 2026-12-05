# Распаковка

Распаковка — библиотеки heatshrink, LZ4, LZMA SDK, miniz, zlib и Zstandard.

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

<a id="purpose-decompression"></a>
## Распаковка

Декодер получает сжатые байты и доступный выходной буфер. Для потокового чтения сохраняют контекст между порциями, учитывают число использованных и полученных байтов и отдельно проверяют завершение потока.

### Преобразования и шифрование блоков

AES, BCJ2 и Delta преобразуют блоки своими алгоритмами; их состояние отделено от состояния кодека сжатия.

| Аргументы | Назначение и использование |
| --- | --- |
| `ivAes` | `ivAes` — подготовленное состояние CBC с ключом и начальным вектором; декодирование обновляет его между блоками. |
| `data`, `numBlocks`, `state`, `delta`, `size` | AES изменяет `data` на месте, `numBlocks` считает 16-байтовые блоки. Delta также изменяет `data` на месте: `size` — число байтов, `delta` — расстояние до предыдущего байта, `state` сохраняет историю между порциями. |
| `p` | Состояние BCJ2: содержит позиции его входных и выходных потоков. `Init` подготавливает состояние, `Encode` или `Decode` обрабатывает доступные данные. |

- [`archive\AesCbc_Decode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2750)
- [`archive\AesCbc_Decode_HW`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2764)
- [`archive\AesCbc_Decode_HW_256`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2778)
- [`archive\Bcj2Dec_Decode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2963)
- [`archive\Bcj2Dec_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2975)
- [`archive\Delta_Decode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3398)

### Оценка размеров и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcLen`, `data`, `size` | Входные сжатые данные или записанные свойства LZMA и их длина в байтах. `LzmaProps_Decode` заполняет структуру свойств `p`. |
| `p`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `unpackSize`, `folderIndex` | `Lzma86_GetUnpackSize` записывает распакованный размер в `unpackSize`. `folderIndex` выбирает блок архива 7z, размер которого требуется узнать. |
| `maxBlockSize`, `windowSize`, `frameContentSize` | Размер максимального блока LZ4, окна Zstandard и распакованного кадра — в байтах. По ним вычисляется требуемая ёмкость буфера декодирования. |

- [`archive\LZ4_decoderRingBufferSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L975)
- [`archive\Lzma2DecMtProps_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3858)
- [`archive\Lzma86_GetUnpackSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4197) — Получить размер распакованного потока в `unpackSize`; вернуть `SZ_OK` или `SZ_ERROR_INPUT_EOF` при ошибке заголовков.
- [`archive\LzmaProps_Decode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4531) — Декодировать свойства LZMA.
- [`archive\SzAr_GetFolderUnpackSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5641)
- [`archive\XzDecMtProps_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5871)
- [`archive\XzUnpacker_GetExtraSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6104) — Получить число неподтверждённых байтов в состоянии `XZ_STATE_STREAM_HEADER` или `XZ_STATE_STREAM_PADDING`.
- [`archive\Xz_GetUnpackSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6242)
- [`archive\Xzs_GetUnpackSize`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6359)
- [`archive\ZSTD_decodingBufferSize_min`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2860)
- [`archive\ZSTD_decompressBound`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2943) — Оценить размер распаковки последовательности кадров; `srcSize` должен точно заканчиваться на границе кадра.
- [`archive\ZSTD_findDecompressedSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3169) — Оценить размер распаковки последовательности кадров; `srcSize` должен точно заканчиваться на границе кадра.
- [`archive\ZSTD_getDecompressedSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3359)
- [`archive\ZSTD_nextSrcSizeToDecompress`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3803)

### Создание, сброс и освобождение контекста

| Аргументы | Назначение и использование |
| --- | --- |
| `inStream` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `p`, `pStream`, `strm`, `dctx`, `hsd` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `prop`, `props`, `propsSize`, `windowBits`, `window_bits` | `prop` либо `props` с длиной `propsSize` передают свойства LZMA. Для `Lzma2DecMt_Init` структура `props` задаёт настройки многопоточного декодера. В zlib/miniz `windowBits`/`window_bits` задаёт окно и формат потока. |
| `finishMode`, `outDataSize` | Для LZMA2 MT `outDataSize` указывает ожидаемый распакованный размер либо равен NULL. `finishMode = 0` разрешает частичное декодирование, `1` требует завершения потока LZMA2. |
| `alloc`, `allocMid`, `customMem` | `alloc` и дополнительные аллокаторы управляют памятью LZMA/XZ; `customMem` задаёт выделение и освобождение памяти LZ4F. |
| `input_buffer_size`, `expansion_buffer_sz2`, `lookahead_sz2` | В Heatshrink `input_buffer_size` измеряется в байтах; два параметра `*_sz2` задают степени двойки для окна и поиска совпадений. |
| `dctxPtr`, `version`, `stream_size`, `window` | `dctxPtr` принимает новый контекст LZ4F, `version` передаёт `LZ4F_VERSION`. В zlib `version` — `ZLIB_VERSION`, `stream_size` — размер `z_stream`; `inflateBackInit_` получает готовое окно `window`. |
| `pp`, `t`, `LZ4_stream`, `pDecomp` | Состояния LZMA2, рабочего потока LZMA, LZ4 и miniz соответственно; передают объект, созданный для того же семейства методов. |

- [`archive\LZ4F_createDecompressionContext`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1214) — Создать контекст `LZ4F_dctx`; `version` должен быть равен `LZ4F_VERSION`, а `dctxPtr` должен быть допустимым.
- [`archive\LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1227)
- [`archive\LZ4F_freeDecompressionContext`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1327)
- [`archive\LZ4F_resetDecompressionContext`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1468) — После ошибки состояние контекста не определено; сбросить контекст распаковки.
- [`archive\LZ4_createStreamDecode`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1844)
- [`archive\LZ4_freeStreamDecode`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2018)
- [`archive\Lzma2DecMt_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3870)
- [`archive\Lzma2DecMt_Destroy`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3904)
- [`archive\Lzma2DecMt_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3916)
- [`archive\Lzma2Dec_Allocate`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3948)
- [`archive\Lzma2Dec_AllocateProbs`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3962)
- [`archive\Lzma2Dec_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4011)
- [`archive\LzmaDec_Allocate`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4235)
- [`archive\LzmaDec_AllocateProbs`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4250)
- [`archive\LzmaDec_Free`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4300)
- [`archive\LzmaDec_FreeProbs`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4313)
- [`archive\LzmaDec_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4326)
- [`archive\MtDecThread_FreeInBufs`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4879)
- [`archive\Ppmd7a_RangeDec_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5228)
- [`archive\Ppmd7z_RangeDec_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5290)
- [`archive\XzDecMt_Create`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5883)
- [`archive\XzDecMt_Destroy`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5916)
- [`archive\XzUnpacker_Free`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6092)
- [`archive\XzUnpacker_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6116)
- [`archive\heatshrink_decoder_alloc`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L117)
- [`archive\heatshrink_decoder_free`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L143)
- [`archive\heatshrink_decoder_reset`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L170)
- [`archive\inflateBackInit_`](../../docs/core_catalog/bindings/base_zlib.lm3#L1823)
- [`archive\inflateInit`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1391)
- [`archive\inflateInit2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1403)
- [`archive\inflateInit2_`](../../docs/core_catalog/bindings/base_zlib.lm3#L1903)
- [`archive\inflateInit_`](../../docs/core_catalog/bindings/base_zlib.lm3#L1918)
- [`archive\inflateReset2`](../../docs/core_catalog/bindings/base_zlib.lm3#L1970) — Сбросить состояние распаковки с возможностью изменить обёртку и размер окна.
- [`archive\inflateResetKeep`](../../docs/core_catalog/bindings/base_zlib.lm3#L1983)
- [`archive\miniz__inflateReset`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1416)
- [`archive\mz_inflateInit`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1670)
- [`archive\mz_inflateInit2`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1682)
- [`archive\mz_inflateReset`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1695)
- [`archive\tinfl_decompressor_alloc`](../../docs/core_catalog/bindings/systems_miniz.lm3#L3055)
- [`archive\tinfl_decompressor_free`](../../docs/core_catalog/bindings/systems_miniz.lm3#L3066)
- [`archive\zlib__inflateReset`](../../docs/core_catalog/bindings/base_zlib.lm3#L1958) — Сбросить состояние распаковки как `inflateEnd` и `inflateInit`, сохранив выделенную внутреннюю память.

### Словари и подготовленные состояния

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcBuffer` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dst`, `dstCapacity`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `dctx`, `strm`, `ddict` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictStart`, `dictSize`, `dictionary`, `dictLength` | Входной словарь и его размер в байтах. В `deflateSetDictionary`/`inflateSetDictionary` читаются `dictionary` и `dictLength`; в `*GetDictionary` оба параметра принимают результат: байты текущего словаря и их число. |
| `srcSizePtr`, `dstSizePtr` | В LZ4F перед вызовом задают доступные входные байты и выходную ёмкость; после — использованные и записанные байты. |
| `originalSize`, `targetOutputSize`, `maxOutputSize`, `compressedSize` | В LZ4 `originalSize` — точный распакованный размер; `compressedSize` — размер сжатого входа. Частичные формы отдельно принимают желаемый выход `targetOutputSize` и его предел `maxOutputSize`. Все размеры — в байтах. |
| `decompressOptionsPtr` | Настройки текущего вызова LZ4F, включая обещание сохранять выходной буфер между вызовами при `stableDst`. |

- [`archive\LZ4F_decompress_usingDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1269)
- [`archive\LZ4_decompress_fast_usingDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1895)
- [`archive\LZ4_decompress_safe_partial_usingDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1958) — Выполнить `LZ4_decompress_safe_partial()` с указанным участком памяти ранее распакованных данных.
- [`archive\LZ4_decompress_safe_usingDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1976) — Распаковать данные со словарём как при `LZ4_setStreamDecode()` и `LZ4_decompress_safe_continue()`, без отдельного состояния `LZ4_streamDecode_t`.
- [`archive\ZSTD_decompressBegin_usingDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2900)
- [`archive\ZSTD_decompressBegin_usingDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2913)
- [`archive\ZSTD_decompress_usingDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3020) — Распаковать данные с подготовленным словарём.
- [`archive\ZSTD_decompress_usingDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3037) — Распаковать данные с известным словарём.
- [`archive\inflateGetDictionary`](../../docs/core_catalog/bindings/base_zlib.lm3#L1876)
- [`archive\inflateSetDictionary`](../../docs/core_catalog/bindings/base_zlib.lm3#L1995) — Инициализировать словарь распаковки заданной последовательностью несжатых байтов.

### Обработка последовательных порций

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcLen`, `in_buf`, `input` | Исходные данные и доступная длина в байтах. В Zstandard `input` хранит буфер, размер и текущую позицию `pos`, которую вызов обновляет. |
| `dst`, `dstCapacity`, `destLen`, `out_buf`, `output`, `dest` | Выходной буфер и его ёмкость в байтах. Zstandard обновляет `output.pos`. В `inflateCopy`/`deflateCopy` параметры `source` и `dest` обозначают исходный поток и место для копии его состояния. |
| `p`, `dctx`, `strm`, `hsd`, `LZ4_streamDecode`, `pStream`, `zds` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dictionary`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `input_size`, `output_size`, `srcPos`, `dstPos` | `srcPos` и `dstPos` — позиции чтения и записи в байтах; Zstandard обновляет их после вызова. `endOp` выбирает продолжение, flush или завершение. В Heatshrink `input_size` и `output_size` принимают число использованных и выданных байтов. |
| `alloc` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |
| `in_buf`, `size`, `out_buf`, `out_buf_size` | Heatshrink `sink` читает не более `size` байтов из `in_buf`; `poll` записывает не более `out_buf_size` байтов в `out_buf`. |
| `bits`, `value` | В `*Prime` значение `bits` задаёт число младших битов `value`, добавляемых в битовый буфер потока. |
| `srcFinished`, `finishMode`, `status` | XZ: `srcFinished` сообщает, что вход закончился; `finishMode` задаёт требование завершения. `status` принимает состояние декодера после обработки. |

- [`archive\LZ4_decompress_fast_continue`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1880)
- [`archive\LZ4_decompress_safe_continue`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1926) — Последовательно распаковывать зависимые блоки в потоковом режиме.
- [`archive\LZ4_setStreamDecode`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2201) — Подготовить контекст `LZ4_streamDecode_t` для многократного использования.
- [`archive\XzUnpacker_Code`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6042)
- [`archive\XzUnpacker_CodeFull`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6061)
- [`archive\XzUnpacker_Construct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6079)
- [`archive\XzUnpacker_IsBlockFinished`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6128)
- [`archive\XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6140)
- [`archive\XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6152)
- [`archive\XzUnpacker_SetOutBuf`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6164)
- [`archive\ZSTD_decompressBegin`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2888) — Подготовить декодер без внутреннего буфера к новому кадру без словаря.
- [`archive\ZSTD_decompressContinue`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2956) — Декодировать следующую часть кадра после `ZSTD_decompressBegin()` или его варианта со словарём.
- [`archive\ZSTD_decompressStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2988)
- [`archive\ZSTD_decompressStream_simpleArgs`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3002) — Вариант `ZSTD_decompressStream()` только с целочисленными аргументами.
- [`archive\heatshrink_decoder_finish`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L131)
- [`archive\heatshrink_decoder_poll`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L155)
- [`archive\heatshrink_decoder_sink`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L182)
- [`archive\inflateBackEnd`](../../docs/core_catalog/bindings/base_zlib.lm3#L1811) — Освободить всю память, выделенную `inflateBackInit()`.
- [`archive\inflateCodesUsed`](../../docs/core_catalog/bindings/base_zlib.lm3#L1839)
- [`archive\inflateCopy`](../../docs/core_catalog/bindings/base_zlib.lm3#L1851) — Полностью скопировать исходный поток в поток назначения.
- [`archive\inflatePrime`](../../docs/core_catalog/bindings/base_zlib.lm3#L1944) — Вставить биты во входной поток inflate.
- [`archive\miniz__inflateEnd`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1379)
- [`archive\mz_inflateEnd`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1658)
- [`archive\zlib__inflateEnd`](../../docs/core_catalog/bindings/base_zlib.lm3#L1864) — Освободить все динамически выделенные структуры данных потока.

<a id="example-capi_0789c79a656d9661"></a>
#### Пример: `archive\heatshrink_decoder_finish`

Проверка результата MORE у finish после sink сжатого потока с литералом A, но до poll.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_heatshrink\capi_0789c79a656d9661(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_hsd` | Сброшенный декодер с `window_sz2 = 8` и `lookahead_sz2 = 4`, успешно принявший оба байта `0xA0,0x80`; чтение выхода ещё не выполнялось. |

Условия примера:

- Используйте совпадающие параметры окна кодировщика и декодера. Байты содержат маркер литерала, ASCII `A` и завершающее заполнение нулями.
- Пример проверяет результат приёма данных и число принятых байтов. После проверки прочитайте весь выход и завершите декодирование до освобождения декодера.
- Пример владеет декодером и хранилищами его входа и выхода. `finish` не потребляет ожидающие байты.

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx#L53) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx#L85)

### Обработка готового блока

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcLen`, `srcSize`, `pSrc_buf`, `inStream`, `src_buf_len`, `srcBuffer` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dst`, `dest`, `destLen`, `dstCapacity`, `outStream`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `p`, `strm`, `dctx`, `pStream` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `props`, `propsSize` | Уровень, скорость и параметры формата. props/propsSize передают свойства LZMA, а preferences/params — настройки конкретного кодека. |
| `srcLen`, `finishMode`, `destLen`, `status`, `flush`, `srcSizePtr`, `dstSizePtr` | Указатели размеров сначала задают доступный вход и выходную ёмкость, затем получают использованные и записанные байты. `finishMode` задаёт требование завершения LZMA, `status` принимает состояние декодера; `flush` выбирает режим обработки zlib/miniz. |
| `alloc`, `progress`, `pPut_buf_func`, `pPut_buf_user` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |

- [`archive\LZ4F_decompress`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1252) — Постепенно распаковывать кадр LZ4 в предоставленные буферы.
- [`archive\LZ4_decompress_fast`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1866)
- [`archive\LZ4_decompress_safe`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1911)
- [`archive\LZ4_decompress_safe_partial`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1942) — Распаковать блок LZ4 из `src` размером `srcSize` в `dst` ёмкостью `dstCapacity`.
- [`archive\LZ4_favorDecompressionSpeed`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1993)
- [`archive\Lzma2DecMt_Decode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3883)
- [`archive\Lzma2DecMt_Read`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3933)
- [`archive\Lzma2Dec_DecodeToBuf`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3976)
- [`archive\Lzma2Dec_DecodeToDic`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3994)
- [`archive\Lzma2Dec_Parse`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4023)
- [`archive\Lzma2Decode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4039)
- [`archive\Lzma86_Decode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4164) — Декодировать данные из `src` в `dest`, обновив обработанные размеры `srcLen` и `destLen`; вернуть код успеха, ошибки данных, памяти, неподдерживаемого файла или нехватки входных байтов.
- [`archive\LzmaDec_DecodeToBuf`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4265)
- [`archive\LzmaDec_DecodeToDic`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4283)
- [`archive\LzmaDecode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4338)
- [`archive\MtDec_Code`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4891) — Вернуть `SZ_OK` либо преобразованный код неожиданной ошибки операции с потоками.
- [`archive\MtDec_Construct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4903)
- [`archive\MtDec_Destruct`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4915)
- [`archive\MtDec_GetCrossBuff`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4927)
- [`archive\MtDec_PrepareRead`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4939)
- [`archive\MtDec_Read`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4951)
- [`archive\Ppmd7a_DecodeSymbol`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5216)
- [`archive\Ppmd7z_DecodeSymbol`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5240)
- [`archive\SzAr_DecodeFolder`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5623)
- [`archive\XzDecMt_Decode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5896)
- [`archive\ZSTD_decompress`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2873) — Распаковать кадры; `compressedSize` должен точно охватывать целое число сжатых или пропускаемых кадров.
- [`archive\ZSTD_decompressBlock`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2927)
- [`archive\ZSTD_decompressDCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2972)
- [`archive\ZSTD_decompressionMargin`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3055) — Определить запас памяти для распаковки с перекрывающимися входным и выходным буферами.
- [`archive\inflateBack`](../../docs/core_catalog/bindings/base_zlib.lm3#L1795) — Распаковать сырой поток за один вызов с вводом и выводом через callback.
- [`archive\inflateGetHeader`](../../docs/core_catalog/bindings/base_zlib.lm3#L1890) — Сохранить сведения заголовка gzip в `gz_header`; запрос задаётся после инициализации или сброса и до первого `inflate()`.
- [`archive\inflateMark`](../../docs/core_catalog/bindings/base_zlib.lm3#L1932) — Вернуть два значения: одно в младших 16 битах, другое в оставшихся старших битах.
- [`archive\inflateSync`](../../docs/core_catalog/bindings/base_zlib.lm3#L2009)
- [`archive\inflateSyncPoint`](../../docs/core_catalog/bindings/base_zlib.lm3#L2021)
- [`archive\inflateUndermine`](../../docs/core_catalog/bindings/base_zlib.lm3#L2033)
- [`archive\inflateValidate`](../../docs/core_catalog/bindings/base_zlib.lm3#L2046)
- [`archive\miniz__inflate`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1366)
- [`archive\mz_inflate`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1645)
- [`archive\tinfl_decompress`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2990)
- [`archive\tinfl_decompress_mem_to_callback`](../../docs/core_catalog/bindings/systems_miniz.lm3#L3008)
- [`archive\tinfl_decompress_mem_to_heap`](../../docs/core_catalog/bindings/systems_miniz.lm3#L3024)
- [`archive\tinfl_decompress_mem_to_mem`](../../docs/core_catalog/bindings/systems_miniz.lm3#L3039)
- [`archive\zlib__inflate`](../../docs/core_catalog/bindings/base_zlib.lm3#L1782) — Распаковать максимально возможный объём до опустошения входного или заполнения выходного буфера.
- [`archive\LzmaUncompress`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4545)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
