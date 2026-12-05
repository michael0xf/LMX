# Compression

Compression — the heatshrink, LZ4, LZMA SDK, miniz, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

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

- `archive\AesCbc_Encode`
- `archive\AesCbc_Encode_HW`
- `archive\Aes_SetKey_Enc`
- `archive\Bcj2Enc_Encode` — at exit: p->State < BCJ2_NUM_STREAMS : we need more buffer space for output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : we need more data in input src stream (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : after fully encoded stream
- `archive\Bcj2Enc_Init`
- `archive\Delta_Encode`

### Size bounds and parameters

- `archive\LZ4F_compressBound`
- `archive\LZ4F_compressFrameBound` — Returns the maximum possible compressed size with LZ4F_compressFrame() given srcSize and preferences. `preferencesPtr` is optional.
- `archive\LZ4_compressBound` — Provides the maximum size that LZ4 compression may output in a "worst case" scenario (input data not compressible) This function is primarily useful for memory allocation purposes (destination buffer size).
- `archive\LZ4_compress_HC_continue_destSize` — v1.9.0+ Similar to LZ4_compress_HC_continue(), but will read as much data as possible from `src` to fit into `targetDstSize` budget.
- `archive\LZ4_compress_HC_destSize` — v1.9.0+ Will compress as much data as possible from `src` to fit into `targetDstSize` budget.
- `archive\LZ4_compress_destSize` — Reverse the logic : compresses as much data as possible from 'src' buffer into already allocated buffer 'dst', of size >= 'dstCapacity'.
- `archive\LZ4_compress_destSize_extState` — introduced in v1.10.0 Same as LZ4_compress_destSize(), but using an externally allocated state.
- `archive\Lzma2EncProps_Init`
- `archive\Lzma2EncProps_Normalize`
- `archive\Lzma2Enc_SetDataSize`
- `archive\Lzma2Enc_SetProps`
- `archive\Lzma2Enc_WriteProperties`
- `archive\LzmaEncProps_GetDictSize`
- `archive\LzmaEncProps_Init`
- `archive\LzmaEncProps_Normalize`
- `archive\LzmaEnc_IsWriteEndMark`
- `archive\LzmaEnc_SetDataSize`
- `archive\LzmaEnc_SetProps`
- `archive\LzmaEnc_WriteProperties`
- `archive\XzEnc_SetDataSize`
- `archive\XzEnc_SetProps`
- `archive\XzFilterProps_Init`
- `archive\XzProps_Init`
- `archive\Xz_GetPackSize`
- `archive\ZSTD_CCtxParams_registerSequenceProducer` — Same as ZSTD_registerSequenceProducer(), but operates on ZSTD_CCtx_params.
- `archive\ZSTD_compressBound`
- `archive\ZSTD_findFrameCompressedSize`
- `archive\ZSTD_sequenceBound` — `srcSize` : size of the input buffer
- `archive\compressBound_z` — compressBound() returns an upper bound on the compressed size after compress() or compress2() on sourceLen bytes.
- `archive\deflateBound_z` — deflateBound() returns an upper bound on the compressed size after deflation of sourceLen bytes.
- `archive\deflateParams` — Dynamically update the compression level and compression strategy.
- `archive\deflateTune` — Fine tune deflate's internal compression parameters.
- `archive\miniz__compressBound`
- `archive\miniz__deflateBound`
- `archive\mz_compressBound` — mz_compressBound() returns a (very) conservative upper bound on the amount of data that could be generated by calling mz_compress().
- `archive\mz_deflateBound` — mz_deflateBound() returns a (very) conservative upper bound on the amount of data that could be generated by deflate(), assuming flush is set to only MZ_NO_FLUSH or MZ_FINISH.
- `archive\zlib__compressBound`
- `archive\zlib__deflateBound`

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

- `archive\LZ4F_createCompressionContext` — The first thing to do is to create a compressionContext object, which will keep track of operation state during streaming compression.
- `archive\LZ4F_createCompressionContext_advanced`
- `archive\LZ4F_freeCompressionContext`
- `archive\LZ4_compress_HC_extStateHC_fastReset` — A variant of LZ4_compress_HC_extStateHC().
- `archive\LZ4_compress_fast_extState_fastReset` — A variant of LZ4_compress_fast_extState().
- `archive\Lzma2Enc_Create`
- `archive\Lzma2Enc_Destroy`
- `archive\LzmaEnc_Create`
- `archive\LzmaEnc_Destroy`
- `archive\XzEnc_Create`
- `archive\XzEnc_Destroy`
- `archive\deflateInit`
- `archive\deflateInit2`
- `archive\deflateInit2_`
- `archive\deflateInit_`
- `archive\deflateResetKeep`
- `archive\heatshrink_encoder_alloc`
- `archive\heatshrink_encoder_free`
- `archive\heatshrink_encoder_reset`
- `archive\miniz__deflateReset`
- `archive\mz_deflateInit`
- `archive\mz_deflateInit2`
- `archive\mz_deflateReset`
- `archive\tdefl_compressor_alloc`
- `archive\tdefl_compressor_free`
- `archive\tdefl_init`
- `archive\zlib__deflateReset` — This function is equivalent to deflateEnd followed by deflateInit, but does not free and reallocate the internal compression state.

### Dictionaries and prepared states

- `archive\LZ4F_compressBegin_usingCDict`
- `archive\LZ4F_compressBegin_usingDict`
- `archive\LZ4F_compressFrame_usingCDict`
- `archive\ZSTD_compressBegin_usingCDict`
- `archive\ZSTD_compressBegin_usingCDict_advanced`
- `archive\ZSTD_compressBegin_usingDict`
- `archive\ZSTD_compress_usingCDict` — Compression using a digested Dictionary.
- `archive\ZSTD_compress_usingCDict_advanced`
- `archive\ZSTD_compress_usingDict` — Compression at an explicit compression level using a Dictionary.
- `archive\ZSTD_registerSequenceProducer` — Instruct zstd to use a block-level external sequence producer function.
- `archive\deflateGetDictionary`
- `archive\deflateSetDictionary` — Initializes the compression dictionary from the given byte sequence without producing any compressed output.

### Processing successive chunks

- `archive\LZ4F_compressBegin` — will write the frame header into dstBuffer.
- `archive\LZ4F_compressEnd` — To properly finish an LZ4 frame, invoke LZ4F_compressEnd().
- `archive\LZ4F_compressUpdate` — LZ4F_compressUpdate() can be called repetitively to compress as much data as necessary.
- `archive\LZ4F_uncompressedUpdate`
- `archive\LZ4_compress_HC_continue`
- `archive\LZ4_compress_fast_continue` — Compress 'src' content using data from previously compressed blocks, for better compression ratio. 'dst' buffer must be already allocated.
- `archive\ZSTD_compressBegin`
- `archive\ZSTD_compressBegin_advanced`
- `archive\ZSTD_compressContinue`
- `archive\ZSTD_compressEnd`
- `archive\ZSTD_compressStream` — Alternative for ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue).
- `archive\ZSTD_compressStream2`
- `archive\ZSTD_compressStream2_simpleArgs` — Same as ZSTD_compressStream2(), but using only integral types as arguments.
- `archive\deflateCopy` — Sets the destination stream as a complete copy of the source stream.
- `archive\deflatePending` — deflatePending() returns the number of bytes and bits of output that have been generated, but not yet provided in the available output.
- `archive\deflatePrime` — deflatePrime() inserts bits in the deflate output stream.
- `archive\deflateSetHeader` — deflateSetHeader() provides gzip header information for when a gzip stream is requested by deflateInit2(). deflateSetHeader() may be called after deflateInit2() or deflateReset() and before the first call of deflate().
- `archive\deflateUsed` — deflateUsed() returns in *bits the most recent number of deflate bits used in the last byte when flushing to a byte boundary.
- `archive\heatshrink_encoder_finish`
- `archive\heatshrink_encoder_poll`
- `archive\heatshrink_encoder_sink`
- `archive\miniz__deflateEnd`
- `archive\mz_deflateEnd`
- `archive\zlib__deflateEnd` — All dynamically allocated data structures for this stream are freed.

### Processing a complete block

- `archive\LZ4F_compressFrame` — Compress srcBuffer content into an LZ4-compressed frame.
- `archive\LZ4F_compressionLevel_max`
- `archive\LZ4_compress_HC` — Compress data from `src` into `dst`, using the powerful but slower "HC" algorithm. `dst` must be already allocated.
- `archive\LZ4_compress_HC_extStateHC`
- `archive\LZ4_compress_default` — Compresses 'srcSize' bytes from buffer 'src' into already allocated 'dst' buffer of size 'dstCapacity'.
- `archive\LZ4_compress_fast` — Same as LZ4_compress_default(), but allows selection of "acceleration" factor.
- `archive\LZ4_compress_fast_extState`
- `archive\LZ4_setCompressionLevel` — v1.8.0+ (experimental) It's possible to change compression level between successive invocations of LZ4_compress_HC_continue*() for dynamic adaptation.
- `archive\Lzma2Enc_Encode2`
- `archive\Lzma86_Encode`
- `archive\LzmaCompress`
- `archive\LzmaEnc_Encode`
- `archive\LzmaEnc_MemEncode`
- `archive\LzmaEncode`
- `archive\XzEnc_Encode`
- `archive\Xz_Encode`
- `archive\Xz_EncodeEmpty`
- `archive\ZSTD_compress` — Compresses `src` content as a single zstd compressed frame into already allocated `dst`.
- `archive\ZSTD_compress2` — Behave the same as ZSTD_compressCCtx(), but compression parameters are set using the advanced API. (note that this entry point doesn't even expose a compression level parameter).
- `archive\ZSTD_compressBlock`
- `archive\ZSTD_compressCCtx` — Same as ZSTD_compress(), using an explicit ZSTD_CCtx.
- `archive\ZSTD_compressSequences` — Compress an array of ZSTD_Sequence, associated with @src buffer, into dst. @src contains the entire input (not just the literals).
- `archive\ZSTD_compressSequencesAndLiterals` — This is a variant of ZSTD_compressSequences() which, instead of receiving (src,srcSize) as input parameter, receives (literals,litSize), aka all the literals, already extracted and laid out into a single continuous buffer.
- `archive\ZSTD_compress_advanced`
- `archive\ZSTD_generateSequences`
- `archive\compress2_z` — Compresses the source buffer into the destination buffer.
- `archive\compress_z` — Compresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer.
- `archive\miniz__compress`
- `archive\miniz__compress2`
- `archive\miniz__deflate`
- `archive\miniz__uncompress`
- `archive\miniz__uncompress2`
- `archive\mz_compress`
- `archive\mz_compress2`
- `archive\mz_deflate`
- `archive\mz_uncompress`
- `archive\mz_uncompress2`
- `archive\tdefl_compress`
- `archive\tdefl_compress_buffer` — tdefl_compress_buffer() always consumes the entire input buffer.
- `archive\tdefl_compress_mem_to_heap`
- `archive\tdefl_compress_mem_to_mem`
- `archive\tdefl_compress_mem_to_output`
- `archive\tdefl_get_prev_return_status`
- `archive\uncompress2_z` — Same as uncompress, except that sourceLen is a pointer, where the length of the source is *sourceLen.
- `archive\uncompress_z` — Decompresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer.
- `archive\z7_BranchConvSt_X86_Enc`
- `archive\z7_BranchConv_ARM64_Enc`
- `archive\z7_BranchConv_ARMT_Enc`
- `archive\z7_BranchConv_ARM_Enc`
- `archive\z7_BranchConv_IA64_Enc`
- `archive\z7_BranchConv_PPC_Enc`
- `archive\z7_BranchConv_RISCV_Enc`
- `archive\z7_BranchConv_SPARC_Enc`
- `archive\zlib__compress`
- `archive\zlib__compress2`
- `archive\zlib__deflate` — deflate compresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full.
- `archive\zlib__uncompress`
- `archive\zlib__uncompress2`

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
