# Dictionaries and stream options

Dictionaries and stream options — the LZ4, LZMA SDK, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3111) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13821) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12116) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L1010) | Fast lossless block compression. |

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

- [`archive\ZDICT_addEntropyTablesFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L14998)
- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14905) — Given a custom content as a basis for dictionary, and a set of samples, finalize dictionary by adding headers and statistics according to the zstd dictionary format.
- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14631)
- [`archive\ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L14636)
- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L15470)
- [`archive\ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L16749)
- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L14841)
- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L14846)
- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L14861) — Train a dictionary from an array of samples.
- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L14877) — Train a dictionary from an array of samples using the COVER algorithm.
- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L14882) — Train a dictionary from an array of samples using a modified version of COVER algorithm.
- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L14887) — Train a dictionary from an array of samples.
- [`archive\getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L15251)
- [`archive\getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L15317)
- [`archive\getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L14657)
- [`archive\getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14714)

### Preparing and attaching dictionaries

| Arguments | Meaning and use |
| --- | --- |
| `cctx`, `dctx`, `cdict`, `ddict`, `streamPtr`, `zcs`, `streamHCPtr`, `zds` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dictSize`, `dict`, `dictBuffer`, `dictionary` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `customMem` | Allocators, a progress handler or a data-transfer callback. Supply callback state together with its handler. |
| `dictLoadMethod`, `dictContentType`, `workspace`, `workspaceSize`, `safeBuffer`, `maxDictSize` | The load mode distinguishes copying from referencing; content type distinguishes a prepared dictionary from raw bytes. workspace and safeBuffer supply explicitly sized storage. |

- [`archive\LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L1676)
- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1018)
- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L1887)
- [`archive\attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2116)
- [`archive\attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2105)
- [`archive\loadDict`](../../docs/core_catalog/bindings/archive.lm2#L1148) — Use this function to reference a static dictionary into LZ4_stream_t.
- [`archive\loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L1124)
- [`archive\loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L1153) — v1.10.0+ Same as LZ4_loadDict(), but uses a bit more cpu to reference the dictionary content more thoroughly.
- [`archive\saveDict`](../../docs/core_catalog/bindings/archive.lm2#L1165) — If last 64KB data cannot be guaranteed to remain available at its current memory location, save it into a safer place (char* safeBuffer).
- [`archive\saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L1136) — save history content (up to 64 KB) into a user-provided buffer @param safeBuffer.
- [`archive\CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14125)
- [`archive\CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14287)
- [`archive\CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L15214)
- [`archive\DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14166)
- [`archive\DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14301)
- [`archive\DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L15297)
- [`archive\createCDict`](../../docs/core_catalog/bindings/archive.lm2#L14758) — When compressing multiple messages or blocks using the same dictionary, it's recommended to digest the dictionary only once, since it's a costly operation.
- [`archive\createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14810)
- [`archive\createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L14794)
- [`archive\createDDict`](../../docs/core_catalog/bindings/archive.lm2#L14641) — Create a digested dictionary, ready to start decompression operation without startup delay. dictBuffer can be released after DDict creation, as its content is copied inside DDict.
- [`archive\createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14778)
- [`archive\estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15532) — ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() will bet that src size is relatively "small", and content is copied, like ZSTD_createCDict().
- [`archive\estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15046)
- [`archive\estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15033)
- [`archive\freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L15173) — Function frees memory allocated by ZSTD_createCDict().
- [`archive\freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L15312) — Function frees memory allocated with ZSTD_createDDict() If a NULL pointer is passed, no operation is performed.
- [`archive\initCStream_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L15383)
- [`archive\initCStream_usingCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14112)
- [`archive\initCStream_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L14239)
- [`archive\initDStream_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15447)
- [`archive\initDStream_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L14200)
- [`archive\initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L14938)
- [`archive\initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L14921)
- [`archive\sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L15256)
- [`archive\sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L15322)
- [`archive\CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14130) — Same as ZSTD_CCtx_loadDictionary(), but dictionary content is referenced, instead of being copied into CCtx.
- [`archive\DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14171) — Same as ZSTD_DCtx_loadDictionary(), but references `dict` content instead of copying it into `dctx`.
- [`archive\createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14763) — Create a digested dictionary for compression Dictionary content is just referenced, not duplicated.
- [`archive\createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14646)

### Frame and block information

| Arguments | Meaning and use |
| --- | --- |
| `src`, `srcSize`, `srcBuffer`, `inStream` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dstCapacity`, `dst`, `dstBuffer` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `p`, `cctx`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dict`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `zfhPtr`, `magicVariant`, `frameInfoPtr`, `frameInfo`, `header`, `headerSizeRes`, `blockSizeID`, `format` | Frame/header information filled by the reader; block-size identifiers and header variants select the required mode. |

- [`archive\LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L1589) — When data must be generated and sent immediately, without waiting for a block to be completely filled, it's possible to call LZ4_flush().
- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L1876)
- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L1960) — This function extracts frame parameters (max blockSize, dictID, etc.).
- [`archive\LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L1687) — v1.9.0+ Provide the header size of a frame starting at `src`. `srcSize` must be >= LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH, which is enough to decode the header length.
- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L1653)
- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L5074)
- [`archive\XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L5412)
- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L3666)
- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L5319)
- [`archive\estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14689)
- [`archive\frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14704) — srcSize must be large enough, aka >= ZSTD_FRAMEHEADERSIZE_PREFIX.
- [`archive\getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L15188)
- [`archive\getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L14719)
- [`archive\getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L14212)
- [`archive\getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14413) — same as ZSTD_getFrameHeader(), with added capability to select a format (like ZSTD_f_zstd1_magicless)
- [`archive\getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L15193) — tells how much data has been ingested (read from input) consumed (input actually compressed) and produced (output) for current frame.
- [`archive\insertBlock`](../../docs/core_catalog/bindings/archive.lm2#L14154)
- [`archive\isFrame`](../../docs/core_catalog/bindings/archive.lm2#L14604) — Tells if the content of `buffer` starts with a valid Frame Identifier.
- [`archive\isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14609) — Tells if the content of `buffer` starts with a valid Frame Identifier for a skippable frame.
- [`archive\mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L14668) — Given an array of ZSTD_Sequence, remove all sequences that represent block delimiters/last literals by merging them into the literals of the next sequence.
- [`archive\readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14825) — Retrieves the content of a zstd skippable frame starting at @src, and writes it to @dst buffer.
- [`archive\writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14982) — Generates a zstd skippable frame containing data given by src, and writes it to dst buffer.

### Error codes and messages

| Arguments | Meaning and use |
| --- | --- |
| `code`, `functionResult` | An operation result or extracted error code, checked or converted to an error name by the matching LZ4/Zstandard family. |

- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L2142)
- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L2127)
- [`archive\LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L2132)

### Parameters, memory and versions

| Arguments | Meaning and use |
| --- | --- |
| `srcSize` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `cctx`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `prefix`, `prefixSize`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `params`, `param`, `value`, `compressionLevel`, `cctxParams`, `cParams`, `cparams`, `fparams` | A parameter set, the parameter identifier and its value. Compression, frame and decompression settings use different types. |

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L1907) — Context size inspection : v1.11.0+ These functions return the total memory footprint of the provided context.
- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L1922)
- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L2175)
- [`archive\LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L2177)
- [`archive\CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L14046)
- [`archive\CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L13859) — Initializes the compression parameters of cctxParams according to compression level.
- [`archive\CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L13906) — Initializes the compression and frame parameters of cctxParams according to params.
- [`archive\CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L15332) — Reset params to default values.
- [`archive\CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14009)
- [`archive\CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L14022) — Get the requested compression parameter value, selected by enum ZSTD_cParameter, and store it into int* value.
- [`archive\CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14142)
- [`archive\CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14387) — Same as ZSTD_CCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?)
- [`archive\CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L13917) — Set all parameters provided within cparams into the working cctx.
- [`archive\CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L13928) — Set all parameters provided within fparams into the working cctx.
- [`archive\CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L13985) — Set one compression parameter, selected by enum ZSTD_cParameter.
- [`archive\CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15230) — Apply a set of ZSTD_CCtx_params to the compression context.
- [`archive\CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L13939) — Set all parameters provided within params into the working cctx.
- [`archive\DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L14034) — Get the requested decompression parameter value, selected by enum ZSTD_dParameter, and store it into int* value.
- [`archive\DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14188)
- [`archive\DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14400) — Same as ZSTD_DCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?).
- [`archive\DCtx_setFormat`](../../docs/core_catalog/bindings/archive.lm2#L13961)
- [`archive\DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L14620) — Refuses allocating internal buffers for frames requiring a window size larger than provided limit.
- [`archive\DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L13997) — Set one compression parameter, selected by enum ZSTD_dParameter.
- [`archive\adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L13847) — optimize params for a given `srcSize` and `dictSize`. `srcSize` can be unknown, in which case use ZSTD_CONTENTSIZE_UNKNOWN. `dictSize` must be `0` when there is no dictionary. cPar can be invalid : all parameters will be clamped within valid range in the @return struct.
- [`archive\cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L15092) — All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.
- [`archive\checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L15162) — Ensure param values remain within authorized range.
- [`archive\createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15061)
- [`archive\dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L15152) — All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.
- [`archive\estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15337)
- [`archive\estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L15102)
- [`archive\estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15342)
- [`archive\estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L15107)
- [`archive\freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15347)
- [`archive\getCParams`](../../docs/core_catalog/bindings/archive.lm2#L13829)
- [`archive\getParams`](../../docs/core_catalog/bindings/archive.lm2#L13834) — same as ZSTD_getCParams(), but @return a full `ZSTD_parameters` object instead of sub-component `ZSTD_compressionParameters`.
- [`archive\gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L12225) — Dynamically update the compression level and strategy for file.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
