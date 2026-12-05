# Decompression

Decompression — the heatshrink, LZ4, LZMA SDK, miniz, zlib and Zstandard libraries.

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

<a id="purpose-decompression"></a>
## Decompression

A decoder receives compressed bytes and available output space. Streaming keeps a context between chunks, tracks consumed and produced bytes, and checks stream completion separately.

### Block transforms and encryption

AES, BCJ2 and Delta transform blocks using their own algorithms; their state is separate from compression-codec state.

- `archive\AesCbc_Decode`
- `archive\AesCbc_Decode_HW`
- `archive\AesCbc_Decode_HW_256`
- `archive\Bcj2Dec_Decode`
- `archive\Bcj2Dec_Init`
- `archive\Delta_Decode`

### Size bounds and parameters

- `archive\LZ4_decoderRingBufferSize`
- `archive\Lzma2DecMtProps_Init`
- `archive\Lzma86_GetUnpackSize` — In: src - input data srcLen - input data size Out: unpackSize - size of uncompressed stream Return code: SZ_OK - OK SZ_ERROR_INPUT_EOF - Error in headers
- `archive\LzmaProps_Decode` — LzmaProps_Decode - decodes properties
- `archive\SzAr_GetFolderUnpackSize`
- `archive\XzDecMtProps_Init`
- `archive\XzUnpacker_GetExtraSize` — XzUnpacker_GetExtraSize() returns then number of unconfirmed bytes, if it's in (XZ_STATE_STREAM_HEADER) state or in (XZ_STATE_STREAM_PADDING) state.
- `archive\Xz_GetUnpackSize`
- `archive\Xzs_GetUnpackSize`
- `archive\ZSTD_decodingBufferSize_min`
- `archive\ZSTD_decompressBound` — `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)
- `archive\ZSTD_findDecompressedSize` — `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)
- `archive\ZSTD_getDecompressedSize`
- `archive\ZSTD_nextSrcSizeToDecompress`

### Creating, resetting and releasing contexts

- `archive\LZ4F_createDecompressionContext` — Create an LZ4F_dctx object, to track all decompression operations. @version provided MUST be LZ4F_VERSION. @dctxPtr MUST be valid.
- `archive\LZ4F_createDecompressionContext_advanced`
- `archive\LZ4F_freeDecompressionContext`
- `archive\LZ4F_resetDecompressionContext` — added in v1.8.0 In case of an error, the context is left in "undefined" state.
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
- `archive\inflateReset2` — This function is the same as inflateReset, but it also permits changing the wrap and window size requests.
- `archive\inflateResetKeep`
- `archive\miniz__inflateReset`
- `archive\mz_inflateInit`
- `archive\mz_inflateInit2`
- `archive\mz_inflateReset`
- `archive\tinfl_decompressor_alloc`
- `archive\tinfl_decompressor_free`
- `archive\zlib__inflateReset` — This function is equivalent to inflateEnd followed by inflateInit, but does not free and reallocate the internal decompression state.

### Dictionaries and prepared states

- `archive\LZ4F_decompress_usingDict`
- `archive\LZ4_decompress_fast_usingDict`
- `archive\LZ4_decompress_safe_partial_usingDict` — Behaves the same as LZ4_decompress_safe_partial() with the added ability to specify a memory segment for past data.
- `archive\LZ4_decompress_safe_usingDict` — Works the same as a combination of LZ4_setStreamDecode() followed by LZ4_decompress_safe_continue() However, it's stateless: it doesn't need any LZ4_streamDecode_t state.
- `archive\ZSTD_decompressBegin_usingDDict`
- `archive\ZSTD_decompressBegin_usingDict`
- `archive\ZSTD_decompress_usingDDict` — Decompression using a digested Dictionary.
- `archive\ZSTD_decompress_usingDict` — Decompression using a known Dictionary.
- `archive\inflateGetDictionary`
- `archive\inflateSetDictionary` — Initializes the decompression dictionary from the given uncompressed byte sequence.

### Processing successive chunks

- `archive\LZ4_decompress_fast_continue`
- `archive\LZ4_decompress_safe_continue` — This decoding function allows decompression of consecutive blocks in "streaming" mode.
- `archive\LZ4_setStreamDecode` — An LZ4_streamDecode_t context can be allocated once and re-used multiple times.
- `archive\XzUnpacker_Code`
- `archive\XzUnpacker_CodeFull`
- `archive\XzUnpacker_Construct`
- `archive\XzUnpacker_IsBlockFinished`
- `archive\XzUnpacker_IsStreamWasFinished`
- `archive\XzUnpacker_PrepareToRandomBlockDecoding`
- `archive\XzUnpacker_SetOutBuf`
- `archive\ZSTD_decompressBegin` — Initialize the bufferless decoder to start a new frame without a dictionary.
- `archive\ZSTD_decompressContinue` — Decode the next part of a frame initialized with ZSTD_decompressBegin() or one of its dictionary-taking variants.
- `archive\ZSTD_decompressStream`
- `archive\ZSTD_decompressStream_simpleArgs` — Same as ZSTD_decompressStream(), but using only integral types as arguments.
- `archive\heatshrink_decoder_finish`
- `archive\heatshrink_decoder_poll`
- `archive\heatshrink_decoder_sink`
- `archive\inflateBackEnd` — All memory allocated by inflateBackInit() is freed.
- `archive\inflateCodesUsed`
- `archive\inflateCopy` — Sets the destination stream as a complete copy of the source stream.
- `archive\inflatePrime` — This function inserts bits in the inflate input stream.
- `archive\miniz__inflateEnd`
- `archive\mz_inflateEnd`
- `archive\zlib__inflateEnd` — All dynamically allocated data structures for this stream are freed.

<a id="example-capi_0789c79a656d9661"></a>
#### Example: `archive\heatshrink_decoder_finish`

Check that finish reports MORE while a literal-A compressed stream has been sunk but not polled.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_hsd` | A reset decoder with window_sz2=8 and lookahead_sz2=4, successfully sunk with both bytes 0xA0,0x80 and not yet polled. |

Conditions of this example:

- Use matching encoder/decoder window parameters. The bytes contain a literal marker and ASCII A, followed by zero padding.
- The fixture checks the sink result and consumed-byte count. After the assertion, drain output and finish before releasing the decoder.
- The fixture owns the decoder and its input/output storage; finish does not consume the pending bytes.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx#L85)

### Processing a complete block

- `archive\LZ4F_decompress` — Incrementally decompresses an LZ4 frame into user-provided buffers.
- `archive\LZ4_decompress_fast`
- `archive\LZ4_decompress_safe`
- `archive\LZ4_decompress_safe_partial` — Decompress an LZ4 compressed block, of size 'srcSize' at position 'src', into destination buffer 'dst' of size 'dstCapacity'.
- `archive\LZ4_favorDecompressionSpeed`
- `archive\Lzma2DecMt_Decode`
- `archive\Lzma2DecMt_Read`
- `archive\Lzma2Dec_DecodeToBuf`
- `archive\Lzma2Dec_DecodeToDic`
- `archive\Lzma2Dec_Parse`
- `archive\Lzma2Decode`
- `archive\Lzma86_Decode` — In: dest - output data destLen - output data size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size Return code: SZ_OK - OK SZ_ERROR_DATA - Data error SZ_ERROR_MEM - Memory allocation error SZ_ERROR_UNSUPPORTED - unsupported file SZ_ERROR_INPUT_EOF - it needs more bytes in input buffer
- `archive\LzmaDec_DecodeToBuf`
- `archive\LzmaDec_DecodeToDic`
- `archive\LzmaDecode`
- `archive\MtDec_Code` — MtDec_Code() returns: SZ_OK - in most cases MY_SRes_HRESULT_FROM_WRes(WRes_error) - in case of unexpected error in threading function
- `archive\MtDec_Construct`
- `archive\MtDec_Destruct`
- `archive\MtDec_GetCrossBuff`
- `archive\MtDec_PrepareRead`
- `archive\MtDec_Read`
- `archive\Ppmd7a_DecodeSymbol`
- `archive\Ppmd7z_DecodeSymbol`
- `archive\SzAr_DecodeFolder`
- `archive\XzDecMt_Decode`
- `archive\ZSTD_decompress` — `compressedSize` : must be the _exact_ size of some number of compressed and/or skippable frames.
- `archive\ZSTD_decompressBlock`
- `archive\ZSTD_decompressDCtx`
- `archive\ZSTD_decompressionMargin` — Zstd supports in-place decompression, where the input and output buffers overlap.
- `archive\inflateBack` — inflateBack() does a raw inflate with a single call using a call-back interface for input and output.
- `archive\inflateGetHeader` — inflateGetHeader() requests that gzip header information be stored in the provided gz_header structure. inflateGetHeader() may be called after inflateInit2() or inflateReset(), and before the first call of inflate().
- `archive\inflateMark` — This function returns two values, one in the lower 16 bits of the return value, and the other in the remaining upper bits, obtained by shifting the return value down 16 bits.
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
- `archive\zlib__inflate` — inflate decompresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full.
- `archive\LzmaUncompress`

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
