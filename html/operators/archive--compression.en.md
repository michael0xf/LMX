# Compression

Compression — the heatshrink, LZ4, LZMA SDK, miniz, zlib and Zstandard libraries.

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

<a id="purpose-compression"></a>
## Compression

- [`archive\AesCbc_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L95)
- [`archive\AesCbc_Encode_HW`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L96)
- [`archive\Aes_SetKey_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L103)
- [`archive\Bcj2Enc_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L116) — at exit: p->State < BCJ2_NUM_STREAMS : we need more buffer space for output stream (bufs[p->State] == lims[p->State]) p->State == BCJ2_ENC_STATE_ORIG : we need more data in input src stream (src == srcLim) p->State == BCJ2_ENC_STATE_FINISHED : after fully encoded stream
- [`archive\Bcj2Enc_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L118)
- [`archive\Delta_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L173)
- [`archive\LZ4F_compressBegin`](../../docs/core_catalog/catalog/systems_lz4.lmx#L66) — will write the frame header into dstBuffer.
- [`archive\LZ4F_compressBegin_usingCDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L67)
- [`archive\LZ4F_compressBegin_usingDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L68)
- [`archive\LZ4F_compressBound`](../../docs/core_catalog/catalog/systems_lz4.lmx#L69)
- [`archive\LZ4F_compressEnd`](../../docs/core_catalog/catalog/systems_lz4.lmx#L70) — To properly finish an LZ4 frame, invoke LZ4F_compressEnd().
- [`archive\LZ4F_compressFrame`](../../docs/core_catalog/catalog/systems_lz4.lmx#L71) — Compress srcBuffer content into an LZ4-compressed frame.
- [`archive\LZ4F_compressFrameBound`](../../docs/core_catalog/catalog/systems_lz4.lmx#L72) — Returns the maximum possible compressed size with LZ4F_compressFrame() given srcSize and preferences. `preferencesPtr` is optional.
- [`archive\LZ4F_compressFrame_usingCDict`](../../docs/core_catalog/catalog/systems_lz4.lmx#L73)
- [`archive\LZ4F_compressUpdate`](../../docs/core_catalog/catalog/systems_lz4.lmx#L74) — LZ4F_compressUpdate() can be called repetitively to compress as much data as necessary.
- [`archive\LZ4F_compressionLevel_max`](../../docs/core_catalog/catalog/systems_lz4.lmx#L75)
- [`archive\LZ4F_createCompressionContext`](../../docs/core_catalog/catalog/systems_lz4.lmx#L78) — The first thing to do is to create a compressionContext object, which will keep track of operation state during streaming compression.
- [`archive\LZ4F_createCompressionContext_advanced`](../../docs/core_catalog/catalog/systems_lz4.lmx#L79)
- [`archive\LZ4F_freeCompressionContext`](../../docs/core_catalog/catalog/systems_lz4.lmx#L87)
- [`archive\LZ4F_uncompressedUpdate`](../../docs/core_catalog/catalog/systems_lz4.lmx#L105)
- [`archive\LZ4_compressBound`](../../docs/core_catalog/catalog/systems_lz4.lmx#L120) — Provides the maximum size that LZ4 compression may output in a "worst case" scenario (input data not compressible) This function is primarily useful for memory allocation purposes (destination buffer size).
- [`archive\LZ4_compress_HC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L121) — Compress data from `src` into `dst`, using the powerful but slower "HC" algorithm. `dst` must be already allocated.
- [`archive\LZ4_compress_HC_continue`](../../docs/core_catalog/catalog/systems_lz4.lmx#L122)
- [`archive\LZ4_compress_HC_continue_destSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L123) — v1.9.0+ Similar to LZ4_compress_HC_continue(), but will read as much data as possible from `src` to fit into `targetDstSize` budget.
- [`archive\LZ4_compress_HC_destSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L124) — v1.9.0+ Will compress as much data as possible from `src` to fit into `targetDstSize` budget.
- [`archive\LZ4_compress_HC_extStateHC`](../../docs/core_catalog/catalog/systems_lz4.lmx#L125)
- [`archive\LZ4_compress_HC_extStateHC_fastReset`](../../docs/core_catalog/catalog/systems_lz4.lmx#L126) — A variant of LZ4_compress_HC_extStateHC().
- [`archive\LZ4_compress_default`](../../docs/core_catalog/catalog/systems_lz4.lmx#L127) — Compresses 'srcSize' bytes from buffer 'src' into already allocated 'dst' buffer of size 'dstCapacity'.
- [`archive\LZ4_compress_destSize`](../../docs/core_catalog/catalog/systems_lz4.lmx#L128) — Reverse the logic : compresses as much data as possible from 'src' buffer into already allocated buffer 'dst', of size >= 'dstCapacity'.
- [`archive\LZ4_compress_destSize_extState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L129) — introduced in v1.10.0 Same as LZ4_compress_destSize(), but using an externally allocated state.
- [`archive\LZ4_compress_fast`](../../docs/core_catalog/catalog/systems_lz4.lmx#L130) — Same as LZ4_compress_default(), but allows selection of "acceleration" factor.
- [`archive\LZ4_compress_fast_continue`](../../docs/core_catalog/catalog/systems_lz4.lmx#L131) — Compress 'src' content using data from previously compressed blocks, for better compression ratio. 'dst' buffer must be already allocated.
- [`archive\LZ4_compress_fast_extState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L132)
- [`archive\LZ4_compress_fast_extState_fastReset`](../../docs/core_catalog/catalog/systems_lz4.lmx#L133) — A variant of LZ4_compress_fast_extState().
- [`archive\LZ4_setCompressionLevel`](../../docs/core_catalog/catalog/systems_lz4.lmx#L161) — v1.8.0+ (experimental) It's possible to change compression level between successive invocations of LZ4_compress_HC_continue*() for dynamic adaptation.
- [`archive\Lzma2EncProps_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L268)
- [`archive\Lzma2EncProps_Normalize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L269)
- [`archive\Lzma2Enc_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L270)
- [`archive\Lzma2Enc_Destroy`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L271)
- [`archive\Lzma2Enc_Encode2`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L272)
- [`archive\Lzma2Enc_SetDataSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L273)
- [`archive\Lzma2Enc_SetProps`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L274)
- [`archive\Lzma2Enc_WriteProperties`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L275)
- [`archive\Lzma86_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L277)
- [`archive\LzmaCompress`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L279)
- [`archive\LzmaEncProps_GetDictSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L290)
- [`archive\LzmaEncProps_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L291)
- [`archive\LzmaEncProps_Normalize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L292)
- [`archive\LzmaEnc_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L293)
- [`archive\LzmaEnc_Destroy`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L294)
- [`archive\LzmaEnc_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L295)
- [`archive\LzmaEnc_IsWriteEndMark`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L296)
- [`archive\LzmaEnc_MemEncode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L297)
- [`archive\LzmaEnc_SetDataSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L298)
- [`archive\LzmaEnc_SetProps`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L299)
- [`archive\LzmaEnc_WriteProperties`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L300)
- [`archive\LzmaEncode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L301)
- [`archive\LzmaUncompress`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L303)
- [`archive\XzEnc_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L496)
- [`archive\XzEnc_Destroy`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L497)
- [`archive\XzEnc_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L498)
- [`archive\XzEnc_SetDataSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L499)
- [`archive\XzEnc_SetProps`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L500)
- [`archive\XzFilterProps_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L501)
- [`archive\XzProps_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L506)
- [`archive\Xz_Encode`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L521)
- [`archive\Xz_EncodeEmpty`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L522)
- [`archive\Xz_GetPackSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L525)
- [`archive\ZSTD_CCtxParams_registerSequenceProducer`](../../docs/core_catalog/catalog/archives_zstd.lmx#L72) — Same as ZSTD_registerSequenceProducer(), but operates on ZSTD_CCtx_params.
- [`archive\ZSTD_CCtx_loadDictionary_byReference`](../../docs/core_catalog/catalog/archives_zstd.lmx#L78) — Same as ZSTD_CCtx_loadDictionary(), but dictionary content is referenced, instead of being copied into CCtx.
- [`archive\ZSTD_DCtx_loadDictionary_byReference`](../../docs/core_catalog/catalog/archives_zstd.lmx#L96) — Same as ZSTD_DCtx_loadDictionary(), but references `dict` content instead of copying it into `dctx`.
- [`archive\ZSTD_compress`](../../docs/core_catalog/catalog/archives_zstd.lmx#L116) — Compresses `src` content as a single zstd compressed frame into already allocated `dst`.
- [`archive\ZSTD_compress2`](../../docs/core_catalog/catalog/archives_zstd.lmx#L117) — Behave the same as ZSTD_compressCCtx(), but compression parameters are set using the advanced API. (note that this entry point doesn't even expose a compression level parameter).
- [`archive\ZSTD_compressBegin`](../../docs/core_catalog/catalog/archives_zstd.lmx#L118)
- [`archive\ZSTD_compressBegin_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L119)
- [`archive\ZSTD_compressBegin_usingCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L120)
- [`archive\ZSTD_compressBegin_usingCDict_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L121)
- [`archive\ZSTD_compressBegin_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L122)
- [`archive\ZSTD_compressBlock`](../../docs/core_catalog/catalog/archives_zstd.lmx#L123)
- [`archive\ZSTD_compressBound`](../../docs/core_catalog/catalog/archives_zstd.lmx#L124)
- [`archive\ZSTD_compressCCtx`](../../docs/core_catalog/catalog/archives_zstd.lmx#L125) — Same as ZSTD_compress(), using an explicit ZSTD_CCtx.
- [`archive\ZSTD_compressContinue`](../../docs/core_catalog/catalog/archives_zstd.lmx#L126)
- [`archive\ZSTD_compressEnd`](../../docs/core_catalog/catalog/archives_zstd.lmx#L127)
- [`archive\ZSTD_compressSequences`](../../docs/core_catalog/catalog/archives_zstd.lmx#L128) — Compress an array of ZSTD_Sequence, associated with @src buffer, into dst. @src contains the entire input (not just the literals).
- [`archive\ZSTD_compressSequencesAndLiterals`](../../docs/core_catalog/catalog/archives_zstd.lmx#L129) — This is a variant of ZSTD_compressSequences() which, instead of receiving (src,srcSize) as input parameter, receives (literals,litSize), aka all the literals, already extracted and laid out into a single continuous buffer.
- [`archive\ZSTD_compressStream`](../../docs/core_catalog/catalog/archives_zstd.lmx#L130) — Alternative for ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue).
- [`archive\ZSTD_compressStream2`](../../docs/core_catalog/catalog/archives_zstd.lmx#L131)
- [`archive\ZSTD_compressStream2_simpleArgs`](../../docs/core_catalog/catalog/archives_zstd.lmx#L132) — Same as ZSTD_compressStream2(), but using only integral types as arguments.
- [`archive\ZSTD_compress_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L133)
- [`archive\ZSTD_compress_usingCDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L134) — Compression using a digested Dictionary.
- [`archive\ZSTD_compress_usingCDict_advanced`](../../docs/core_catalog/catalog/archives_zstd.lmx#L135)
- [`archive\ZSTD_compress_usingDict`](../../docs/core_catalog/catalog/archives_zstd.lmx#L136) — Compression at an explicit compression level using a Dictionary.
- [`archive\ZSTD_createCDict_byReference`](../../docs/core_catalog/catalog/archives_zstd.lmx#L143) — Create a digested dictionary for compression Dictionary content is just referenced, not duplicated.
- [`archive\ZSTD_createDDict_byReference`](../../docs/core_catalog/catalog/archives_zstd.lmx#L150)
- [`archive\ZSTD_findFrameCompressedSize`](../../docs/core_catalog/catalog/archives_zstd.lmx#L184)
- [`archive\ZSTD_generateSequences`](../../docs/core_catalog/catalog/archives_zstd.lmx#L196)
- [`archive\ZSTD_registerSequenceProducer`](../../docs/core_catalog/catalog/archives_zstd.lmx#L238) — Instruct zstd to use a block-level external sequence producer function.
- [`archive\ZSTD_sequenceBound`](../../docs/core_catalog/catalog/archives_zstd.lmx#L241) — `srcSize` : size of the input buffer
- [`archive\compress2_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L59) — Compresses the source buffer into the destination buffer.
- [`archive\compressBound_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L61) — compressBound() returns an upper bound on the compressed size after compress() or compress2() on sourceLen bytes.
- [`archive\compress_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L62) — Compresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer.
- [`archive\deflateBound_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L74) — deflateBound() returns an upper bound on the compressed size after deflation of sourceLen bytes.
- [`archive\deflateCopy`](../../docs/core_catalog/catalog/base_zlib.lmx#L75) — Sets the destination stream as a complete copy of the source stream.
- [`archive\deflateGetDictionary`](../../docs/core_catalog/catalog/base_zlib.lmx#L77)
- [`archive\deflateInit`](../../docs/core_catalog/catalog/systems_miniz.lmx#L74)
- [`archive\deflateInit2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L75)
- [`archive\deflateInit2_`](../../docs/core_catalog/catalog/base_zlib.lmx#L80)
- [`archive\deflateInit_`](../../docs/core_catalog/catalog/base_zlib.lmx#L81)
- [`archive\deflateParams`](../../docs/core_catalog/catalog/base_zlib.lmx#L82) — Dynamically update the compression level and compression strategy.
- [`archive\deflatePending`](../../docs/core_catalog/catalog/base_zlib.lmx#L83) — deflatePending() returns the number of bytes and bits of output that have been generated, but not yet provided in the available output.
- [`archive\deflatePrime`](../../docs/core_catalog/catalog/base_zlib.lmx#L84) — deflatePrime() inserts bits in the deflate output stream.
- [`archive\deflateResetKeep`](../../docs/core_catalog/catalog/base_zlib.lmx#L86)
- [`archive\deflateSetDictionary`](../../docs/core_catalog/catalog/base_zlib.lmx#L87) — Initializes the compression dictionary from the given byte sequence without producing any compressed output.
- [`archive\deflateSetHeader`](../../docs/core_catalog/catalog/base_zlib.lmx#L88) — deflateSetHeader() provides gzip header information for when a gzip stream is requested by deflateInit2(). deflateSetHeader() may be called after deflateInit2() or deflateReset() and before the first call of deflate().
- [`archive\deflateTune`](../../docs/core_catalog/catalog/base_zlib.lmx#L89) — Fine tune deflate's internal compression parameters.
- [`archive\deflateUsed`](../../docs/core_catalog/catalog/base_zlib.lmx#L90) — deflateUsed() returns in *bits the most recent number of deflate bits used in the last byte when flushing to a byte boundary.
- [`archive\heatshrink_encoder_alloc`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L54)
- [`archive\heatshrink_encoder_finish`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L55)
- [`archive\heatshrink_encoder_free`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L56)
- [`archive\heatshrink_encoder_poll`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L57)
- [`archive\heatshrink_encoder_reset`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L58)
- [`archive\heatshrink_encoder_sink`](../../docs/core_catalog/catalog/storage_extra_heatshrink.lmx#L59)
- [`archive\miniz__compress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L67)
- [`archive\miniz__compress2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L68)
- [`archive\miniz__compressBound`](../../docs/core_catalog/catalog/systems_miniz.lmx#L69)
- [`archive\miniz__deflate`](../../docs/core_catalog/catalog/systems_miniz.lmx#L71)
- [`archive\miniz__deflateBound`](../../docs/core_catalog/catalog/systems_miniz.lmx#L72)
- [`archive\miniz__deflateEnd`](../../docs/core_catalog/catalog/systems_miniz.lmx#L73)
- [`archive\miniz__deflateReset`](../../docs/core_catalog/catalog/systems_miniz.lmx#L76)
- [`archive\miniz__uncompress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L214)
- [`archive\miniz__uncompress2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L215)
- [`archive\mz_compress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L88)
- [`archive\mz_compress2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L89)
- [`archive\mz_compressBound`](../../docs/core_catalog/catalog/systems_miniz.lmx#L90) — mz_compressBound() returns a (very) conservative upper bound on the amount of data that could be generated by calling mz_compress().
- [`archive\mz_deflate`](../../docs/core_catalog/catalog/systems_miniz.lmx#L92)
- [`archive\mz_deflateBound`](../../docs/core_catalog/catalog/systems_miniz.lmx#L93) — mz_deflateBound() returns a (very) conservative upper bound on the amount of data that could be generated by deflate(), assuming flush is set to only MZ_NO_FLUSH or MZ_FINISH.
- [`archive\mz_deflateEnd`](../../docs/core_catalog/catalog/systems_miniz.lmx#L94)
- [`archive\mz_deflateInit`](../../docs/core_catalog/catalog/systems_miniz.lmx#L95)
- [`archive\mz_deflateInit2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L96)
- [`archive\mz_deflateReset`](../../docs/core_catalog/catalog/systems_miniz.lmx#L97)
- [`archive\mz_uncompress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L110)
- [`archive\mz_uncompress2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L111)
- [`archive\tdefl_compress`](../../docs/core_catalog/catalog/systems_miniz.lmx#L191)
- [`archive\tdefl_compress_buffer`](../../docs/core_catalog/catalog/systems_miniz.lmx#L192) — tdefl_compress_buffer() always consumes the entire input buffer.
- [`archive\tdefl_compress_mem_to_heap`](../../docs/core_catalog/catalog/systems_miniz.lmx#L193)
- [`archive\tdefl_compress_mem_to_mem`](../../docs/core_catalog/catalog/systems_miniz.lmx#L194)
- [`archive\tdefl_compress_mem_to_output`](../../docs/core_catalog/catalog/systems_miniz.lmx#L195)
- [`archive\tdefl_compressor_alloc`](../../docs/core_catalog/catalog/systems_miniz.lmx#L196)
- [`archive\tdefl_compressor_free`](../../docs/core_catalog/catalog/systems_miniz.lmx#L197)
- [`archive\tdefl_get_prev_return_status`](../../docs/core_catalog/catalog/systems_miniz.lmx#L200)
- [`archive\tdefl_init`](../../docs/core_catalog/catalog/systems_miniz.lmx#L201)
- [`archive\uncompress2_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L159) — Same as uncompress, except that sourceLen is a pointer, where the length of the source is *sourceLen.
- [`archive\uncompress_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L160) — Decompresses the source buffer into the destination buffer. sourceLen is the byte length of the source buffer.
- [`archive\z7_BranchConvSt_X86_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L585)
- [`archive\z7_BranchConv_ARM64_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L587)
- [`archive\z7_BranchConv_ARMT_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L589)
- [`archive\z7_BranchConv_ARM_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L591)
- [`archive\z7_BranchConv_IA64_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L593)
- [`archive\z7_BranchConv_PPC_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L595)
- [`archive\z7_BranchConv_RISCV_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L597)
- [`archive\z7_BranchConv_SPARC_Enc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L599)
- [`archive\zlib__compress`](../../docs/core_catalog/catalog/base_zlib.lmx#L57)
- [`archive\zlib__compress2`](../../docs/core_catalog/catalog/base_zlib.lmx#L58)
- [`archive\zlib__compressBound`](../../docs/core_catalog/catalog/base_zlib.lmx#L60)
- [`archive\zlib__deflate`](../../docs/core_catalog/catalog/base_zlib.lmx#L72) — deflate compresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full.
- [`archive\zlib__deflateBound`](../../docs/core_catalog/catalog/base_zlib.lmx#L73)
- [`archive\zlib__deflateEnd`](../../docs/core_catalog/catalog/base_zlib.lmx#L76) — All dynamically allocated data structures for this stream are freed.
- [`archive\zlib__deflateReset`](../../docs/core_catalog/catalog/base_zlib.lmx#L85) — This function is equivalent to deflateEnd followed by deflateInit, but does not free and reallocate the internal compression state.
- [`archive\zlib__uncompress`](../../docs/core_catalog/catalog/base_zlib.lmx#L157)
- [`archive\zlib__uncompress2`](../../docs/core_catalog/catalog/base_zlib.lmx#L158)

<a id="example-capi_c96172ff21b7735e"></a>
### Example: `archive\zlib__compressBound`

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

[Example and result check](../../docs/core_catalog/bindings/base_zlib.help.lmx)

<a id="example-capi_0ee85d15bc2c0093"></a>
### Example: `archive\LZ4_compressBound`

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

[Example and result check](../../docs/core_catalog/bindings/systems_lz4.help.lmx)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
