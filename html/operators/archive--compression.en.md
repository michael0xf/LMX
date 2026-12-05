# Compression

Compression — the heatshrink, LZ4, LZMA SDK, miniz, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3441) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L15366) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13469) | DEFLATE/zlib compression with checksums and streaming state. |
| heatshrink | [Help](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L17) | Streaming compression for constrained systems uses sink, poll and finish states rather than assuming one input call produces all output. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L1123) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L9339) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |

<a id="purpose-compression"></a>
## Compression

One-shot compression processes a complete buffer; streaming processes successive chunks through a retained context. Size the destination with the bound function, then retain the actual number of bytes produced.

### Block transforms and encryption

AES, BCJ2 and Delta transform blocks using their own algorithms; their state is separate from compression-codec state.

| Arguments | Purpose and use |
| --- | --- |
| `ivAes`, `aes`, `key`, `keySize` | `ivAes` holds CBC state and the expanded key. `Aes_SetKey_Enc` prepares `aes` from input `key`; `keySize` is 16, 24 or 32 bytes. |
| `data`, `numBlocks`, `state`, `delta`, `size` | AES transforms `data` in place; `numBlocks` counts 16-byte blocks. Delta also transforms `data` in place: `size` is the byte count, `delta` is the backward distance and `state` retains history between chunks. |
| `p` | BCJ2 state holds its input and output stream positions. `Init` prepares the state; `Encode` or `Decode` processes available data. |

- [`archive\AesCbc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L18979)
- [`archive\AesCbc_Encode_HW`](../../docs/core_catalog/bindings/archive.lm2#L18980)
- [`archive\Aes_SetKey_Enc`](../../docs/core_catalog/bindings/archive.lm2#L18987)
- [`archive\Bcj2Enc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L18994) — at exit: p->State < BCJ2_NUM_STREAMS : we need more buffer space for output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : we need more data in input src stream (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : after fully encoded stream
- [`archive\Bcj2Enc_Init`](../../docs/core_catalog/bindings/archive.lm2#L18995)
- [`archive\Delta_Encode`](../../docs/core_catalog/bindings/archive.lm2#L19067)

### Size bounds and parameters

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `sourceLen`, `source_len`, `inputSize` | `src` is the input buffer; the other parameters specify input bytes. `compressBound` estimates output capacity, whereas `ZSTD_sequenceBound` estimates a count of `ZSTD_Sequence` elements. |
| `dst`, `targetDstSize` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `p`, `strm`, `pStream`, `LZ4_streamHCPtr`, `stateHC`, `state` | Working encoder state. In `*Props_Init` and `*Props_Normalize`, `p` is a mutable settings object; in `Xz_GetPackSize`, it is the XZ stream description. |
| `props`, `props2`, `compressionLevel`, `level`, `acceleration`, `preferencesPtr`, `prefsPtr`, `params`, `strategy` | Input compression settings: level and strategy, LZMA settings or LZ4 frame preferences. `acceleration` controls LZ4 match-search speed. |
| `srcSizePtr` | In `LZ4_*_destSize`, holds available input bytes before the call and consumed bytes afterward. `targetDstSize` limits output; the return value reports bytes written. |
| `sequenceProducer`, `sequenceProducerState` | The Zstandard callback produces literal/match sequences and receives its associated user state. |
| `expectedDataSiize` | Expected total LZMA/XZ input size in bytes. `expectedDataSiize` retains the adapter’s spelling. |
| `properties`, `size` | `LzmaEnc_WriteProperties` writes format properties to `properties`; `size` supplies capacity and then receives the written size. |
| `good_length`, `max_lazy`, `nice_length`, `max_chain` | `deflateTune` match-length and search limits. `max_chain` limits the number of chain entries examined. |

- [`archive\LZ4F_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L19100)
- [`archive\LZ4F_compressFrameBound`](../../docs/core_catalog/bindings/archive.lm2#L19103) — Returns the maximum possible compressed size with LZ4F_compressFrame() given srcSize and preferences. `preferencesPtr` is optional.
- [`archive\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L19388) — Provides the maximum size that LZ4 compression may output in a "worst case" scenario (input data not compressible) This function is primarily useful for memory allocation purposes (destination buffer size).
- [`archive\compress_HC_continue_destSize`](../../docs/core_catalog/bindings/archive.lm2#L19400) — v1.9.0+ Similar to LZ4_compress_HC_continue(), but will read as much data as possible from `src` to fit into `targetDstSize` budget.
- [`archive\compress_HC_destSize`](../../docs/core_catalog/bindings/archive.lm2#L19401) — v1.9.0+ Will compress as much data as possible from `src` to fit into `targetDstSize` budget.
- [`archive\compress_destSize`](../../docs/core_catalog/bindings/archive.lm2#L19406) — Reverse the logic : compresses as much data as possible from 'src' buffer into already allocated buffer 'dst', of size >= 'dstCapacity'.
- [`archive\compress_destSize_extState`](../../docs/core_catalog/bindings/archive.lm2#L19407) — introduced in v1.10.0 Same as LZ4_compress_destSize(), but using an externally allocated state.
- [`archive\Lzma2EncProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L19161)
- [`archive\Lzma2EncProps_Normalize`](../../docs/core_catalog/bindings/archive.lm2#L19162)
- [`archive\Lzma2Enc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L19166)
- [`archive\Lzma2Enc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L19167)
- [`archive\Lzma2Enc_WriteProperties`](../../docs/core_catalog/bindings/archive.lm2#L19168)
- [`archive\LzmaEncProps_GetDictSize`](../../docs/core_catalog/bindings/archive.lm2#L19181)
- [`archive\LzmaEncProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L19182)
- [`archive\LzmaEncProps_Normalize`](../../docs/core_catalog/bindings/archive.lm2#L19183)
- [`archive\LzmaEnc_IsWriteEndMark`](../../docs/core_catalog/bindings/archive.lm2#L19187)
- [`archive\LzmaEnc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L19189)
- [`archive\LzmaEnc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L19190)
- [`archive\LzmaEnc_WriteProperties`](../../docs/core_catalog/bindings/archive.lm2#L19191)
- [`archive\XzEnc_SetDataSize`](../../docs/core_catalog/bindings/archive.lm2#L19323)
- [`archive\XzEnc_SetProps`](../../docs/core_catalog/bindings/archive.lm2#L19324)
- [`archive\XzFilterProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L19325)
- [`archive\XzProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L19327)
- [`archive\Xz_GetPackSize`](../../docs/core_catalog/bindings/archive.lm2#L19343)
- [`archive\CCtxParams_registerSequenceProducer`](../../docs/core_catalog/bindings/archive.lm2#L19006) — Same as ZSTD_registerSequenceProducer(), but operates on ZSTD_CCtx_params.
- [`archive\zstd\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L18849)
- [`archive\findFrameCompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L19505)
- [`archive\sequenceBound`](../../docs/core_catalog/bindings/archive.lm2#L19754) — `srcSize` : size of the input buffer
- [`archive\compressBound_z`](../../docs/core_catalog/bindings/archive.lm2#L19389) — compressBound() returns an upper bound on the compressed size after compress() or compress2() on sourceLen bytes.
- [`archive\deflateBound_z`](../../docs/core_catalog/bindings/archive.lm2#L19470) — deflateBound() returns an upper bound on the compressed size after deflation of sourceLen bytes.
- [`archive\deflateParams`](../../docs/core_catalog/bindings/archive.lm2#L19478) — Dynamically update the compression level and compression strategy.
- [`archive\deflateTune`](../../docs/core_catalog/bindings/archive.lm2#L19485) — Fine tune deflate's internal compression parameters.
- [`archive\miniz\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L12035)
- [`archive\deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L19469)
- [`archive\mz_compressBound`](../../docs/core_catalog/bindings/archive.lm2#L19652) — mz_compressBound() returns a (very) conservative upper bound on the amount of data that could be generated by calling mz_compress().
- [`archive\mz_deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L19655) — mz_deflateBound() returns a (very) conservative upper bound on the amount of data that could be generated by deflate(), assuming flush is set to only MZ_NO_FLUSH or MZ_FINISH.
- [`archive\zlib\compressBound`](../../docs/core_catalog/bindings/archive.lm2#L15277)
- [`archive\zlib\deflateBound`](../../docs/core_catalog/bindings/archive.lm2#L15288)

<a id="example-capi_0ee85d15bc2c0093"></a>
#### Example: `archive\compressBound`

Size a destination buffer before compressing a ten-byte input block.

```lmx
Examples:
    usage:
        int: inputSize 10
        return: int
        run:
            return: archive\compressBound(inputSize := inputSize)
```

Conditions of this example:

- A positive compressBound result is a safe destination capacity for this raw block API; it is not the compressed byte count or the size of an LZ4 frame.

The example check expects: `26`.

[LMX example](../../docs/core_catalog/bindings/systems_lz4.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/systems_lz4.help.lmx#L60)

The help tests cover these input values:

| Arguments | Result |
| --- | --- |
| `inputSize := 0` | `16` |
| `inputSize := 10` | `26` |
| `inputSize := 257` | `274` |

<a id="example-capi_c96172ff21b7735e"></a>
#### Example: `archive\zlib\compressBound`

Compute the conservative output capacity for 100 source bytes.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: archive\zlib\prepared\compressBound(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `sourceLen` | `100` — The source length in bytes. |

The example check expects: `113`.

[LMX example](../../docs/core_catalog/bindings/base_zlib.help.lmx#L50) · [LMX test](../../docs/core_catalog/bindings/base_zlib.help.lmx#L66)

### Creating, resetting and releasing contexts

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dst`, `dstCapacity` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `pStream`, `strm`, `p`, `hse`, `cctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `level`, `strategy`, `window_bits`, `compressionLevel`, `acceleration`, `windowBits`, `method`, `mem_level`, `memLevel` | Level and strategy configure compression. In zlib/miniz, `method` selects the method, `windowBits`/`window_bits` the window size and stream format, and `memLevel`/`mem_level` the working-memory level. |
| `alloc`, `allocBig`, `customMem`, `pPut_buf_func`, `pPut_buf_user` | `alloc` and additional allocators manage LZMA/XZ memory; `customMem` supplies LZ4F allocation and release functions. In miniz, `pPut_buf_func` receives completed output chunks with `pPut_buf_user`. |
| `window_sz2`, `lookahead_sz2` | Heatshrink specifies window and lookahead sizes as powers of two: a value `n` means `2^n` bytes. |
| `cctxPtr`, `version`, `stream_size` | `cctxPtr` receives a new LZ4F context; `version` supplies `LZ4F_VERSION`. For zlib, `version` is the `ZLIB_VERSION` string and `stream_size` is the size of `z_stream`. |
| `d`, `pComp`, `flags` | `d`/`pComp` is miniz tdefl state; `flags` configures encoding in `tdefl_init`. |

- [`archive\LZ4F_createCompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L19109) — The first thing to do is to create a compressionContext object, which will keep track of operation state during streaming compression.
- [`archive\LZ4F_createCompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19110)
- [`archive\LZ4F_freeCompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L19118)
- [`archive\compress_HC_extStateHC_fastReset`](../../docs/core_catalog/bindings/archive.lm2#L19403) — A variant of LZ4_compress_HC_extStateHC().
- [`archive\compress_fast_extState_fastReset`](../../docs/core_catalog/bindings/archive.lm2#L19411) — A variant of LZ4_compress_fast_extState().
- [`archive\Lzma2Enc_Create`](../../docs/core_catalog/bindings/archive.lm2#L19163)
- [`archive\Lzma2Enc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L19164)
- [`archive\LzmaEnc_Create`](../../docs/core_catalog/bindings/archive.lm2#L19184)
- [`archive\LzmaEnc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L19185)
- [`archive\XzEnc_Create`](../../docs/core_catalog/bindings/archive.lm2#L19320)
- [`archive\XzEnc_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L19321)
- [`archive\deflateInit`](../../docs/core_catalog/bindings/archive.lm2#L19474)
- [`archive\deflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L19475)
- [`archive\deflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L19476)
- [`archive\deflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L19477)
- [`archive\deflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L19482)
- [`archive\heatshrink_encoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L19575)
- [`archive\heatshrink_encoder_free`](../../docs/core_catalog/bindings/archive.lm2#L19577)
- [`archive\heatshrink_encoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L19579)
- [`archive\deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L19481)
- [`archive\mz_deflateInit`](../../docs/core_catalog/bindings/archive.lm2#L19657)
- [`archive\mz_deflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L19658)
- [`archive\mz_deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L19659)
- [`archive\tdefl_compressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L19770)
- [`archive\tdefl_compressor_free`](../../docs/core_catalog/bindings/archive.lm2#L19771)
- [`archive\tdefl_init`](../../docs/core_catalog/bindings/archive.lm2#L19775)
- [`archive\zlib\deflateReset`](../../docs/core_catalog/bindings/archive.lm2#L15298) — This function is equivalent to deflateEnd followed by deflateInit, but does not free and reallocate the internal compression state.

### Dictionaries and prepared states

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dstCapacity`, `dst`, `dstBuffer` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `cctx`, `cdict`, `strm` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dict`, `dictBuffer`, `dictSize`, `dictionary`, `dictLength` | Input dictionary and its byte count. `deflateSetDictionary`/`inflateSetDictionary` read `dictionary` and `dictLength`; in `*GetDictionary`, both parameters receive output: current dictionary bytes and their count. |
| `compressionLevel`, `prefsPtr`, `preferencesPtr` | Compression level, speed and format settings. props/propsSize carry LZMA properties; preferences/params carry codec-specific settings. |
| `sequenceProducer`, `sequenceProducerState` | The Zstandard callback produces literal/match sequences; the accompanying parameter supplies its user state. |
| `cdict`, `fParams`, `pledgedSrcSize` | `cdict` is a prepared compression dictionary. `fParams` configures the Zstandard frame; `pledgedSrcSize` supplies the pledged total input byte count. |

- [`archive\LZ4F_compressBegin_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L19098)
- [`archive\LZ4F_compressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L19099)
- [`archive\LZ4F_compressFrame_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L19104)
- [`archive\compressBegin_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L19384)
- [`archive\compressBegin_usingCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19385)
- [`archive\compressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L19386)
- [`archive\compress_usingCDict`](../../docs/core_catalog/bindings/archive.lm2#L19412) — Compression using a digested Dictionary.
- [`archive\compress_usingCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19413)
- [`archive\compress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L19414) — Compression at an explicit compression level using a Dictionary.
- [`archive\registerSequenceProducer`](../../docs/core_catalog/bindings/archive.lm2#L19745) — Instruct zstd to use a block-level external sequence producer function.
- [`archive\deflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L19473)
- [`archive\deflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L19483) — Initializes the compression dictionary from the given byte sequence without producing any compressed output.

### Processing successive chunks

| Arguments | Purpose and use |
| --- | --- |
| `srcSize`, `src`, `srcBuffer`, `input`, `in_buf` | Input data and available bytes. Zstandard `input` holds the buffer, size and current `pos`, which the call updates. |
| `dstCapacity`, `dst`, `dstBuffer`, `output`, `out_buf`, `maxDstSize` | Output buffer and its byte capacity. Zstandard updates `output.pos`. In `inflateCopy`/`deflateCopy`, `source` and `dest` instead mean the source stream and the destination for its state copy. |
| `cctx`, `strm`, `hse`, `pStream`, `streamPtr`, `streamHCPtr`, `zcs` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dict`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `compressionLevel`, `acceleration`, `prefsPtr`, `params` | Compression level, speed and format settings. props/propsSize carry LZMA properties; preferences/params carry codec-specific settings. |
| `endOp`, `input_size`, `output_size`, `srcPos`, `dstPos` | `srcPos` and `dstPos` are byte read/write positions, updated by Zstandard. `endOp` selects continuation, flush or completion. In Heatshrink, `input_size` and `output_size` receive consumed and produced byte counts. |
| `in_buf`, `size`, `out_buf`, `out_buf_size` | Heatshrink `sink` reads up to `size` bytes from `in_buf`; `poll` writes up to `out_buf_size` bytes to `out_buf`. |
| `bits`, `value` | In `*Prime`, `bits` is the number of low bits of `value` to insert into the stream’s bit buffer. |
| `pending`, `head` | `deflatePending` writes pending bytes to `pending` and remaining bits to `bits`. `deflateUsed` writes the number of used bits in the last byte. `head` supplies the gzip header to write. |
| `cOptPtr`, `pledgedSrcSize` | `cOptPtr` configures the LZ4F chunk; `pledgedSrcSize` is the pledged total Zstandard stream size in bytes. |

- [`archive\LZ4F_compressBegin`](../../docs/core_catalog/bindings/archive.lm2#L19097) — will write the frame header into dstBuffer.
- [`archive\LZ4F_compressEnd`](../../docs/core_catalog/bindings/archive.lm2#L19101) — To properly finish an LZ4 frame, invoke LZ4F_compressEnd().
- [`archive\LZ4F_compressUpdate`](../../docs/core_catalog/bindings/archive.lm2#L19105) — LZ4F_compressUpdate() can be called repetitively to compress as much data as necessary.
- [`archive\LZ4F_uncompressedUpdate`](../../docs/core_catalog/bindings/archive.lm2#L19136)
- [`archive\compress_HC_continue`](../../docs/core_catalog/bindings/archive.lm2#L19399)
- [`archive\compress_fast_continue`](../../docs/core_catalog/bindings/archive.lm2#L19409) — Compress 'src' content using data from previously compressed blocks, for better compression ratio. 'dst' buffer must be already allocated.
- [`archive\compressBegin`](../../docs/core_catalog/bindings/archive.lm2#L19382)
- [`archive\compressBegin_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19383)
- [`archive\compressContinue`](../../docs/core_catalog/bindings/archive.lm2#L19391)
- [`archive\compressEnd`](../../docs/core_catalog/bindings/archive.lm2#L19392)
- [`archive\compressStream`](../../docs/core_catalog/bindings/archive.lm2#L19395) — Alternative for ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue).
- [`archive\compressStream2`](../../docs/core_catalog/bindings/archive.lm2#L19396)
- [`archive\compressStream2_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L19397) — Same as ZSTD_compressStream2(), but using only integral types as arguments.
- [`archive\deflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L19471) — Sets the destination stream as a complete copy of the source stream.
- [`archive\deflatePending`](../../docs/core_catalog/bindings/archive.lm2#L19479) — deflatePending() returns the number of bytes and bits of output that have been generated, but not yet provided in the available output.
- [`archive\deflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L19480) — deflatePrime() inserts bits in the deflate output stream.
- [`archive\deflateSetHeader`](../../docs/core_catalog/bindings/archive.lm2#L19484) — deflateSetHeader() provides gzip header information for when a gzip stream is requested by deflateInit2(). deflateSetHeader() may be called after deflateInit2() or deflateReset() and before the first call of deflate().
- [`archive\deflateUsed`](../../docs/core_catalog/bindings/archive.lm2#L19486) — deflateUsed() returns in *bits the most recent number of deflate bits used in the last byte when flushing to a byte boundary.
- [`archive\heatshrink_encoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L19576)
- [`archive\heatshrink_encoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L19578)
- [`archive\heatshrink_encoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L19580)
- [`archive\deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L19472)
- [`archive\mz_deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L19656)
- [`archive\zlib\deflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L15291) — All dynamically allocated data structures for this stream are freed.

### Processing a complete block

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `source`, `pSource`, `sourceLen`, `inStream`, `srcLen`, `pSrc_buf` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dst`, `dest`, `dstCapacity`, `destLen`, `pDest`, `outStream`, `dstBuffer`, `maxDstSize` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `cctx`, `p`, `pStream`, `strm` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dictSize`, `dict` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `level`, `compressionLevel`, `acceleration`, `props`, `propsSize`, `preferencesPtr`, `params` | Compression level, speed and format settings. props/propsSize carry LZMA properties; preferences/params carry codec-specific settings. |
| `destLen`, `pDest_len`, `pSource_len`, `pIn_buf_size`, `pOut_buf_size`, `flush` | A destination-length pointer supplies capacity and then receives bytes written. In `uncompress2`, the source-length pointer also receives consumed bytes. `tdefl_compress` updates both buffer counts; `flush` controls output flushing and stream completion. |
| `progress`, `alloc`, `allocBig`, `pPut_buf_func`, `pPut_buf_user` | Allocators, a progress handler or a data-transfer callback. Supply callback state together with its handler. |
| `inSeqs`, `inSeqsSize`, `nbSequences`, `outSeqs`, `outSeqsCapacity` | Zstandard sequences: `inSeqs` is input, `outSeqs` is output when generating sequences; their sizes count `ZSTD_Sequence` elements. |
| `literals`, `litSize`, `litBufCapacity`, `decompressedSize` | `compressSequencesAndLiterals` reads prepared literals: `litSize` is their length, `litBufCapacity` includes at least 8 spare bytes, and `decompressedSize` is the total original size. |
| `outProps`, `outPropsSize`, `propsEncoded`, `propsSize` | LZMA property bytes are written to `outProps` or `propsEncoded`; the corresponding size pointer supplies capacity and receives the written length. |
| `data`, `size`, `pc`, `state` | `z7_BranchConv*` filters transform instructions in `data` in place: `size` is bytes and `pc` the starting address. The X86 variant carries state between chunks in `state`. |
| `writeEndMark`, `filterMode`, `lc`, `lp`, `pb`, `fb`, `numThreads` | LZMA settings: end marker, x86 filter, literal/position context bits, fast-match search length and thread count. |

- [`archive\LZ4F_compressFrame`](../../docs/core_catalog/bindings/archive.lm2#L19102) — Compress srcBuffer content into an LZ4-compressed frame.
- [`archive\LZ4F_compressionLevel_max`](../../docs/core_catalog/bindings/archive.lm2#L19106)
- [`archive\compress_HC`](../../docs/core_catalog/bindings/archive.lm2#L19398) — Compress data from `src` into `dst`, using the powerful but slower "HC" algorithm. `dst` must be already allocated.
- [`archive\compress_HC_extStateHC`](../../docs/core_catalog/bindings/archive.lm2#L19402)
- [`archive\compress_default`](../../docs/core_catalog/bindings/archive.lm2#L19405) — Compresses 'srcSize' bytes from buffer 'src' into already allocated 'dst' buffer of size 'dstCapacity'.
- [`archive\compress_fast`](../../docs/core_catalog/bindings/archive.lm2#L19408) — Same as LZ4_compress_default(), but allows selection of "acceleration" factor.
- [`archive\compress_fast_extState`](../../docs/core_catalog/bindings/archive.lm2#L19410)
- [`archive\setCompressionLevel`](../../docs/core_catalog/bindings/archive.lm2#L19755) — v1.8.0+ (experimental) It's possible to change compression level between successive invocations of LZ4_compress_HC_continue*() for dynamic adaptation.
- [`archive\Lzma2Enc_Encode2`](../../docs/core_catalog/bindings/archive.lm2#L19165)
- [`archive\Lzma86_Encode`](../../docs/core_catalog/bindings/archive.lm2#L19170)
- [`archive\LzmaCompress`](../../docs/core_catalog/bindings/archive.lm2#L19172)
- [`archive\LzmaEnc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L19186)
- [`archive\LzmaEnc_MemEncode`](../../docs/core_catalog/bindings/archive.lm2#L19188)
- [`archive\LzmaEncode`](../../docs/core_catalog/bindings/archive.lm2#L19192)
- [`archive\XzEnc_Encode`](../../docs/core_catalog/bindings/archive.lm2#L19322)
- [`archive\Xz_Encode`](../../docs/core_catalog/bindings/archive.lm2#L19340)
- [`archive\Xz_EncodeEmpty`](../../docs/core_catalog/bindings/archive.lm2#L19341)
- [`archive\zstd\compress`](../../docs/core_catalog/bindings/archive.lm2#L18841) — Compresses `src` content as a single zstd compressed frame into already allocated `dst`.
- [`archive\zstd\compress2`](../../docs/core_catalog/bindings/archive.lm2#L18842) — Behave the same as ZSTD_compressCCtx(), but compression parameters are set using the advanced API. (note that this entry point doesn't even expose a compression level parameter).
- [`archive\compressBlock`](../../docs/core_catalog/bindings/archive.lm2#L19387)
- [`archive\compressCCtx`](../../docs/core_catalog/bindings/archive.lm2#L19390) — Same as ZSTD_compress(), using an explicit ZSTD_CCtx.
- [`archive\compressSequences`](../../docs/core_catalog/bindings/archive.lm2#L19393) — Compress an array of ZSTD_Sequence, associated with @src buffer, into dst. @src contains the entire input (not just the literals).
- [`archive\compressSequencesAndLiterals`](../../docs/core_catalog/bindings/archive.lm2#L19394) — This is a variant of ZSTD_compressSequences() which, instead of receiving (src,srcSize) as input parameter, receives (literals,litSize), aka all the literals, already extracted and laid out into a single continuous buffer.
- [`archive\compress_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19404)
- [`archive\generateSequences`](../../docs/core_catalog/bindings/archive.lm2#L19519)
- [`archive\compress2_z`](../../docs/core_catalog/bindings/archive.lm2#L19381) — Compresses the source buffer into the destination buffer.
- [`archive\compress_z`](../../docs/core_catalog/bindings/archive.lm2#L19415) — Compresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer.
- [`archive\compress`](../../docs/core_catalog/bindings/archive.lm2#L19379)
- [`archive\compress2`](../../docs/core_catalog/bindings/archive.lm2#L19380)
- [`archive\deflate`](../../docs/core_catalog/bindings/archive.lm2#L19468)
- [`archive\uncompress`](../../docs/core_catalog/bindings/archive.lm2#L19785)
- [`archive\uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L19786)
- [`archive\mz_compress`](../../docs/core_catalog/bindings/archive.lm2#L19650)
- [`archive\mz_compress2`](../../docs/core_catalog/bindings/archive.lm2#L19651)
- [`archive\mz_deflate`](../../docs/core_catalog/bindings/archive.lm2#L19654)
- [`archive\mz_uncompress`](../../docs/core_catalog/bindings/archive.lm2#L19667)
- [`archive\mz_uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L19668)
- [`archive\tdefl_compress`](../../docs/core_catalog/bindings/archive.lm2#L19765)
- [`archive\tdefl_compress_buffer`](../../docs/core_catalog/bindings/archive.lm2#L19766) — tdefl_compress_buffer() always consumes the entire input buffer.
- [`archive\tdefl_compress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L19767)
- [`archive\tdefl_compress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L19768)
- [`archive\tdefl_compress_mem_to_output`](../../docs/core_catalog/bindings/archive.lm2#L19769)
- [`archive\tdefl_get_prev_return_status`](../../docs/core_catalog/bindings/archive.lm2#L19774)
- [`archive\uncompress2_z`](../../docs/core_catalog/bindings/archive.lm2#L19787) — Same as uncompress, except that sourceLen is a pointer, where the length of the source is *sourceLen.
- [`archive\uncompress_z`](../../docs/core_catalog/bindings/archive.lm2#L19788) — Decompresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer.
- [`archive\z7_BranchConvSt_X86_Enc`](../../docs/core_catalog/bindings/archive.lm2#L19829)
- [`archive\z7_BranchConv_ARM64_Enc`](../../docs/core_catalog/bindings/archive.lm2#L19831)
- [`archive\z7_BranchConv_ARMT_Enc`](../../docs/core_catalog/bindings/archive.lm2#L19833)
- [`archive\z7_BranchConv_ARM_Enc`](../../docs/core_catalog/bindings/archive.lm2#L19835)
- [`archive\z7_BranchConv_IA64_Enc`](../../docs/core_catalog/bindings/archive.lm2#L19837)
- [`archive\z7_BranchConv_PPC_Enc`](../../docs/core_catalog/bindings/archive.lm2#L19839)
- [`archive\z7_BranchConv_RISCV_Enc`](../../docs/core_catalog/bindings/archive.lm2#L19841)
- [`archive\z7_BranchConv_SPARC_Enc`](../../docs/core_catalog/bindings/archive.lm2#L19843)
- [`archive\zlib\compress`](../../docs/core_catalog/bindings/archive.lm2#L15274)
- [`archive\zlib\compress2`](../../docs/core_catalog/bindings/archive.lm2#L15275)
- [`archive\zlib\deflate`](../../docs/core_catalog/bindings/archive.lm2#L15287) — deflate compresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full.
- [`archive\zlib\uncompress`](../../docs/core_catalog/bindings/archive.lm2#L15359)
- [`archive\zlib\uncompress2`](../../docs/core_catalog/bindings/archive.lm2#L15360)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
