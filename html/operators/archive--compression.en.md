# Compression

Compression — the heatshrink, LZ4, LZMA SDK, miniz, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_zstd.lm3) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_zlib.lm3) | DEFLATE/zlib compression with checksums and streaming state. |
| heatshrink | [Help](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3) | Streaming compression for constrained systems uses sink, poll and finish states rather than assuming one input call produces all output. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_miniz.lm3) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |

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

- [`archive\AesCbc_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2792)
- [`archive\AesCbc_Encode_HW`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2806)
- [`archive\Aes_SetKey_Enc`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2900)
- [`archive\Bcj2Enc_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2987) — at exit: p->State < BCJ2_NUM_STREAMS : we need more buffer space for output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : we need more data in input src stream (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : after fully encoded stream
- [`archive\Bcj2Enc_Init`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L2999)
- [`archive\Delta_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L3413)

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

- [`archive\LZ4F_compressBound`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1069)
- [`archive\LZ4F_compressFrameBound`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1113) — Returns the maximum possible compressed size with LZ4F_compressFrame() given srcSize and preferences. `preferencesPtr` is optional.
- [`archive\LZ4_compressBound`](../../docs/core_catalog/bindings/systems_lz4.lm3#L967) — Provides the maximum size that LZ4 compression may output in a "worst case" scenario (input data not compressible) This function is primarily useful for memory allocation purposes (destination buffer size).
- [`archive\LZ4_compress_HC_continue_destSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1652) — v1.9.0+ Similar to LZ4_compress_HC_continue(), but will read as much data as possible from `src` to fit into `targetDstSize` budget.
- [`archive\LZ4_compress_HC_destSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1668) — v1.9.0+ Will compress as much data as possible from `src` to fit into `targetDstSize` budget.
- [`archive\LZ4_compress_destSize`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1734) — Reverse the logic : compresses as much data as possible from 'src' buffer into already allocated buffer 'dst', of size >= 'dstCapacity'.
- [`archive\LZ4_compress_destSize_extState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1749) — introduced in v1.10.0 Same as LZ4_compress_destSize(), but using an externally allocated state.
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
- [`archive\ZSTD_CCtxParams_registerSequenceProducer`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1865) — Same as ZSTD_registerSequenceProducer(), but operates on ZSTD_CCtx_params.
- [`archive\ZSTD_compressBound`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1555)
- [`archive\ZSTD_findFrameCompressedSize`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3182)
- [`archive\ZSTD_sequenceBound`](../../docs/core_catalog/bindings/archives_zstd.lm3#L1634) — `srcSize` : size of the input buffer
- [`archive\compressBound_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L988) — compressBound() returns an upper bound on the compressed size after compress() or compress2() on sourceLen bytes.
- [`archive\deflateBound_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L1135) — deflateBound() returns an upper bound on the compressed size after deflation of sourceLen bytes.
- [`archive\deflateParams`](../../docs/core_catalog/bindings/base_zlib.lm3#L1221) — Dynamically update the compression level and compression strategy.
- [`archive\deflateTune`](../../docs/core_catalog/bindings/base_zlib.lm3#L1314) — Fine tune deflate's internal compression parameters.
- [`archive\miniz__compressBound`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1260)
- [`archive\miniz__deflateBound`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1299)
- [`archive\mz_compressBound`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1515) — mz_compressBound() returns a (very) conservative upper bound on the amount of data that could be generated by calling mz_compress().
- [`archive\mz_deflateBound`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1554) — mz_deflateBound() returns a (very) conservative upper bound on the amount of data that could be generated by deflate(), assuming flush is set to only MZ_NO_FLUSH or MZ_FINISH.
- [`archive\zlib__compressBound`](../../docs/core_catalog/bindings/base_zlib.lm3#L976)
- [`archive\zlib__deflateBound`](../../docs/core_catalog/bindings/base_zlib.lm3#L1122)

<a id="example-capi_0ee85d15bc2c0093"></a>
#### Example: `archive\LZ4_compressBound`

Size a destination buffer before compressing a ten-byte input block.

```lmx
Examples:
    usage:
        int: inputSize 10
        return: int
        run:
            return: C99Direct_capi_0ee85d15bc2c0093\invoke(inputSize := inputSize)
```

Conditions of this example:

- A positive compressBound result is a safe destination capacity for this raw block API; it is not the compressed byte count or the size of an LZ4 frame.

The example check expects: `26`.

[LMX example](../../docs/core_catalog/bindings/systems_lz4.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/systems_lz4.help.lmx#L58)

The help tests cover these input values:

| Arguments | Result |
| --- | --- |
| `inputSize := 0` | `16` |
| `inputSize := 10` | `26` |
| `inputSize := 257` | `274` |

<a id="example-capi_c96172ff21b7735e"></a>
#### Example: `archive\zlib__compressBound`

Compute the conservative output capacity for 100 source bytes.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `sourceLen` | `100` — The source length in bytes. |

The example check expects: `113`.

[LMX example](../../docs/core_catalog/bindings/base_zlib.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/base_zlib.help.lmx#L65)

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

- [`archive\LZ4F_createCompressionContext`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1188) — The first thing to do is to create a compressionContext object, which will keep track of operation state during streaming compression.
- [`archive\LZ4F_createCompressionContext_advanced`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1201)
- [`archive\LZ4F_freeCompressionContext`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1315)
- [`archive\LZ4_compress_HC_extStateHC_fastReset`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1702) — A variant of LZ4_compress_HC_extStateHC().
- [`archive\LZ4_compress_fast_extState_fastReset`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1816) — A variant of LZ4_compress_fast_extState().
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
- [`archive\zlib__deflateReset`](../../docs/core_catalog/bindings/base_zlib.lm3#L1263) — This function is equivalent to deflateEnd followed by deflateInit, but does not free and reallocate the internal compression state.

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

- [`archive\LZ4F_compressBegin_usingCDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1036)
- [`archive\LZ4F_compressBegin_usingDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1052)
- [`archive\LZ4F_compressFrame_usingCDict`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1126)
- [`archive\ZSTD_compressBegin_usingCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2362)
- [`archive\ZSTD_compressBegin_usingCDict_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2375)
- [`archive\ZSTD_compressBegin_usingDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2390)
- [`archive\ZSTD_compress_usingCDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2575) — Compression using a digested Dictionary.
- [`archive\ZSTD_compress_usingCDict_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2592)
- [`archive\ZSTD_compress_usingDict`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2610) — Compression at an explicit compression level using a Dictionary.
- [`archive\ZSTD_registerSequenceProducer`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3831) — Instruct zstd to use a block-level external sequence producer function.
- [`archive\deflateGetDictionary`](../../docs/core_catalog/bindings/base_zlib.lm3#L1173)
- [`archive\deflateSetDictionary`](../../docs/core_catalog/bindings/base_zlib.lm3#L1287) — Initializes the compression dictionary from the given byte sequence without producing any compressed output.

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

- [`archive\LZ4F_compressBegin`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1021) — will write the frame header into dstBuffer.
- [`archive\LZ4F_compressEnd`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1082) — To properly finish an LZ4 frame, invoke LZ4F_compressEnd().
- [`archive\LZ4F_compressUpdate`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1144) — LZ4F_compressUpdate() can be called repetitively to compress as much data as necessary.
- [`archive\LZ4F_uncompressedUpdate`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1522)
- [`archive\LZ4_compress_HC_continue`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1636)
- [`archive\LZ4_compress_fast_continue`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1782) — Compress 'src' content using data from previously compressed blocks, for better compression ratio. 'dst' buffer must be already allocated.
- [`archive\ZSTD_compressBegin`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2333)
- [`archive\ZSTD_compressBegin_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2346)
- [`archive\ZSTD_compressContinue`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2438)
- [`archive\ZSTD_compressEnd`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2454)
- [`archive\ZSTD_compressStream`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2508) — Alternative for ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue).
- [`archive\ZSTD_compressStream2`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2522)
- [`archive\ZSTD_compressStream2_simpleArgs`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2537) — Same as ZSTD_compressStream2(), but using only integral types as arguments.
- [`archive\deflateCopy`](../../docs/core_catalog/bindings/base_zlib.lm3#L1148) — Sets the destination stream as a complete copy of the source stream.
- [`archive\deflatePending`](../../docs/core_catalog/bindings/base_zlib.lm3#L1235) — deflatePending() returns the number of bytes and bits of output that have been generated, but not yet provided in the available output.
- [`archive\deflatePrime`](../../docs/core_catalog/bindings/base_zlib.lm3#L1249) — deflatePrime() inserts bits in the deflate output stream.
- [`archive\deflateSetHeader`](../../docs/core_catalog/bindings/base_zlib.lm3#L1301) — deflateSetHeader() provides gzip header information for when a gzip stream is requested by deflateInit2(). deflateSetHeader() may be called after deflateInit2() or deflateReset() and before the first call of deflate().
- [`archive\deflateUsed`](../../docs/core_catalog/bindings/base_zlib.lm3#L1330) — deflateUsed() returns in *bits the most recent number of deflate bits used in the last byte when flushing to a byte boundary.
- [`archive\heatshrink_encoder_finish`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L210)
- [`archive\heatshrink_encoder_poll`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L234)
- [`archive\heatshrink_encoder_sink`](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3#L261)
- [`archive\miniz__deflateEnd`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1312)
- [`archive\mz_deflateEnd`](../../docs/core_catalog/bindings/systems_miniz.lm3#L1567)
- [`archive\zlib__deflateEnd`](../../docs/core_catalog/bindings/base_zlib.lm3#L1161) — All dynamically allocated data structures for this stream are freed.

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

- [`archive\LZ4F_compressFrame`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1097) — Compress srcBuffer content into an LZ4-compressed frame.
- [`archive\LZ4F_compressionLevel_max`](../../docs/core_catalog/bindings/systems_lz4.lm3#L949)
- [`archive\LZ4_compress_HC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1620) — Compress data from `src` into `dst`, using the powerful but slower "HC" algorithm. `dst` must be already allocated.
- [`archive\LZ4_compress_HC_extStateHC`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1685)
- [`archive\LZ4_compress_default`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1719) — Compresses 'srcSize' bytes from buffer 'src' into already allocated 'dst' buffer of size 'dstCapacity'.
- [`archive\LZ4_compress_fast`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1766) — Same as LZ4_compress_default(), but allows selection of "acceleration" factor.
- [`archive\LZ4_compress_fast_extState`](../../docs/core_catalog/bindings/systems_lz4.lm3#L1799)
- [`archive\LZ4_setCompressionLevel`](../../docs/core_catalog/bindings/systems_lz4.lm3#L2188) — v1.8.0+ (experimental) It's possible to change compression level between successive invocations of LZ4_compress_HC_continue*() for dynamic adaptation.
- [`archive\Lzma2Enc_Encode2`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4107)
- [`archive\Lzma86_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4179)
- [`archive\LzmaCompress`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4211)
- [`archive\LzmaEnc_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4420)
- [`archive\LzmaEnc_MemEncode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4449)
- [`archive\LzmaEncode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L4509)
- [`archive\XzEnc_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L5953)
- [`archive\Xz_Encode`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6190)
- [`archive\Xz_EncodeEmpty`](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3#L6205)
- [`archive\ZSTD_compress`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2301) — Compresses `src` content as a single zstd compressed frame into already allocated `dst`.
- [`archive\ZSTD_compress2`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2317) — Behave the same as ZSTD_compressCCtx(), but compression parameters are set using the advanced API. (note that this entry point doesn't even expose a compression level parameter).
- [`archive\ZSTD_compressBlock`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2405)
- [`archive\ZSTD_compressCCtx`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2421) — Same as ZSTD_compress(), using an explicit ZSTD_CCtx.
- [`archive\ZSTD_compressSequences`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2470) — Compress an array of ZSTD_Sequence, associated with @src buffer, into dst. @src contains the entire input (not just the literals).
- [`archive\ZSTD_compressSequencesAndLiterals`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2488) — This is a variant of ZSTD_compressSequences() which, instead of receiving (src,srcSize) as input parameter, receives (literals,litSize), aka all the literals, already extracted and laid out into a single continuous buffer.
- [`archive\ZSTD_compress_advanced`](../../docs/core_catalog/bindings/archives_zstd.lm3#L2556)
- [`archive\ZSTD_generateSequences`](../../docs/core_catalog/bindings/archives_zstd.lm3#L3317)
- [`archive\compress2_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L960) — Compresses the source buffer into the destination buffer.
- [`archive\compress_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L1000) — Compresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer.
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
- [`archive\tdefl_compress_buffer`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2818) — tdefl_compress_buffer() always consumes the entire input buffer.
- [`archive\tdefl_compress_mem_to_heap`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2833)
- [`archive\tdefl_compress_mem_to_mem`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2848)
- [`archive\tdefl_compress_mem_to_output`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2864)
- [`archive\tdefl_get_prev_return_status`](../../docs/core_catalog/bindings/systems_miniz.lm3#L2929)
- [`archive\uncompress2_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L2089) — Same as uncompress, except that sourceLen is a pointer, where the length of the source is *sourceLen.
- [`archive\uncompress_z`](../../docs/core_catalog/bindings/base_zlib.lm3#L2104) — Decompresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer.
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
- [`archive\zlib__deflate`](../../docs/core_catalog/bindings/base_zlib.lm3#L1109) — deflate compresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full.
- [`archive\zlib__uncompress`](../../docs/core_catalog/bindings/base_zlib.lm3#L2059)
- [`archive\zlib__uncompress2`](../../docs/core_catalog/bindings/base_zlib.lm3#L2074)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
