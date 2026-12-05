# Dictionaries and stream options

Dictionaries and stream options — the LZ4, LZMA SDK, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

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

- `archive\ZDICT_addEntropyTablesFromBuffer`
- `archive\ZDICT_finalizeDictionary` — Given a custom content as a basis for dictionary, and a set of samples, finalize dictionary by adding headers and statistics according to the zstd dictionary format.
- `archive\ZDICT_getDictHeaderSize`
- `archive\ZDICT_getDictID`
- `archive\ZDICT_getErrorName`
- `archive\ZDICT_isError`
- `archive\ZDICT_optimizeTrainFromBuffer_cover`
- `archive\ZDICT_optimizeTrainFromBuffer_fastCover`
- `archive\ZDICT_trainFromBuffer` — Train a dictionary from an array of samples.
- `archive\ZDICT_trainFromBuffer_cover` — Train a dictionary from an array of samples using the COVER algorithm.
- `archive\ZDICT_trainFromBuffer_fastCover` — Train a dictionary from an array of samples using a modified version of COVER algorithm.
- `archive\ZDICT_trainFromBuffer_legacy` — Train a dictionary from an array of samples.
- `archive\ZSTD_getDictID_fromCDict`
- `archive\ZSTD_getDictID_fromDDict`
- `archive\ZSTD_getDictID_fromDict`
- `archive\ZSTD_getDictID_fromFrame`

### Preparing and attaching dictionaries

- `archive\LZ4F_createCDict`
- `archive\LZ4F_createCDict_advanced`
- `archive\LZ4F_freeCDict`
- `archive\LZ4_attach_HC_dictionary`
- `archive\LZ4_attach_dictionary`
- `archive\LZ4_loadDict` — Use this function to reference a static dictionary into LZ4_stream_t.
- `archive\LZ4_loadDictHC`
- `archive\LZ4_loadDictSlow` — v1.10.0+ Same as LZ4_loadDict(), but uses a bit more cpu to reference the dictionary content more thoroughly.
- `archive\LZ4_saveDict` — If last 64KB data cannot be guaranteed to remain available at its current memory location, save it into a safer place (char* safeBuffer).
- `archive\LZ4_saveDictHC` — save history content (up to 64 KB) into a user-provided buffer @param safeBuffer.
- `archive\ZSTD_CCtx_loadDictionary`
- `archive\ZSTD_CCtx_loadDictionary_advanced`
- `archive\ZSTD_CCtx_refCDict`
- `archive\ZSTD_DCtx_loadDictionary`
- `archive\ZSTD_DCtx_loadDictionary_advanced`
- `archive\ZSTD_DCtx_refDDict`
- `archive\ZSTD_createCDict` — When compressing multiple messages or blocks using the same dictionary, it's recommended to digest the dictionary only once, since it's a costly operation.
- `archive\ZSTD_createCDict_advanced`
- `archive\ZSTD_createCDict_advanced2`
- `archive\ZSTD_createDDict` — Create a digested dictionary, ready to start decompression operation without startup delay. dictBuffer can be released after DDict creation, as its content is copied inside DDict.
- `archive\ZSTD_createDDict_advanced`
- `archive\ZSTD_estimateCDictSize` — ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() will bet that src size is relatively "small", and content is copied, like ZSTD_createCDict().
- `archive\ZSTD_estimateCDictSize_advanced`
- `archive\ZSTD_estimateDDictSize`
- `archive\ZSTD_freeCDict` — Function frees memory allocated by ZSTD_createCDict().
- `archive\ZSTD_freeDDict` — Function frees memory allocated with ZSTD_createDDict() If a NULL pointer is passed, no operation is performed.
- `archive\ZSTD_initCStream_usingCDict`
- `archive\ZSTD_initCStream_usingCDict_advanced`
- `archive\ZSTD_initCStream_usingDict`
- `archive\ZSTD_initDStream_usingDDict`
- `archive\ZSTD_initDStream_usingDict`
- `archive\ZSTD_initStaticCDict`
- `archive\ZSTD_initStaticDDict`
- `archive\ZSTD_sizeof_CDict`
- `archive\ZSTD_sizeof_DDict`
- `archive\ZSTD_CCtx_loadDictionary_byReference` — Same as ZSTD_CCtx_loadDictionary(), but dictionary content is referenced, instead of being copied into CCtx.
- `archive\ZSTD_DCtx_loadDictionary_byReference` — Same as ZSTD_DCtx_loadDictionary(), but references `dict` content instead of copying it into `dctx`.
- `archive\ZSTD_createCDict_byReference` — Create a digested dictionary for compression Dictionary content is just referenced, not duplicated.
- `archive\ZSTD_createDDict_byReference`

### Frame and block information

- `archive\LZ4F_flush` — When data must be generated and sent immediately, without waiting for a block to be completely filled, it's possible to call LZ4_flush().
- `archive\LZ4F_getBlockSize`
- `archive\LZ4F_getFrameInfo` — This function extracts frame parameters (max blockSize, dictID, etc.).
- `archive\LZ4F_headerSize` — v1.9.0+ Provide the header size of a frame starting at `src`. `srcSize` must be >= LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH, which is enough to decode the header length.
- `archive\LZ4F_resumeFrame`
- `archive\MatchFinder_MoveBlock`
- `archive\XzBlock_Parse`
- `archive\XzBlock_ReadHeader`
- `archive\Xzs_GetNumBlocks`
- `archive\ZSTD_estimateDStreamSize_fromFrame`
- `archive\ZSTD_frameHeaderSize` — srcSize must be large enough, aka >= ZSTD_FRAMEHEADERSIZE_PREFIX.
- `archive\ZSTD_getBlockSize`
- `archive\ZSTD_getFrameContentSize`
- `archive\ZSTD_getFrameHeader`
- `archive\ZSTD_getFrameHeader_advanced` — same as ZSTD_getFrameHeader(), with added capability to select a format (like ZSTD_f_zstd1_magicless)
- `archive\ZSTD_getFrameProgression` — tells how much data has been ingested (read from input) consumed (input actually compressed) and produced (output) for current frame.
- `archive\ZSTD_insertBlock`
- `archive\ZSTD_isFrame` — Tells if the content of `buffer` starts with a valid Frame Identifier.
- `archive\ZSTD_isSkippableFrame` — Tells if the content of `buffer` starts with a valid Frame Identifier for a skippable frame.
- `archive\ZSTD_mergeBlockDelimiters` — Given an array of ZSTD_Sequence, remove all sequences that represent block delimiters/last literals by merging them into the literals of the next sequence.
- `archive\ZSTD_readSkippableFrame` — Retrieves the content of a zstd skippable frame starting at @src, and writes it to @dst buffer.
- `archive\ZSTD_writeSkippableFrame` — Generates a zstd skippable frame containing data given by src, and writes it to dst buffer.

### Error codes and messages

- `archive\LZ4F_getErrorCode`
- `archive\LZ4F_getErrorName`
- `archive\LZ4F_isError`

### Parameters, memory and versions

- `archive\LZ4F_cctx_size` — Context size inspection : v1.11.0+ These functions return the total memory footprint of the provided context.
- `archive\LZ4F_dctx_size`
- `archive\LZ4F_getMaxNbWorkers`
- `archive\LZ4F_getVersion`
- `archive\ZSTD_CCtxParams_getParameter`
- `archive\ZSTD_CCtxParams_init` — Initializes the compression parameters of cctxParams according to compression level.
- `archive\ZSTD_CCtxParams_init_advanced` — Initializes the compression and frame parameters of cctxParams according to params.
- `archive\ZSTD_CCtxParams_reset` — Reset params to default values.
- `archive\ZSTD_CCtxParams_setParameter`
- `archive\ZSTD_CCtx_getParameter` — Get the requested compression parameter value, selected by enum ZSTD_cParameter, and store it into int* value.
- `archive\ZSTD_CCtx_refPrefix`
- `archive\ZSTD_CCtx_refPrefix_advanced` — Same as ZSTD_CCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?)
- `archive\ZSTD_CCtx_setCParams` — Set all parameters provided within cparams into the working cctx.
- `archive\ZSTD_CCtx_setFParams` — Set all parameters provided within fparams into the working cctx.
- `archive\ZSTD_CCtx_setParameter` — Set one compression parameter, selected by enum ZSTD_cParameter.
- `archive\ZSTD_CCtx_setParametersUsingCCtxParams` — Apply a set of ZSTD_CCtx_params to the compression context.
- `archive\ZSTD_CCtx_setParams` — Set all parameters provided within params into the working cctx.
- `archive\ZSTD_DCtx_getParameter` — Get the requested decompression parameter value, selected by enum ZSTD_dParameter, and store it into int* value.
- `archive\ZSTD_DCtx_refPrefix`
- `archive\ZSTD_DCtx_refPrefix_advanced` — Same as ZSTD_DCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?).
- `archive\ZSTD_DCtx_setFormat`
- `archive\ZSTD_DCtx_setMaxWindowSize` — Refuses allocating internal buffers for frames requiring a window size larger than provided limit.
- `archive\ZSTD_DCtx_setParameter` — Set one compression parameter, selected by enum ZSTD_dParameter.
- `archive\ZSTD_adjustCParams` — optimize params for a given `srcSize` and `dictSize`. `srcSize` can be unknown, in which case use ZSTD_CONTENTSIZE_UNKNOWN. `dictSize` must be `0` when there is no dictionary. cPar can be invalid : all parameters will be clamped within valid range in the @return struct.
- `archive\ZSTD_cParam_getBounds` — All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.
- `archive\ZSTD_checkCParams` — Ensure param values remain within authorized range.
- `archive\ZSTD_createCCtxParams`
- `archive\ZSTD_dParam_getBounds` — All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.
- `archive\ZSTD_estimateCCtxSize_usingCCtxParams`
- `archive\ZSTD_estimateCCtxSize_usingCParams`
- `archive\ZSTD_estimateCStreamSize_usingCCtxParams`
- `archive\ZSTD_estimateCStreamSize_usingCParams`
- `archive\ZSTD_freeCCtxParams`
- `archive\ZSTD_getCParams`
- `archive\ZSTD_getParams` — same as ZSTD_getCParams(), but @return a full `ZSTD_parameters` object instead of sub-component `ZSTD_compressionParameters`.
- `archive\gzsetparams` — Dynamically update the compression level and strategy for file.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
