# Распаковка

Распаковка — библиотеки heatshrink, LZ4, LZMA SDK, miniz, zlib и Zstandard.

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

<a id="purpose-decompression"></a>
## Распаковка

Декодер получает сжатые байты и доступный выходной буфер. Для потокового чтения сохраняют контекст между порциями, учитывают число использованных и полученных байтов и отдельно проверяют завершение потока.

### Преобразования и шифрование блоков

AES, BCJ2 и Delta преобразуют блоки своими алгоритмами; их состояние отделено от состояния кодека сжатия.

- `archive\AesCbc_Decode`
- `archive\AesCbc_Decode_HW`
- `archive\AesCbc_Decode_HW_256`
- `archive\Bcj2Dec_Decode`
- `archive\Bcj2Dec_Init`
- `archive\Delta_Decode`

### Оценка размеров и параметры

- `archive\LZ4_decoderRingBufferSize`
- `archive\Lzma2DecMtProps_Init`
- `archive\Lzma86_GetUnpackSize` — Получить размер распакованного потока в `unpackSize`; вернуть `SZ_OK` или `SZ_ERROR_INPUT_EOF` при ошибке заголовков.
- `archive\LzmaProps_Decode` — Декодировать свойства LZMA.
- `archive\SzAr_GetFolderUnpackSize`
- `archive\XzDecMtProps_Init`
- `archive\XzUnpacker_GetExtraSize` — Получить число неподтверждённых байтов в состоянии `XZ_STATE_STREAM_HEADER` или `XZ_STATE_STREAM_PADDING`.
- `archive\Xz_GetUnpackSize`
- `archive\Xzs_GetUnpackSize`
- `archive\ZSTD_decodingBufferSize_min`
- `archive\ZSTD_decompressBound` — Оценить размер распаковки последовательности кадров; `srcSize` должен точно заканчиваться на границе кадра.
- `archive\ZSTD_findDecompressedSize` — Оценить размер распаковки последовательности кадров; `srcSize` должен точно заканчиваться на границе кадра.
- `archive\ZSTD_getDecompressedSize`
- `archive\ZSTD_nextSrcSizeToDecompress`

### Создание, сброс и освобождение контекста

- `archive\LZ4F_createDecompressionContext` — Создать контекст `LZ4F_dctx`; `version` должен быть равен `LZ4F_VERSION`, а `dctxPtr` должен быть допустимым.
- `archive\LZ4F_createDecompressionContext_advanced`
- `archive\LZ4F_freeDecompressionContext`
- `archive\LZ4F_resetDecompressionContext` — После ошибки состояние контекста не определено; сбросить контекст распаковки.
- `archive\LZ4_createStreamDecode`
- `archive\LZ4_freeStreamDecode`
- `archive\Lzma2DecMt_Create`
- `archive\Lzma2DecMt_Destroy`
- `archive\Lzma2DecMt_Init`
- `archive\Lzma2Dec_Allocate`
- `archive\Lzma2Dec_AllocateProbs`
- `archive\Lzma2Dec_Init`
- `archive\LzmaDec_Allocate`
- `archive\LzmaDec_AllocateProbs`
- `archive\LzmaDec_Free`
- `archive\LzmaDec_FreeProbs`
- `archive\LzmaDec_Init`
- `archive\MtDecThread_FreeInBufs`
- `archive\Ppmd7a_RangeDec_Init`
- `archive\Ppmd7z_RangeDec_Init`
- `archive\XzDecMt_Create`
- `archive\XzDecMt_Destroy`
- `archive\XzUnpacker_Free`
- `archive\XzUnpacker_Init`
- `archive\heatshrink_decoder_alloc`
- `archive\heatshrink_decoder_free`
- `archive\heatshrink_decoder_reset`
- `archive\inflateBackInit_`
- `archive\inflateInit`
- `archive\inflateInit2`
- `archive\inflateInit2_`
- `archive\inflateInit_`
- `archive\inflateReset2` — Сбросить состояние распаковки с возможностью изменить обёртку и размер окна.
- `archive\inflateResetKeep`
- `archive\miniz__inflateReset`
- `archive\mz_inflateInit`
- `archive\mz_inflateInit2`
- `archive\mz_inflateReset`
- `archive\tinfl_decompressor_alloc`
- `archive\tinfl_decompressor_free`
- `archive\zlib__inflateReset` — Сбросить состояние распаковки как `inflateEnd` и `inflateInit`, сохранив выделенную внутреннюю память.

### Словари и подготовленные состояния

- `archive\LZ4F_decompress_usingDict`
- `archive\LZ4_decompress_fast_usingDict`
- `archive\LZ4_decompress_safe_partial_usingDict` — Выполнить `LZ4_decompress_safe_partial()` с указанным участком памяти ранее распакованных данных.
- `archive\LZ4_decompress_safe_usingDict` — Распаковать данные со словарём как при `LZ4_setStreamDecode()` и `LZ4_decompress_safe_continue()`, без отдельного состояния `LZ4_streamDecode_t`.
- `archive\ZSTD_decompressBegin_usingDDict`
- `archive\ZSTD_decompressBegin_usingDict`
- `archive\ZSTD_decompress_usingDDict` — Распаковать данные с подготовленным словарём.
- `archive\ZSTD_decompress_usingDict` — Распаковать данные с известным словарём.
- `archive\inflateGetDictionary`
- `archive\inflateSetDictionary` — Инициализировать словарь распаковки заданной последовательностью несжатых байтов.

### Обработка последовательных порций

- `archive\LZ4_decompress_fast_continue`
- `archive\LZ4_decompress_safe_continue` — Последовательно распаковывать зависимые блоки в потоковом режиме.
- `archive\LZ4_setStreamDecode` — Подготовить контекст `LZ4_streamDecode_t` для многократного использования.
- `archive\XzUnpacker_Code`
- `archive\XzUnpacker_CodeFull`
- `archive\XzUnpacker_Construct`
- `archive\XzUnpacker_IsBlockFinished`
- `archive\XzUnpacker_IsStreamWasFinished`
- `archive\XzUnpacker_PrepareToRandomBlockDecoding`
- `archive\XzUnpacker_SetOutBuf`
- `archive\ZSTD_decompressBegin` — Подготовить декодер без внутреннего буфера к новому кадру без словаря.
- `archive\ZSTD_decompressContinue` — Декодировать следующую часть кадра после `ZSTD_decompressBegin()` или его варианта со словарём.
- `archive\ZSTD_decompressStream`
- `archive\ZSTD_decompressStream_simpleArgs` — Вариант `ZSTD_decompressStream()` только с целочисленными аргументами.
- `archive\heatshrink_decoder_finish`
- `archive\heatshrink_decoder_poll`
- `archive\heatshrink_decoder_sink`
- `archive\inflateBackEnd` — Освободить всю память, выделенную `inflateBackInit()`.
- `archive\inflateCodesUsed`
- `archive\inflateCopy` — Полностью скопировать исходный поток в поток назначения.
- `archive\inflatePrime` — Вставить биты во входной поток inflate.
- `archive\miniz__inflateEnd`
- `archive\mz_inflateEnd`
- `archive\zlib__inflateEnd` — Освободить все динамически выделенные структуры данных потока.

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

- `archive\LZ4F_decompress` — Постепенно распаковывать кадр LZ4 в предоставленные буферы.
- `archive\LZ4_decompress_fast`
- `archive\LZ4_decompress_safe`
- `archive\LZ4_decompress_safe_partial` — Распаковать блок LZ4 из `src` размером `srcSize` в `dst` ёмкостью `dstCapacity`.
- `archive\LZ4_favorDecompressionSpeed`
- `archive\Lzma2DecMt_Decode`
- `archive\Lzma2DecMt_Read`
- `archive\Lzma2Dec_DecodeToBuf`
- `archive\Lzma2Dec_DecodeToDic`
- `archive\Lzma2Dec_Parse`
- `archive\Lzma2Decode`
- `archive\Lzma86_Decode` — Декодировать данные из `src` в `dest`, обновив обработанные размеры `srcLen` и `destLen`; вернуть код успеха, ошибки данных, памяти, неподдерживаемого файла или нехватки входных байтов.
- `archive\LzmaDec_DecodeToBuf`
- `archive\LzmaDec_DecodeToDic`
- `archive\LzmaDecode`
- `archive\MtDec_Code` — Вернуть `SZ_OK` либо преобразованный код неожиданной ошибки операции с потоками.
- `archive\MtDec_Construct`
- `archive\MtDec_Destruct`
- `archive\MtDec_GetCrossBuff`
- `archive\MtDec_PrepareRead`
- `archive\MtDec_Read`
- `archive\Ppmd7a_DecodeSymbol`
- `archive\Ppmd7z_DecodeSymbol`
- `archive\SzAr_DecodeFolder`
- `archive\XzDecMt_Decode`
- `archive\ZSTD_decompress` — Распаковать кадры; `compressedSize` должен точно охватывать целое число сжатых или пропускаемых кадров.
- `archive\ZSTD_decompressBlock`
- `archive\ZSTD_decompressDCtx`
- `archive\ZSTD_decompressionMargin` — Определить запас памяти для распаковки с перекрывающимися входным и выходным буферами.
- `archive\inflateBack` — Распаковать сырой поток за один вызов с вводом и выводом через callback.
- `archive\inflateGetHeader` — Сохранить сведения заголовка gzip в `gz_header`; запрос задаётся после инициализации или сброса и до первого `inflate()`.
- `archive\inflateMark` — Вернуть два значения: одно в младших 16 битах, другое в оставшихся старших битах.
- `archive\inflateSync`
- `archive\inflateSyncPoint`
- `archive\inflateUndermine`
- `archive\inflateValidate`
- `archive\miniz__inflate`
- `archive\mz_inflate`
- `archive\tinfl_decompress`
- `archive\tinfl_decompress_mem_to_callback`
- `archive\tinfl_decompress_mem_to_heap`
- `archive\tinfl_decompress_mem_to_mem`
- `archive\zlib__inflate` — Распаковать максимально возможный объём до опустошения входного или заполнения выходного буфера.
- `archive\LzmaUncompress`

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
