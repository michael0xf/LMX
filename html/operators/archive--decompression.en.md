# Decompression

Decompression — the heatshrink, LZ4, LZMA SDK, miniz, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Group: `archive`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx) |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_zstd.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_zstd.lmx) |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_zlib.lm3) | [Catalog](../../docs/core_catalog/catalog/base_zlib.lmx) |
| heatshrink | [Help](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_heatshrink.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx) |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_lz4.lmx) |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_miniz.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_miniz.lmx) |

<a id="purpose-decompression"></a>
## Decompression

- [`archive\AesCbc_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L92)
- [`archive\AesCbc_Decode_HW`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L93)
- [`archive\AesCbc_Decode_HW_256`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L94)
- [`archive\Bcj2Dec_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L111)
- [`archive\Bcj2Dec_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L112)
- [`archive\Delta_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L172)
- [`archive\LZ4F_createDecompressionContext`](../../docs/core_catalog/catalog/systems_lz4.lmx#L80) — Create an LZ4F_dctx object, to track all decompression operations. @version provided MUST be LZ4F_VERSION. @dctxPtr MUST be valid.
- [`archive\LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/catalog/systems_lz4.lmx#L81)
- [`archive\LZ4F_decompress`](../../docs/core_catalog/catalog/systems_lz4.lmx#L83) — Incrementally decompresses an LZ4 frame into user-provided buffers.
- [`archive\LZ4F_decompress_usingDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L84)
- [`archive\LZ4F_freeDecompressionContext`](../../docs/core_catalog/catalog/systems_lz4.lmx#L88)
- [`archive\LZ4F_resetDecompressionContext`](../../docs/core_catalog/catalog/systems_lz4.lmx#L101) — added in v1.8.0 In case of an error, the context is left in "undefined" state.
- [`archive\LZ4_createStreamDecode`](../../docs/core_catalog/catalog/systems_lz4.lmx#L135)
- [`archive\LZ4_decoderRingBufferSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L137)
- [`archive\LZ4_decompress_fast`](../../docs/core_catalog/catalog/systems_lz4.lmx#L138)
- [`archive\LZ4_decompress_fast_continue`](../../docs/core_catalog/catalog/systems_lz4.lmx#L139)
- [`archive\LZ4_decompress_fast_usingDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L140)
- [`archive\LZ4_decompress_safe`](../../docs/core_catalog/catalog/systems_lz4.lmx#L141)
- [`archive\LZ4_decompress_safe_continue`](../../docs/core_catalog/catalog/systems_lz4.lmx#L142) — This decoding function allows decompression of consecutive blocks in "streaming" mode.
- [`archive\LZ4_decompress_safe_partial`](../../docs/core_catalog/catalog/systems_lz4.lmx#L143) — Decompress an LZ4 compressed block, of size 'srcSize' at position 'src', into destination buffer 'dst' of size 'dstCapacity'.
- [`archive\LZ4_decompress_safe_partial_usingDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L144) — Behaves the same as LZ4_decompress_safe_partial() with the added ability to specify a memory segment for past data.
- [`archive\LZ4_decompress_safe_usingDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L145) — Works the same as a combination of LZ4_setStreamDecode() followed by LZ4_decompress_safe_continue() However, it's stateless: it doesn't need any LZ4_streamDecode_t state.
- [`archive\LZ4_favorDecompressionSpeed`](../../docs/core_catalog/catalog/systems_lz4.lmx#L146)
- [`archive\LZ4_freeStreamDecode`](../../docs/core_catalog/catalog/systems_lz4.lmx#L148)
- [`archive\LZ4_setStreamDecode`](../../docs/core_catalog/catalog/systems_lz4.lmx#L162) — An LZ4_streamDecode_t context can be allocated once and re-used multiple times.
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
- [`archive\Lzma86_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L276) — In: dest - output data destLen - output data size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size Return code: SZ_OK - OK SZ_ERROR_DATA - Data error SZ_ERROR_MEM - Memory allocation error SZ_ERROR_UNSUPPORTED - unsupported file SZ_ERROR_INPUT_EOF - it needs more bytes in input buffer
- [`archive\Lzma86_GetUnpackSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L278) — In: src - input data srcLen - input data size Out: unpackSize - size of uncompressed stream Return code: SZ_OK - OK SZ_ERROR_INPUT_EOF - Error in headers
- [`archive\LzmaDec_Allocate`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L280)
- [`archive\LzmaDec_AllocateProbs`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L281)
- [`archive\LzmaDec_DecodeToBuf`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L284)
- [`archive\LzmaDec_DecodeToDic`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L285)
- [`archive\LzmaDec_Free`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L286)
- [`archive\LzmaDec_FreeProbs`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L287)
- [`archive\LzmaDec_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L288)
- [`archive\LzmaDecode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L289)
- [`archive\LzmaProps_Decode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L302) — LzmaProps_Decode - decodes properties
- [`archive\MtDecThread_FreeInBufs`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L347)
- [`archive\MtDec_Code`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L348) — MtDec_Code() returns: SZ_OK - in most cases MY_SRes_HRESULT_FROM_WRes(WRes_error) - in case of unexpected error in threading function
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
- [`archive\XzUnpacker_GetExtraSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L512) — XzUnpacker_GetExtraSize() returns then number of unconfirmed bytes, if it's in (XZ_STATE_STREAM_HEADER) state or in (XZ_STATE_STREAM_PADDING) state.
- [`archive\XzUnpacker_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L514)
- [`archive\XzUnpacker_IsBlockFinished`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L515)
- [`archive\XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L516)
- [`archive\XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L517)
- [`archive\XzUnpacker_SetOutBuf`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L518)
- [`archive\Xz_GetUnpackSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L526)
- [`archive\Xzs_GetUnpackSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L536)
- [`archive\ZSTD_decodingBufferSize_min`](../../docs/core_catalog/catalog/archives_zstd.lmx#L155)
- [`archive\ZSTD_decompress`](../../docs/core_catalog/catalog/archives_zstd.lmx#L156) — `compressedSize` : must be the _exact_ size of some number of compressed and/or skippable frames.
- [`archive\ZSTD_decompressBegin`](../../docs/core_catalog/catalog/archives_zstd.lmx#L157) — Initialize the bufferless decoder to start a new frame without a dictionary.
- [`archive\ZSTD_decompressBegin_usingDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L158)
- [`archive\ZSTD_decompressBegin_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L159)
- [`archive\ZSTD_decompressBlock`](../../docs/core_catalog/catalog/archives_zstd.lmx#L160)
- [`archive\ZSTD_decompressBound`](../../docs/core_catalog/catalog/archives_zstd.lmx#L161) — `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)
- [`archive\ZSTD_decompressContinue`](../../docs/core_catalog/catalog/archives_zstd.lmx#L162) — Decode the next part of a frame initialized with ZSTD_decompressBegin() or one of its dictionary-taking variants.
- [`archive\ZSTD_decompressDCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L163)
- [`archive\ZSTD_decompressStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L164)
- [`archive\ZSTD_decompressStream_simpleArgs`](../../docs/core_catalog/catalog/archives_zstd.lmx#L165) — Same as ZSTD_decompressStream(), but using only integral types as arguments.
- [`archive\ZSTD_decompress_usingDDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L166) — Decompression using a digested Dictionary.
- [`archive\ZSTD_decompress_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L167) — Decompression using a known Dictionary.
- [`archive\ZSTD_decompressionMargin`](../../docs/core_catalog/catalog/archives_zstd.lmx#L168) — Zstd supports in-place decompression, where the input and output buffers overlap.
- [`archive\ZSTD_findDecompressedSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L183) — `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)
- [`archive\ZSTD_getDecompressedSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L199)
- [`archive\ZSTD_nextSrcSizeToDecompress`](../../docs/core_catalog/catalog/archives_zstd.lmx#L236)
- [`archive\heatshrink_decoder_alloc`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L48)
- [`archive\heatshrink_decoder_finish`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L49)
- [`archive\heatshrink_decoder_free`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L50)
- [`archive\heatshrink_decoder_poll`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L51)
- [`archive\heatshrink_decoder_reset`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L52)
- [`archive\heatshrink_decoder_sink`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L53)
- [`archive\inflateBack`](../../docs/core_catalog/catalog/base_zlib.lmx#L133) — inflateBack() does a raw inflate with a single call using a call-back interface for input and output.
- [`archive\inflateBackEnd`](../../docs/core_catalog/catalog/base_zlib.lmx#L134) — All memory allocated by inflateBackInit() is freed.
- [`archive\inflateBackInit_`](../../docs/core_catalog/catalog/base_zlib.lmx#L136)
- [`archive\inflateCodesUsed`](../../docs/core_catalog/catalog/base_zlib.lmx#L137)
- [`archive\inflateCopy`](../../docs/core_catalog/catalog/base_zlib.lmx#L138) — Sets the destination stream as a complete copy of the source stream.
- [`archive\inflateGetDictionary`](../../docs/core_catalog/catalog/base_zlib.lmx#L140)
- [`archive\inflateGetHeader`](../../docs/core_catalog/catalog/base_zlib.lmx#L141) — inflateGetHeader() requests that gzip header information be stored in the provided gz_header structure. inflateGetHeader() may be called after inflateInit2() or inflateReset(), and before the first call of inflate().
- [`archive\inflateInit`](../../docs/core_catalog/catalog/systems_miniz.lmx#L80)
- [`archive\inflateInit2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L81)
- [`archive\inflateInit2_`](../../docs/core_catalog/catalog/base_zlib.lmx#L144)
- [`archive\inflateInit_`](../../docs/core_catalog/catalog/base_zlib.lmx#L145)
- [`archive\inflateMark`](../../docs/core_catalog/catalog/base_zlib.lmx#L146) — This function returns two values, one in the lower 16 bits of the return value, and the other in the remaining upper bits, obtained by shifting the return value down 16 bits.
- [`archive\inflatePrime`](../../docs/core_catalog/catalog/base_zlib.lmx#L147) — This function inserts bits in the inflate input stream.
- [`archive\inflateReset2`](../../docs/core_catalog/catalog/base_zlib.lmx#L149) — This function is the same as inflateReset, but it also permits changing the wrap and window size requests.
- [`archive\inflateResetKeep`](../../docs/core_catalog/catalog/base_zlib.lmx#L150)
- [`archive\inflateSetDictionary`](../../docs/core_catalog/catalog/base_zlib.lmx#L151) — Initializes the decompression dictionary from the given uncompressed byte sequence.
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
- [`archive\zlib__inflate`](../../docs/core_catalog/catalog/base_zlib.lmx#L132) — inflate decompresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full.
- [`archive\zlib__inflateEnd`](../../docs/core_catalog/catalog/base_zlib.lmx#L139) — All dynamically allocated data structures for this stream are freed.
- [`archive\zlib__inflateReset`](../../docs/core_catalog/catalog/base_zlib.lmx#L148) — This function is equivalent to inflateEnd followed by inflateInit, but does not free and reallocate the internal decompression state.

<a id="example-capi_0789c79a656d9661"></a>
### Example: `archive\heatshrink_decoder_finish`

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

[Example and result check](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
