# Распаковка

Распаковка — библиотеки heatshrink, LZ4, LZMA SDK, miniz, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx) |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_zstd.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_zstd.lmx) |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_zlib.lm3) | [Каталог](../../docs/core_catalog/catalog/base_zlib.lmx) |
| heatshrink | [Справка](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx) |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_lz4.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_lz4.lmx) |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_miniz.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_miniz.lmx) |

<a id="purpose-decompression"></a>
## Распаковка

- [`archive\AesCbc_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L92)
- [`archive\AesCbc_Decode_HW`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L93)
- [`archive\AesCbc_Decode_HW_256`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L94)
- [`archive\Bcj2Dec_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L111)
- [`archive\Bcj2Dec_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L112)
- [`archive\Delta_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L172)
- [`archive\LZ4F_createDecompressionContext`](../../docs/core_catalog/catalog/systems_lz4.lmx#L80) — Создать контекст `LZ4F_dctx`; `version` должен быть равен `LZ4F_VERSION`, а `dctxPtr` должен быть допустимым.
- [`archive\LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/catalog/systems_lz4.lmx#L81)
- [`archive\LZ4F_decompress`](../../docs/core_catalog/catalog/systems_lz4.lmx#L83) — Постепенно распаковывать кадр LZ4 в предоставленные буферы.
- [`archive\LZ4F_decompress_usingDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L84)
- [`archive\LZ4F_freeDecompressionContext`](../../docs/core_catalog/catalog/systems_lz4.lmx#L88)
- [`archive\LZ4F_resetDecompressionContext`](../../docs/core_catalog/catalog/systems_lz4.lmx#L101) — После ошибки состояние контекста не определено; сбросить контекст распаковки.
- [`archive\LZ4_createStreamDecode`](../../docs/core_catalog/catalog/systems_lz4.lmx#L135)
- [`archive\LZ4_decoderRingBufferSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L137)
- [`archive\LZ4_decompress_fast`](../../docs/core_catalog/catalog/systems_lz4.lmx#L138)
- [`archive\LZ4_decompress_fast_continue`](../../docs/core_catalog/catalog/systems_lz4.lmx#L139)
- [`archive\LZ4_decompress_fast_usingDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L140)
- [`archive\LZ4_decompress_safe`](../../docs/core_catalog/catalog/systems_lz4.lmx#L141)
- [`archive\LZ4_decompress_safe_continue`](../../docs/core_catalog/catalog/systems_lz4.lmx#L142) — Последовательно распаковывать зависимые блоки в потоковом режиме.
- [`archive\LZ4_decompress_safe_partial`](../../docs/core_catalog/catalog/systems_lz4.lmx#L143) — Распаковать блок LZ4 из `src` размером `srcSize` в `dst` ёмкостью `dstCapacity`.
- [`archive\LZ4_decompress_safe_partial_usingDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L144) — Выполнить `LZ4_decompress_safe_partial()` с указанным участком памяти ранее распакованных данных.
- [`archive\LZ4_decompress_safe_usingDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L145) — Распаковать данные со словарём как при `LZ4_setStreamDecode()` и `LZ4_decompress_safe_continue()`, без отдельного состояния `LZ4_streamDecode_t`.
- [`archive\LZ4_favorDecompressionSpeed`](../../docs/core_catalog/catalog/systems_lz4.lmx#L146)
- [`archive\LZ4_freeStreamDecode`](../../docs/core_catalog/catalog/systems_lz4.lmx#L148)
- [`archive\LZ4_setStreamDecode`](../../docs/core_catalog/catalog/systems_lz4.lmx#L162) — Подготовить контекст `LZ4_streamDecode_t` для многократного использования.
- [`archive\Lzma2DecMtProps_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L250)
- [`archive\Lzma2DecMt_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L251)
- [`archive\Lzma2DecMt_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L252)
- [`archive\Lzma2DecMt_Destroy`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L253)
- [`archive\Lzma2DecMt_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L254)
- [`archive\Lzma2DecMt_Read`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L255)
- [`archive\Lzma2Dec_Allocate`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L256)
- [`archive\Lzma2Dec_AllocateProbs`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L257)
- [`archive\Lzma2Dec_DecodeToBuf`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L260)
- [`archive\Lzma2Dec_DecodeToDic`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L261)
- [`archive\Lzma2Dec_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L265)
- [`archive\Lzma2Dec_Parse`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L266)
- [`archive\Lzma2Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L267)
- [`archive\Lzma86_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L276) — Декодировать данные из `src` в `dest`, обновив обработанные размеры `srcLen` и `destLen`; вернуть код успеха, ошибки данных, памяти, неподдерживаемого файла или нехватки входных байтов.
- [`archive\Lzma86_GetUnpackSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L278) — Получить размер распакованного потока в `unpackSize`; вернуть `SZ_OK` или `SZ_ERROR_INPUT_EOF` при ошибке заголовков.
- [`archive\LzmaDec_Allocate`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L280)
- [`archive\LzmaDec_AllocateProbs`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L281)
- [`archive\LzmaDec_DecodeToBuf`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L284)
- [`archive\LzmaDec_DecodeToDic`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L285)
- [`archive\LzmaDec_Free`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L286)
- [`archive\LzmaDec_FreeProbs`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L287)
- [`archive\LzmaDec_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L288)
- [`archive\LzmaDecode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L289)
- [`archive\LzmaProps_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L302) — Декодировать свойства LZMA.
- [`archive\MtDecThread_FreeInBufs`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L347)
- [`archive\MtDec_Code`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L348) — Вернуть `SZ_OK` либо преобразованный код неожиданной ошибки операции с потоками.
- [`archive\MtDec_Construct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L349)
- [`archive\MtDec_Destruct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L350)
- [`archive\MtDec_GetCrossBuff`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L351)
- [`archive\MtDec_PrepareRead`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L352)
- [`archive\MtDec_Read`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L353)
- [`archive\Ppmd7a_DecodeSymbol`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L389)
- [`archive\Ppmd7a_RangeDec_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L390)
- [`archive\Ppmd7z_DecodeSymbol`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L392)
- [`archive\Ppmd7z_RangeDec_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L396)
- [`archive\SzAr_DecodeFolder`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L457)
- [`archive\SzAr_GetFolderUnpackSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L458)
- [`archive\XzDecMtProps_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L492)
- [`archive\XzDecMt_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L493)
- [`archive\XzDecMt_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L494)
- [`archive\XzDecMt_Destroy`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L495)
- [`archive\XzUnpacker_Code`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L508)
- [`archive\XzUnpacker_CodeFull`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L509)
- [`archive\XzUnpacker_Construct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L510)
- [`archive\XzUnpacker_Free`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L511)
- [`archive\XzUnpacker_GetExtraSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L512) — Получить число неподтверждённых байтов в состоянии `XZ_STATE_STREAM_HEADER` или `XZ_STATE_STREAM_PADDING`.
- [`archive\XzUnpacker_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L514)
- [`archive\XzUnpacker_IsBlockFinished`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L515)
- [`archive\XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L516)
- [`archive\XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L517)
- [`archive\XzUnpacker_SetOutBuf`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L518)
- [`archive\Xz_GetUnpackSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L526)
- [`archive\Xzs_GetUnpackSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L536)
- [`archive\ZSTD_decodingBufferSize_min`](../../docs/core_catalog/catalog/archives_zstd.lmx#L155)
- [`archive\ZSTD_decompress`](../../docs/core_catalog/catalog/archives_zstd.lmx#L156) — Распаковать кадры; `compressedSize` должен точно охватывать целое число сжатых или пропускаемых кадров.
- [`archive\ZSTD_decompressBegin`](../../docs/core_catalog/catalog/archives_zstd.lmx#L157) — Подготовить декодер без внутреннего буфера к новому кадру без словаря.
- [`archive\ZSTD_decompressBegin_usingDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L158)
- [`archive\ZSTD_decompressBegin_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L159)
- [`archive\ZSTD_decompressBlock`](../../docs/core_catalog/catalog/archives_zstd.lmx#L160)
- [`archive\ZSTD_decompressBound`](../../docs/core_catalog/catalog/archives_zstd.lmx#L161) — Оценить размер распаковки последовательности кадров; `srcSize` должен точно заканчиваться на границе кадра.
- [`archive\ZSTD_decompressContinue`](../../docs/core_catalog/catalog/archives_zstd.lmx#L162) — Декодировать следующую часть кадра после `ZSTD_decompressBegin()` или его варианта со словарём.
- [`archive\ZSTD_decompressDCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L163)
- [`archive\ZSTD_decompressStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L164)
- [`archive\ZSTD_decompressStream_simpleArgs`](../../docs/core_catalog/catalog/archives_zstd.lmx#L165) — Вариант `ZSTD_decompressStream()` только с целочисленными аргументами.
- [`archive\ZSTD_decompress_usingDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L166) — Распаковать данные с подготовленным словарём.
- [`archive\ZSTD_decompress_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L167) — Распаковать данные с известным словарём.
- [`archive\ZSTD_decompressionMargin`](../../docs/core_catalog/catalog/archives_zstd.lmx#L168) — Определить запас памяти для распаковки с перекрывающимися входным и выходным буферами.
- [`archive\ZSTD_findDecompressedSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L183) — Оценить размер распаковки последовательности кадров; `srcSize` должен точно заканчиваться на границе кадра.
- [`archive\ZSTD_getDecompressedSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L199)
- [`archive\ZSTD_nextSrcSizeToDecompress`](../../docs/core_catalog/catalog/archives_zstd.lmx#L236)
- [`archive\heatshrink_decoder_alloc`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L48)
- [`archive\heatshrink_decoder_finish`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L49)
- [`archive\heatshrink_decoder_free`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L50)
- [`archive\heatshrink_decoder_poll`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L51)
- [`archive\heatshrink_decoder_reset`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L52)
- [`archive\heatshrink_decoder_sink`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L53)
- [`archive\inflateBack`](../../docs/core_catalog/catalog/base_zlib.lmx#L133) — Распаковать сырой поток за один вызов с вводом и выводом через callback.
- [`archive\inflateBackEnd`](../../docs/core_catalog/catalog/base_zlib.lmx#L134) — Освободить всю память, выделенную `inflateBackInit()`.
- [`archive\inflateBackInit_`](../../docs/core_catalog/catalog/base_zlib.lmx#L136)
- [`archive\inflateCodesUsed`](../../docs/core_catalog/catalog/base_zlib.lmx#L137)
- [`archive\inflateCopy`](../../docs/core_catalog/catalog/base_zlib.lmx#L138) — Полностью скопировать исходный поток в поток назначения.
- [`archive\inflateGetDictionary`](../../docs/core_catalog/catalog/base_zlib.lmx#L140)
- [`archive\inflateGetHeader`](../../docs/core_catalog/catalog/base_zlib.lmx#L141) — Сохранить сведения заголовка gzip в `gz_header`; запрос задаётся после инициализации или сброса и до первого `inflate()`.
- [`archive\inflateInit`](../../docs/core_catalog/catalog/systems_miniz.lmx#L80)
- [`archive\inflateInit2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L81)
- [`archive\inflateInit2_`](../../docs/core_catalog/catalog/base_zlib.lmx#L144)
- [`archive\inflateInit_`](../../docs/core_catalog/catalog/base_zlib.lmx#L145)
- [`archive\inflateMark`](../../docs/core_catalog/catalog/base_zlib.lmx#L146) — Вернуть два значения: одно в младших 16 битах, другое в оставшихся старших битах.
- [`archive\inflatePrime`](../../docs/core_catalog/catalog/base_zlib.lmx#L147) — Вставить биты во входной поток inflate.
- [`archive\inflateReset2`](../../docs/core_catalog/catalog/base_zlib.lmx#L149) — Сбросить состояние распаковки с возможностью изменить обёртку и размер окна.
- [`archive\inflateResetKeep`](../../docs/core_catalog/catalog/base_zlib.lmx#L150)
- [`archive\inflateSetDictionary`](../../docs/core_catalog/catalog/base_zlib.lmx#L151) — Инициализировать словарь распаковки заданной последовательностью несжатых байтов.
- [`archive\inflateSync`](../../docs/core_catalog/catalog/base_zlib.lmx#L152)
- [`archive\inflateSyncPoint`](../../docs/core_catalog/catalog/base_zlib.lmx#L153)
- [`archive\inflateUndermine`](../../docs/core_catalog/catalog/base_zlib.lmx#L154)
- [`archive\inflateValidate`](../../docs/core_catalog/catalog/base_zlib.lmx#L155)
- [`archive\miniz__inflate`](../../docs/core_catalog/catalog/systems_miniz.lmx#L78)
- [`archive\miniz__inflateEnd`](../../docs/core_catalog/catalog/systems_miniz.lmx#L79)
- [`archive\miniz__inflateReset`](../../docs/core_catalog/catalog/systems_miniz.lmx#L82)
- [`archive\mz_inflate`](../../docs/core_catalog/catalog/systems_miniz.lmx#L104)
- [`archive\mz_inflateEnd`](../../docs/core_catalog/catalog/systems_miniz.lmx#L105)
- [`archive\mz_inflateInit`](../../docs/core_catalog/catalog/systems_miniz.lmx#L106)
- [`archive\mz_inflateInit2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L107)
- [`archive\mz_inflateReset`](../../docs/core_catalog/catalog/systems_miniz.lmx#L108)
- [`archive\tinfl_decompress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L205)
- [`archive\tinfl_decompress_mem_to_callback`](../../docs/core_catalog/catalog/systems_miniz.lmx#L206)
- [`archive\tinfl_decompress_mem_to_heap`](../../docs/core_catalog/catalog/systems_miniz.lmx#L207)
- [`archive\tinfl_decompress_mem_to_mem`](../../docs/core_catalog/catalog/systems_miniz.lmx#L208)
- [`archive\tinfl_decompressor_alloc`](../../docs/core_catalog/catalog/systems_miniz.lmx#L209)
- [`archive\tinfl_decompressor_free`](../../docs/core_catalog/catalog/systems_miniz.lmx#L210)
- [`archive\zlib__inflate`](../../docs/core_catalog/catalog/base_zlib.lmx#L132) — Распаковать максимально возможный объём до опустошения входного или заполнения выходного буфера.
- [`archive\zlib__inflateEnd`](../../docs/core_catalog/catalog/base_zlib.lmx#L139) — Освободить все динамически выделенные структуры данных потока.
- [`archive\zlib__inflateReset`](../../docs/core_catalog/catalog/base_zlib.lmx#L148) — Сбросить состояние распаковки как `inflateEnd` и `inflateInit`, сохранив выделенную внутреннюю память.

<a id="example-capi_0789c79a656d9661"></a>
### Пример: `archive\heatshrink_decoder_finish`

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

[Пример и проверка результата](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
