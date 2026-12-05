# Dictionaries and stream options

Dictionaries and stream options — the LZ4, LZMA SDK, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_zstd.lm3) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_zlib.lm3) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) | Fast lossless block compression. |

<a id="purpose-dictionaries"></a>
## Dictionaries and stream options

Prepare a dictionary for the chosen format, then pass it to the encoder or decoder. Frame options, compression level and context are separate settings; check results using that family's error convention.

### Dictionary training and identification

| Arguments | Purpose and use |
| --- | --- |
| `samplesBuffer`, `samplesSizes`, `nbSamples` | Training samples are concatenated in `samplesBuffer`. `samplesSizes` stores each sample’s byte length; `nbSamples` is the sample count. |
| `dictBuffer`, `dictBufferCapacity` | In `trainFromBuffer*`, the buffer receives the trained dictionary and capacity is in bytes. In `getDictID`/`getDictHeaderSize`, the same parameter instead denotes an existing input dictionary. |
| `dstDictBuffer`, `maxDictSize`, `dictContent`, `dictContentSize` | `finalizeDictionary` reads prepared `dictContent` bytes and writes a finished dictionary to `dstDictBuffer`. Content size and output capacity are bytes; `addEntropyTablesFromBuffer` extends the dictionary in `dictBuffer` itself. |
| `parameters` | Settings for the selected training algorithm. `optimizeTrainFromBuffer*` takes a mutable structure and also writes the selected settings back to it. |
| `dict`, `dictSize`, `cdict`, `ddict` | An ID query reads dictionary bytes from `dict`/`dictBuffer` with `dictSize`, or reads a prepared `cdict`/`ddict` object. |
| `src`, `srcSize`, `errorCode` | `src` and `srcSize` supply a frame and its available bytes for reading the dictionary ID. `errorCode` is a returned result to check with `ZDICT_isError` or convert to an error message. |

- [`archive\ZDICT_addEntropyTablesFromBuffer`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1650)
- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1667) — Given a custom content as a basis for dictionary, and a set of samples, finalize dictionary by adding headers and statistics according to the zstd dictionary format.
- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1686)
- [`archive\ZDICT_getDictID`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1699)
- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1712)
- [`archive\ZDICT_isError`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1523)
- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1724)
- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1741)
- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1758) — Train a dictionary from an array of samples.
- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1774) — Train a dictionary from an array of samples using the COVER algorithm.
- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1791) — Train a dictionary from an array of samples using a modified version of COVER algorithm.
- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1808) — Train a dictionary from an array of samples.
- [`archive\ZSTD_getDictID_fromCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3372)
- [`archive\ZSTD_getDictID_fromDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3384)
- [`archive\ZSTD_getDictID_fromDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3396)
- [`archive\ZSTD_getDictID_fromFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3409)

### Preparing and attaching dictionaries

| Arguments | Meaning and use |
| --- | --- |
| `cctx`, `dctx`, `cdict`, `ddict`, `streamPtr`, `zcs`, `streamHCPtr`, `zds` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dictSize`, `dict`, `dictBuffer`, `dictionary` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `customMem` | Allocators, a progress handler or a data-transfer callback. Supply callback state together with its handler. |
| `dictLoadMethod`, `dictContentType`, `workspace`, `workspaceSize`, `safeBuffer`, `maxDictSize` | The load mode distinguishes copying from referencing; content type distinguishes a prepared dictionary from raw bytes. workspace and safeBuffer supply explicitly sized storage. |

- [`archive\LZ4F_createCDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1161)
- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1174)
- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1303)
- [`archive\LZ4_attach_HC_dictionary`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1594)
- [`archive\LZ4_attach_dictionary`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1607)
- [`archive\LZ4_loadDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2068) — Use this function to reference a static dictionary into LZ4_stream_t.
- [`archive\LZ4_loadDictHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2082)
- [`archive\LZ4_loadDictSlow`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2096) — v1.10.0+ Same as LZ4_loadDict(), but uses a bit more cpu to reference the dictionary content more thoroughly.
- [`archive\LZ4_saveDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2160) — If last 64KB data cannot be guaranteed to remain available at its current memory location, save it into a safer place (char* safeBuffer).
- [`archive\LZ4_saveDictHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2174) — save history content (up to 64 KB) into a user-provided buffer @param safeBuffer.
- [`archive\ZSTD_CCtx_loadDictionary`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1919)
- [`archive\ZSTD_CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1933)
- [`archive\ZSTD_CCtx_refCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1963)
- [`archive\ZSTD_DCtx_loadDictionary`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2124)
- [`archive\ZSTD_DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2138)
- [`archive\ZSTD_DCtx_refDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2168)
- [`archive\ZSTD_createCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2663) — When compressing multiple messages or blocks using the same dictionary, it's recommended to digest the dictionary only once, since it's a costly operation.
- [`archive\ZSTD_createCDict_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2677)
- [`archive\ZSTD_createCDict_advanced2`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2694)
- [`archive\ZSTD_createDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2771) — Create a digested dictionary, ready to start decompression operation without startup delay. dictBuffer can be released after DDict creation, as its content is copied inside DDict.
- [`archive\ZSTD_createDDict_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2784)
- [`archive\ZSTD_estimateCDictSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1577) — ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() will bet that src size is relatively "small", and content is copied, like ZSTD_createCDict().
- [`archive\ZSTD_estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3105)
- [`archive\ZSTD_estimateDDictSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3143)
- [`archive\ZSTD_freeCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3245) — Function frees memory allocated by ZSTD_createCDict().
- [`archive\ZSTD_freeDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3281) — Function frees memory allocated with ZSTD_createDDict() If a NULL pointer is passed, no operation is performed.
- [`archive\ZSTD_initCStream_usingCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3569)
- [`archive\ZSTD_initCStream_usingCDict_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3582)
- [`archive\ZSTD_initCStream_usingDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3597)
- [`archive\ZSTD_initDStream_usingDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3624)
- [`archive\ZSTD_initDStream_usingDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3637)
- [`archive\ZSTD_initStaticCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3664)
- [`archive\ZSTD_initStaticDDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3708)
- [`archive\ZSTD_sizeof_CDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3882)
- [`archive\ZSTD_sizeof_DDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3918)
- [`archive\ZSTD_CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1949) — Same as ZSTD_CCtx_loadDictionary(), but dictionary content is referenced, instead of being copied into CCtx.
- [`archive\ZSTD_DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2154) — Same as ZSTD_DCtx_loadDictionary(), but references `dict` content instead of copying it into `dctx`.
- [`archive\ZSTD_createCDict_byReference`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2711) — Create a digested dictionary for compression Dictionary content is just referenced, not duplicated.
- [`archive\ZSTD_createDDict_byReference`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2800)

### Frame and block information

| Arguments | Meaning and use |
| --- | --- |
| `src`, `srcSize`, `srcBuffer`, `inStream` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dstCapacity`, `dst`, `dstBuffer` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `p`, `cctx`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dict`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `zfhPtr`, `magicVariant`, `frameInfoPtr`, `frameInfo`, `header`, `headerSizeRes`, `blockSizeID`, `format` | Frame/header information filled by the reader; block-size identifiers and header variants select the required mode. |

- [`archive\LZ4F_flush`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1288) — When data must be generated and sent immediately, without waiting for a block to be completely filled, it's possible to call LZ4_flush().
- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1339)
- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1375) — This function extracts frame parameters (max blockSize, dictID, etc.).
- [`archive\LZ4F_headerSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1390) — v1.9.0+ Provide the header size of a frame starting at `src`. `srcSize` must be >= LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH, which is enough to decode the header length.
- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1480)
- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4769)
- [`archive\XzBlock_Parse`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5803)
- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5816)
- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6347)
- [`archive\ZSTD_estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3156)
- [`archive\ZSTD_frameHeaderSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3208) — srcSize must be large enough, aka >= ZSTD_FRAMEHEADERSIZE_PREFIX.
- [`archive\ZSTD_getBlockSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3333)
- [`archive\ZSTD_getFrameContentSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3458)
- [`archive\ZSTD_getFrameHeader`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3471)
- [`archive\ZSTD_getFrameHeader_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3485) — same as ZSTD_getFrameHeader(), with added capability to select a format (like ZSTD_f_zstd1_magicless)
- [`archive\ZSTD_getFrameProgression`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3500) — tells how much data has been ingested (read from input) consumed (input actually compressed) and produced (output) for current frame.
- [`archive\ZSTD_insertBlock`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3738)
- [`archive\ZSTD_isFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3752) — Tells if the content of `buffer` starts with a valid Frame Identifier.
- [`archive\ZSTD_isSkippableFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3765) — Tells if the content of `buffer` starts with a valid Frame Identifier for a skippable frame.
- [`archive\ZSTD_mergeBlockDelimiters`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3778) — Given an array of ZSTD_Sequence, remove all sequences that represent block delimiters/last literals by merging them into the literals of the next sequence.
- [`archive\ZSTD_readSkippableFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3815) — Retrieves the content of a zstd skippable frame starting at @src, and writes it to @dst buffer.
- [`archive\ZSTD_writeSkippableFrame`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3965) — Generates a zstd skippable frame containing data given by src, and writes it to dst buffer.

### Error codes and messages

| Arguments | Meaning and use |
| --- | --- |
| `code`, `functionResult` | An operation result or extracted error code, checked or converted to an error name by the matching LZ4/Zstandard family. |

- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1351)
- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1363)
- [`archive\LZ4F_isError`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1403)

### Parameters, memory and versions

| Arguments | Meaning and use |
| --- | --- |
| `srcSize` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `cctx`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `prefix`, `prefixSize`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `params`, `param`, `value`, `compressionLevel`, `cctxParams`, `cParams`, `cparams`, `fparams` | A parameter set, the parameter identifier and its value. Compression, frame and decompression settings use different types. |

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1009) — Context size inspection : v1.11.0+ These functions return the total memory footprint of the provided context.
- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1240)
- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/systems_lz4.lm3#L955)
- [`archive\LZ4F_getVersion`](../../docs/core_catalog/bindings/systems_lz4.lm3#L961)
- [`archive\ZSTD_CCtxParams_getParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1825)
- [`archive\ZSTD_CCtxParams_init`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1839) — Initializes the compression parameters of cctxParams according to compression level.
- [`archive\ZSTD_CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1852) — Initializes the compression and frame parameters of cctxParams according to params.
- [`archive\ZSTD_CCtxParams_reset`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1879) — Reset params to default values.
- [`archive\ZSTD_CCtxParams_setParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1891)
- [`archive\ZSTD_CCtx_getParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1905) — Get the requested compression parameter value, selected by enum ZSTD_cParameter, and store it into int* value.
- [`archive\ZSTD_CCtx_refPrefix`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1976)
- [`archive\ZSTD_CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1990) — Same as ZSTD_CCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?)
- [`archive\ZSTD_CCtx_setCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2031) — Set all parameters provided within cparams into the working cctx.
- [`archive\ZSTD_CCtx_setFParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2044) — Set all parameters provided within fparams into the working cctx.
- [`archive\ZSTD_CCtx_setParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2057) — Set one compression parameter, selected by enum ZSTD_cParameter.
- [`archive\ZSTD_CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2071) — Apply a set of ZSTD_CCtx_params to the compression context.
- [`archive\ZSTD_CCtx_setParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2084) — Set all parameters provided within params into the working cctx.
- [`archive\ZSTD_DCtx_getParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2110) — Get the requested decompression parameter value, selected by enum ZSTD_dParameter, and store it into int* value.
- [`archive\ZSTD_DCtx_refPrefix`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2181)
- [`archive\ZSTD_DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2195) — Same as ZSTD_DCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?).
- [`archive\ZSTD_DCtx_setFormat`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2223)
- [`archive\ZSTD_DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2236) — Refuses allocating internal buffers for frames requiring a window size larger than provided limit.
- [`archive\ZSTD_DCtx_setParameter`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2249) — Set one compression parameter, selected by enum ZSTD_dParameter.
- [`archive\ZSTD_adjustCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2263) — optimize params for a given `srcSize` and `dictSize`. `srcSize` can be unknown, in which case use ZSTD_CONTENTSIZE_UNKNOWN. `dictSize` must be `0` when there is no dictionary. cPar can be invalid : all parameters will be clamped within valid range in the @return struct.
- [`archive\ZSTD_cParam_getBounds`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2277) — All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.
- [`archive\ZSTD_checkCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2289) — Ensure param values remain within authorized range.
- [`archive\ZSTD_createCCtxParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2640)
- [`archive\ZSTD_dParam_getBounds`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2848) — All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.
- [`archive\ZSTD_estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3081)
- [`archive\ZSTD_estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3093)
- [`archive\ZSTD_estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3119)
- [`archive\ZSTD_estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3131)
- [`archive\ZSTD_freeCCtxParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3233)
- [`archive\ZSTD_getCParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3345)
- [`archive\ZSTD_getParams`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3512) — same as ZSTD_getCParams(), but @return a full `ZSTD_parameters` object instead of sub-component `ZSTD_compressionParameters`.
- [`archive\gzsetparams`](../../docs/core_catalog/bindings/base_zlib.lm3#L1703) — Dynamically update the compression level and strategy for file.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
