# Dictionaries and stream options

Dictionaries and stream options — the LZ4, LZMA SDK, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Group: `archive`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx) |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_zstd.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_zstd.lmx) |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_zlib.lm3) | [Catalog](../../docs/core_catalog/catalog/base_zlib.lmx) |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_lz4.lmx) |

<a id="purpose-dictionaries"></a>
## Dictionaries and stream options

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/catalog/systems_lz4.lmx#L65) — Context size inspection : v1.11.0+ These functions return the total memory footprint of the provided context.
- [`archive\LZ4F_createCDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L76)
- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/catalog/systems_lz4.lmx#L77)
- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/catalog/systems_lz4.lmx#L82)
- [`archive\LZ4F_flush`](../../docs/core_catalog/catalog/systems_lz4.lmx#L85) — When data must be generated and sent immediately, without waiting for a block to be completely filled, it's possible to call LZ4_flush().
- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L86)
- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L89)
- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/catalog/systems_lz4.lmx#L90)
- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/catalog/systems_lz4.lmx#L91)
- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/catalog/systems_lz4.lmx#L92) — This function extracts frame parameters (max blockSize, dictID, etc.).
- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/catalog/systems_lz4.lmx#L93)
- [`archive\LZ4F_getVersion`](../../docs/core_catalog/catalog/systems_lz4.lmx#L94)
- [`archive\LZ4F_headerSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L95) — v1.9.0+ Provide the header size of a frame starting at `src`. `srcSize` must be >= LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH, which is enough to decode the header length.
- [`archive\LZ4F_isError`](../../docs/core_catalog/catalog/systems_lz4.lmx#L96)
- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/catalog/systems_lz4.lmx#L102)
- [`archive\LZ4_attach_HC_dictionary`](../../docs/core_catalog/catalog/systems_lz4.lmx#L118)
- [`archive\LZ4_attach_dictionary`](../../docs/core_catalog/catalog/systems_lz4.lmx#L119)
- [`archive\LZ4_loadDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L152) — Use this function to reference a static dictionary into LZ4_stream_t.
- [`archive\LZ4_loadDictHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L153)
- [`archive\LZ4_loadDictSlow`](../../docs/core_catalog/catalog/systems_lz4.lmx#L154) — v1.10.0+ Same as LZ4_loadDict(), but uses a bit more cpu to reference the dictionary content more thoroughly.
- [`archive\LZ4_saveDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L159) — If last 64KB data cannot be guaranteed to remain available at its current memory location, save it into a safer place (char* safeBuffer).
- [`archive\LZ4_saveDictHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L160) — save history content (up to 64 KB) into a user-provided buffer @param safeBuffer.
- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L326)
- [`archive\XzBlock_Parse`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L487)
- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L488)
- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L535)
- [`archive\ZDICT_addEntropyTablesFromBuffer`](../../docs/core_catalog/catalog/archives_zstd.lmx#L57)
- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/catalog/archives_zstd.lmx#L58) — Given a custom content as a basis for dictionary, and a set of samples, finalize dictionary by adding headers and statistics according to the zstd dictionary format.
- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L59)
- [`archive\ZDICT_getDictID`](../../docs/core_catalog/catalog/archives_zstd.lmx#L60)
- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/catalog/archives_zstd.lmx#L61)
- [`archive\ZDICT_isError`](../../docs/core_catalog/catalog/archives_zstd.lmx#L62)
- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/catalog/archives_zstd.lmx#L63)
- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/catalog/archives_zstd.lmx#L64)
- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/catalog/archives_zstd.lmx#L65) — Train a dictionary from an array of samples.
- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/catalog/archives_zstd.lmx#L66) — Train a dictionary from an array of samples using the COVER algorithm.
- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/catalog/archives_zstd.lmx#L67) — Train a dictionary from an array of samples using a modified version of COVER algorithm.
- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/catalog/archives_zstd.lmx#L68) — Train a dictionary from an array of samples.
- [`archive\ZSTD_CCtxParams_getParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L69)
- [`archive\ZSTD_CCtxParams_init`](../../docs/core_catalog/catalog/archives_zstd.lmx#L70) — Initializes the compression parameters of cctxParams according to compression level.
- [`archive\ZSTD_CCtxParams_init_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L71) — Initializes the compression and frame parameters of cctxParams according to params.
- [`archive\ZSTD_CCtxParams_reset`](../../docs/core_catalog/catalog/archives_zstd.lmx#L73) — Reset params to default values.
- [`archive\ZSTD_CCtxParams_setParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L74)
- [`archive\ZSTD_CCtx_getParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L75) — Get the requested compression parameter value, selected by enum ZSTD_cParameter, and store it into int* value.
- [`archive\ZSTD_CCtx_loadDictionary`](../../docs/core_catalog/catalog/archives_zstd.lmx#L76)
- [`archive\ZSTD_CCtx_loadDictionary_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L77)
- [`archive\ZSTD_CCtx_refCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L79)
- [`archive\ZSTD_CCtx_refPrefix`](../../docs/core_catalog/catalog/archives_zstd.lmx#L80)
- [`archive\ZSTD_CCtx_refPrefix_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L81) — Same as ZSTD_CCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?)
- [`archive\ZSTD_CCtx_setCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L84) — Set all parameters provided within cparams into the working cctx.
- [`archive\ZSTD_CCtx_setFParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L85) — Set all parameters provided within fparams into the working cctx.
- [`archive\ZSTD_CCtx_setParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L86) — Set one compression parameter, selected by enum ZSTD_cParameter.
- [`archive\ZSTD_CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L87) — Apply a set of ZSTD_CCtx_params to the compression context.
- [`archive\ZSTD_CCtx_setParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L88) — Set all parameters provided within params into the working cctx.
- [`archive\ZSTD_DCtx_getParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L93) — Get the requested decompression parameter value, selected by enum ZSTD_dParameter, and store it into int* value.
- [`archive\ZSTD_DCtx_loadDictionary`](../../docs/core_catalog/catalog/archives_zstd.lmx#L94)
- [`archive\ZSTD_DCtx_loadDictionary_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L95)
- [`archive\ZSTD_DCtx_refDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L97)
- [`archive\ZSTD_DCtx_refPrefix`](../../docs/core_catalog/catalog/archives_zstd.lmx#L98)
- [`archive\ZSTD_DCtx_refPrefix_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L99) — Same as ZSTD_DCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?).
- [`archive\ZSTD_DCtx_setFormat`](../../docs/core_catalog/catalog/archives_zstd.lmx#L101)
- [`archive\ZSTD_DCtx_setMaxWindowSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L102) — Refuses allocating internal buffers for frames requiring a window size larger than provided limit.
- [`archive\ZSTD_DCtx_setParameter`](../../docs/core_catalog/catalog/archives_zstd.lmx#L103) — Set one compression parameter, selected by enum ZSTD_dParameter.
- [`archive\ZSTD_adjustCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L112) — optimize params for a given `srcSize` and `dictSize`. `srcSize` can be unknown, in which case use ZSTD_CONTENTSIZE_UNKNOWN. `dictSize` must be `0` when there is no dictionary. cPar can be invalid : all parameters will be clamped within valid range in the @return struct.
- [`archive\ZSTD_cParam_getBounds`](../../docs/core_catalog/catalog/archives_zstd.lmx#L114) — All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.
- [`archive\ZSTD_checkCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L115) — Ensure param values remain within authorized range.
- [`archive\ZSTD_createCCtxParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L138)
- [`archive\ZSTD_createCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L140) — When compressing multiple messages or blocks using the same dictionary, it's recommended to digest the dictionary only once, since it's a costly operation.
- [`archive\ZSTD_createCDict_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L141)
- [`archive\ZSTD_createCDict_advanced2`](../../docs/core_catalog/catalog/archives_zstd.lmx#L142)
- [`archive\ZSTD_createDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L148) — Create a digested dictionary, ready to start decompression operation without startup delay. dictBuffer can be released after DDict creation, as its content is copied inside DDict.
- [`archive\ZSTD_createDDict_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L149)
- [`archive\ZSTD_dParam_getBounds`](../../docs/core_catalog/catalog/archives_zstd.lmx#L154) — All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.
- [`archive\ZSTD_estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L172)
- [`archive\ZSTD_estimateCCtxSize_usingCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L173)
- [`archive\ZSTD_estimateCDictSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L174) — ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() will bet that src size is relatively "small", and content is copied, like ZSTD_createCDict().
- [`archive\ZSTD_estimateCDictSize_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L175)
- [`archive\ZSTD_estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L177)
- [`archive\ZSTD_estimateCStreamSize_usingCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L178)
- [`archive\ZSTD_estimateDDictSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L180)
- [`archive\ZSTD_estimateDStreamSize_fromFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L182)
- [`archive\ZSTD_frameHeaderSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L186) — srcSize must be large enough, aka >= ZSTD_FRAMEHEADERSIZE_PREFIX.
- [`archive\ZSTD_freeCCtxParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L188)
- [`archive\ZSTD_freeCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L189) — Function frees memory allocated by ZSTD_createCDict().
- [`archive\ZSTD_freeDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L192) — Function frees memory allocated with ZSTD_createDDict() If a NULL pointer is passed, no operation is performed.
- [`archive\ZSTD_getBlockSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L197)
- [`archive\ZSTD_getCParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L198)
- [`archive\ZSTD_getDictID_fromCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L200)
- [`archive\ZSTD_getDictID_fromDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L201)
- [`archive\ZSTD_getDictID_fromDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L202)
- [`archive\ZSTD_getDictID_fromFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L203)
- [`archive\ZSTD_getFrameContentSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L207)
- [`archive\ZSTD_getFrameHeader`](../../docs/core_catalog/catalog/archives_zstd.lmx#L208)
- [`archive\ZSTD_getFrameHeader_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L209) — same as ZSTD_getFrameHeader(), with added capability to select a format (like ZSTD_f_zstd1_magicless)
- [`archive\ZSTD_getFrameProgression`](../../docs/core_catalog/catalog/archives_zstd.lmx#L210) — tells how much data has been ingested (read from input) consumed (input actually compressed) and produced (output) for current frame.
- [`archive\ZSTD_getParams`](../../docs/core_catalog/catalog/archives_zstd.lmx#L211) — same as ZSTD_getCParams(), but @return a full `ZSTD_parameters` object instead of sub-component `ZSTD_compressionParameters`.
- [`archive\ZSTD_initCStream_usingCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L215)
- [`archive\ZSTD_initCStream_usingCDict_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L216)
- [`archive\ZSTD_initCStream_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L217)
- [`archive\ZSTD_initDStream_usingDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L219)
- [`archive\ZSTD_initDStream_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L220)
- [`archive\ZSTD_initStaticCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L222)
- [`archive\ZSTD_initStaticDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L225)
- [`archive\ZSTD_insertBlock`](../../docs/core_catalog/catalog/archives_zstd.lmx#L227)
- [`archive\ZSTD_isFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L230) — Tells if the content of `buffer` starts with a valid Frame Identifier.
- [`archive\ZSTD_isSkippableFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L231) — Tells if the content of `buffer` starts with a valid Frame Identifier for a skippable frame.
- [`archive\ZSTD_mergeBlockDelimiters`](../../docs/core_catalog/catalog/archives_zstd.lmx#L233) — Given an array of ZSTD_Sequence, remove all sequences that represent block delimiters/last literals by merging them into the literals of the next sequence.
- [`archive\ZSTD_readSkippableFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L237) — Retrieves the content of a zstd skippable frame starting at @src, and writes it to @dst buffer.
- [`archive\ZSTD_sizeof_CDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L244)
- [`archive\ZSTD_sizeof_DDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L247)
- [`archive\ZSTD_writeSkippableFrame`](../../docs/core_catalog/catalog/archives_zstd.lmx#L252) — Generates a zstd skippable frame containing data given by src, and writes it to dst buffer.
- [`archive\gzsetparams`](../../docs/core_catalog/catalog/base_zlib.lmx#L124) — Dynamically update the compression level and strategy for file.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
