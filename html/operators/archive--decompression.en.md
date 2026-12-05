# Decompression

Decompression — the heatshrink, LZ4, LZMA SDK, miniz, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3111) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13821) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12116) | DEFLATE/zlib compression with checksums and streaming state. |
| heatshrink | [Help](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L14) | Streaming compression for constrained systems uses sink, poll and finish states rather than assuming one input call produces all output. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L1010) | Fast lossless block compression. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8374) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |

<a id="purpose-decompression"></a>
## Decompression

A decoder receives compressed bytes and available output space. Streaming keeps a context between chunks, tracks consumed and produced bytes, and checks stream completion separately.

### Block transforms and encryption

AES, BCJ2 and Delta transform blocks using their own algorithms; their state is separate from compression-codec state.

| Arguments | Purpose and use |
| --- | --- |
| `ivAes` | `ivAes` is prepared CBC state with a key and initialization vector; decoding updates it between blocks. |
| `data`, `numBlocks`, `state`, `delta`, `size` | AES transforms `data` in place; `numBlocks` counts 16-byte blocks. Delta also transforms `data` in place: `size` is the byte count, `delta` is the backward distance and `state` retains history between chunks. |
| `p` | BCJ2 state holds its input and output stream positions. `Init` prepares the state; `Encode` or `Decode` processes available data. |

- [`archive\AesCbc_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4163)
- [`archive\AesCbc_Decode_HW`](../../docs/core_catalog/bindings/archive.lm2#L4168)
- [`archive\AesCbc_Decode_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L4173)
- [`archive\Bcj2Dec_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4909)
- [`archive\Bcj2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L4914)
- [`archive\Delta_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4457)

### Size bounds and parameters

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `srcLen`, `data`, `size` | Input compressed data or encoded LZMA properties and their byte count. `LzmaProps_Decode` fills the properties structure `p`. |
| `p`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `unpackSize`, `folderIndex` | `Lzma86_GetUnpackSize` writes the decompressed byte size to `unpackSize`. `folderIndex` selects the 7z archive folder whose size is requested. |
| `maxBlockSize`, `windowSize`, `frameContentSize` | Maximum LZ4 block size, Zstandard window size and decompressed frame size, in bytes. They determine the required decoding-buffer capacity. |

- [`archive\decoderRingBufferSize`](../../docs/core_catalog/bindings/archive.lm2#L2158)
- [`archive\Lzma2DecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L4994)
- [`archive\Lzma86_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L3978) — In: src - input data srcLen - input data size Out: unpackSize - size of uncompressed stream Return code: SZ_OK - OK SZ_ERROR_INPUT_EOF - Error in headers
- [`archive\LzmaProps_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4271) — LzmaProps_Decode - decodes properties
- [`archive\SzAr_GetFolderUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L3609)
- [`archive\XzDecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L5249)
- [`archive\XzUnpacker_GetExtraSize`](../../docs/core_catalog/bindings/archive.lm2#L5274) — XzUnpacker_GetExtraSize() returns then number of unconfirmed bytes, if it's in (XZ_STATE_STREAM_HEADER) state or in (XZ_STATE_STREAM_PADDING) state.
- [`archive\Xz_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L5309)
- [`archive\Xzs_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L5324)
- [`archive\decodingBufferSize_min`](../../docs/core_catalog/bindings/archive.lm2#L15512)
- [`archive\decompressBound`](../../docs/core_catalog/bindings/archive.lm2#L14679) — `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)
- [`archive\findDecompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14694) — `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)
- [`archive\getDecompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14709)
- [`archive\nextSrcSizeToDecompress`](../../docs/core_catalog/bindings/archive.lm2#L15281)

### Creating, resetting and releasing contexts

| Arguments | Purpose and use |
| --- | --- |
| `inStream` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `p`, `pStream`, `strm`, `dctx`, `hsd` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `prop`, `props`, `propsSize`, `windowBits`, `window_bits` | `prop`, or `props` with `propsSize`, supplies LZMA properties. In `Lzma2DecMt_Init`, the `props` structure configures the multithreaded decoder. In zlib/miniz, `windowBits`/`window_bits` selects window size and stream format. |
| `finishMode`, `outDataSize` | For LZMA2 MT, `outDataSize` points to the expected decompressed size or is NULL. `finishMode = 0` permits partial decoding; `1` requires completion of the LZMA2 stream. |
| `alloc`, `allocMid`, `customMem` | `alloc` and additional allocators manage LZMA/XZ memory; `customMem` supplies LZ4F allocation and release functions. |
| `input_buffer_size`, `expansion_buffer_sz2`, `lookahead_sz2` | In Heatshrink, `input_buffer_size` is a byte count; the two `*_sz2` parameters specify powers of two for the history window and match lookahead. |
| `dctxPtr`, `version`, `stream_size`, `window` | `dctxPtr` receives a new LZ4F context; `version` supplies `LZ4F_VERSION`. For zlib, `version` is `ZLIB_VERSION`, `stream_size` is the size of `z_stream`, and `inflateBackInit_` takes supplied window storage in `window`. |
| `pp`, `t`, `LZ4_stream`, `pDecomp` | LZMA2 state, an LZMA worker, an LZ4 stream and miniz state, respectively; pass an object created for that method family. |

- [`archive\LZ4F_createDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L1785) — Create an LZ4F_dctx object, to track all decompression operations. @version provided MUST be LZ4F_VERSION. @dctxPtr MUST be valid.
- [`archive\LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1035)
- [`archive\LZ4F_freeDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L1927)
- [`archive\LZ4F_resetDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L1932) — added in v1.8.0 In case of an error, the context is left in "undefined" state.
- [`archive\createStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L1855)
- [`archive\freeStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L1897)
- [`archive\Lzma2DecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4628)
- [`archive\Lzma2DecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L4663)
- [`archive\Lzma2DecMt_Init`](../../docs/core_catalog/bindings/archive.lm2#L3430)
- [`archive\Lzma2Dec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L4391)
- [`archive\Lzma2Dec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L4396)
- [`archive\Lzma2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L4999)
- [`archive\LzmaDec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L4285)
- [`archive\LzmaDec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L4290)
- [`archive\LzmaDec_Free`](../../docs/core_catalog/bindings/archive.lm2#L3558)
- [`archive\LzmaDec_FreeProbs`](../../docs/core_catalog/bindings/archive.lm2#L3563)
- [`archive\LzmaDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L5014)
- [`archive\MtDecThread_FreeInBufs`](../../docs/core_catalog/bindings/archive.lm2#L5506)
- [`archive\Ppmd7a_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L5169)
- [`archive\Ppmd7z_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L5189)
- [`archive\XzDecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4633)
- [`archive\XzDecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L4683)
- [`archive\XzUnpacker_Free`](../../docs/core_catalog/bindings/archive.lm2#L5269)
- [`archive\XzUnpacker_Init`](../../docs/core_catalog/bindings/archive.lm2#L5279)
- [`archive\heatshrink_decoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L75)
- [`archive\heatshrink_decoder_free`](../../docs/core_catalog/bindings/archive.lm2#L91)
- [`archive\heatshrink_decoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L96)
- [`archive\inflateBackInit_`](../../docs/core_catalog/bindings/archive.lm2#L12329)
- [`archive\inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L9528)
- [`archive\inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8451)
- [`archive\inflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L12314)
- [`archive\inflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L12452)
- [`archive\inflateReset2`](../../docs/core_catalog/bindings/archive.lm2#L12212) — This function is the same as inflateReset, but it also permits changing the wrap and window size requests.
- [`archive\inflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L12754)
- [`archive\inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L9533)
- [`archive\mz_inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L9553)
- [`archive\mz_inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8456)
- [`archive\mz_inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L9558)
- [`archive\tinfl_decompressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9492)
- [`archive\tinfl_decompressor_free`](../../docs/core_catalog/bindings/archive.lm2#L9615)
- [`archive\zlib\inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L12888) — This function is equivalent to inflateEnd followed by inflateInit, but does not free and reallocate the internal decompression state.

### Dictionaries and prepared states

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `srcBuffer` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dst`, `dstCapacity`, `dstBuffer` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `dctx`, `strm`, `ddict` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dict`, `dictStart`, `dictSize`, `dictionary`, `dictLength` | Input dictionary and its byte count. `deflateSetDictionary`/`inflateSetDictionary` read `dictionary` and `dictLength`; in `*GetDictionary`, both parameters receive output: current dictionary bytes and their count. |
| `srcSizePtr`, `dstSizePtr` | In LZ4F, supply available input bytes and output capacity before the call; afterward they report bytes consumed and written. |
| `originalSize`, `targetOutputSize`, `maxOutputSize`, `compressedSize` | In LZ4, `originalSize` is the exact decompressed size and `compressedSize` the compressed input size. Partial forms separately take desired output `targetOutputSize` and its limit `maxOutputSize`. All sizes are in bytes. |
| `decompressOptionsPtr` | Options for this LZ4F call, including the promise to keep output storage stable between calls when `stableDst` is set. |

- [`archive\LZ4F_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1496)
- [`archive\decompress_fast_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1283)
- [`archive\decompress_safe_partial_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1209) — Behaves the same as LZ4_decompress_safe_partial() with the added ability to specify a memory segment for past data.
- [`archive\decompress_safe_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1268) — Works the same as a combination of LZ4_setStreamDecode() followed by LZ4_decompress_safe_continue() However, it's stateless: it doesn't need any LZ4_streamDecode_t state.
- [`archive\decompressBegin_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15302)
- [`archive\decompressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L14176)
- [`archive\decompress_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L14479) — Decompression using a digested Dictionary.
- [`archive\decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L14272) — Decompression using a known Dictionary.
- [`archive\inflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L12470)
- [`archive\inflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L12513) — Initializes the decompression dictionary from the given uncompressed byte sequence.

### Processing successive chunks

| Arguments | Purpose and use |
| --- | --- |
| `src`, `srcSize`, `srcLen`, `in_buf`, `input` | Input data and available bytes. Zstandard `input` holds the buffer, size and current `pos`, which the call updates. |
| `dst`, `dstCapacity`, `destLen`, `out_buf`, `output`, `dest` | Output buffer and its byte capacity. Zstandard updates `output.pos`. In `inflateCopy`/`deflateCopy`, `source` and `dest` instead mean the source stream and the destination for its state copy. |
| `p`, `dctx`, `strm`, `hsd`, `LZ4_streamDecode`, `pStream`, `zds` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dictionary`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `input_size`, `output_size`, `srcPos`, `dstPos` | `srcPos` and `dstPos` are byte read/write positions, updated by Zstandard. `endOp` selects continuation, flush or completion. In Heatshrink, `input_size` and `output_size` receive consumed and produced byte counts. |
| `alloc` | Allocators, a progress handler or a data-transfer callback. Supply callback state together with its handler. |
| `in_buf`, `size`, `out_buf`, `out_buf_size` | Heatshrink `sink` reads up to `size` bytes from `in_buf`; `poll` writes up to `out_buf_size` bytes to `out_buf`. |
| `bits`, `value` | In `*Prime`, `bits` is the number of low bits of `value` to insert into the stream’s bit buffer. |
| `srcFinished`, `finishMode`, `status` | XZ: `srcFinished` marks exhausted input, `finishMode` selects the completion requirement, and `status` receives the decoder state after processing. |

- [`archive\decompress_fast_continue`](../../docs/core_catalog/bindings/archive.lm2#L1310)
- [`archive\decompress_safe_continue`](../../docs/core_catalog/bindings/archive.lm2#L1338) — This decoding function allows decompression of consecutive blocks in "streaming" mode.
- [`archive\setStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L1100) — An LZ4_streamDecode_t context can be allocated once and re-used multiple times.
- [`archive\XzUnpacker_Code`](../../docs/core_catalog/bindings/archive.lm2#L4131)
- [`archive\XzUnpacker_CodeFull`](../../docs/core_catalog/bindings/archive.lm2#L4113)
- [`archive\XzUnpacker_Construct`](../../docs/core_catalog/bindings/archive.lm2#L3588)
- [`archive\XzUnpacker_IsBlockFinished`](../../docs/core_catalog/bindings/archive.lm2#L5284)
- [`archive\XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/bindings/archive.lm2#L5289)
- [`archive\XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/bindings/archive.lm2#L5294)
- [`archive\XzUnpacker_SetOutBuf`](../../docs/core_catalog/bindings/archive.lm2#L4227)
- [`archive\decompressBegin`](../../docs/core_catalog/bindings/archive.lm2#L15266) — Initialize the bufferless decoder to start a new frame without a dictionary.
- [`archive\decompressContinue`](../../docs/core_catalog/bindings/archive.lm2#L14573) — Decode the next part of a frame initialized with ZSTD_decompressBegin() or one of its dictionary-taking variants.
- [`archive\decompressStream`](../../docs/core_catalog/bindings/archive.lm2#L15459)
- [`archive\decompressStream_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L14430) — Same as ZSTD_decompressStream(), but using only integral types as arguments.
- [`archive\heatshrink_decoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L86)
- [`archive\heatshrink_decoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L36)
- [`archive\heatshrink_decoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L23)
- [`archive\inflateBackEnd`](../../docs/core_catalog/bindings/archive.lm2#L12873) — All memory allocated by inflateBackInit() is freed.
- [`archive\inflateCodesUsed`](../../docs/core_catalog/bindings/archive.lm2#L12749)
- [`archive\inflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L12793) — Sets the destination stream as a complete copy of the source stream.
- [`archive\inflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L12242) — This function inserts bits in the inflate input stream.
- [`archive\inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L9523)
- [`archive\mz_inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L9548)
- [`archive\zlib\inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L12878) — All dynamically allocated data structures for this stream are freed.

<a id="example-capi_0789c79a656d9661"></a>
#### Example: `archive\heatshrink_decoder_finish`

Check that finish reports MORE while a literal-A compressed stream has been sunk but not polled.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: archive\heatshrink\prepared\heatshrink_decoder_finish(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lmx#L86)

### Processing a complete block

| Arguments | Meaning and use |
| --- | --- |
| `src`, `srcLen`, `srcSize`, `pSrc_buf`, `inStream`, `src_buf_len`, `srcBuffer` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dst`, `dest`, `destLen`, `dstCapacity`, `outStream`, `dstBuffer` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `p`, `strm`, `dctx`, `pStream` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `props`, `propsSize` | Compression level, speed and format settings. props/propsSize carry LZMA properties; preferences/params carry codec-specific settings. |
| `srcLen`, `finishMode`, `destLen`, `status`, `flush`, `srcSizePtr`, `dstSizePtr` | Size pointers initially supply available input and output capacity, then receive consumed and written bytes. `finishMode` selects the LZMA completion requirement; `status` receives decoder state, and `flush` selects the zlib/miniz processing mode. |
| `alloc`, `progress`, `pPut_buf_func`, `pPut_buf_user` | Allocators, a progress handler or a data-transfer callback. Supply callback state together with its handler. |

- [`archive\LZ4F_decompress`](../../docs/core_catalog/bindings/archive.lm2#L1947) — Incrementally decompresses an LZ4 frame into user-provided buffers.
- [`archive\decompress_fast`](../../docs/core_catalog/bindings/archive.lm2#L1112)
- [`archive\decompress_safe`](../../docs/core_catalog/bindings/archive.lm2#L1179)
- [`archive\decompress_safe_partial`](../../docs/core_catalog/bindings/archive.lm2#L1252) — Decompress an LZ4 compressed block, of size 'srcSize' at position 'src', into destination buffer 'dst' of size 'dstCapacity'.
- [`archive\favorDecompressionSpeed`](../../docs/core_catalog/bindings/archive.lm2#L1058)
- [`archive\Lzma2DecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L3414)
- [`archive\Lzma2DecMt_Read`](../../docs/core_catalog/bindings/archive.lm2#L3271)
- [`archive\Lzma2Dec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L4103)
- [`archive\Lzma2Dec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L3682)
- [`archive\Lzma2Dec_Parse`](../../docs/core_catalog/bindings/archive.lm2#L3737)
- [`archive\Lzma2Decode`](../../docs/core_catalog/bindings/archive.lm2#L4086)
- [`archive\Lzma86_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4829) — In: dest - output data destLen - output data size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size Return code: SZ_OK - OK SZ_ERROR_DATA - Data error SZ_ERROR_MEM - Memory allocation error SZ_ERROR_UNSUPPORTED - unsupported file SZ_ERROR_INPUT_EOF - it needs more bytes in input buffer
- [`archive\LzmaDec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L4108)
- [`archive\LzmaDec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L3687)
- [`archive\LzmaDecode`](../../docs/core_catalog/bindings/archive.lm2#L4150)
- [`archive\MtDec_Code`](../../docs/core_catalog/bindings/archive.lm2#L5104) — MtDec_Code() returns: SZ_OK - in most cases MY_SRes_HRESULT_FROM_WRes(WRes_error) - in case of unexpected error in threading function
- [`archive\MtDec_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5109)
- [`archive\MtDec_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5114)
- [`archive\MtDec_GetCrossBuff`](../../docs/core_catalog/bindings/archive.lm2#L5119)
- [`archive\MtDec_PrepareRead`](../../docs/core_catalog/bindings/archive.lm2#L5124)
- [`archive\MtDec_Read`](../../docs/core_catalog/bindings/archive.lm2#L5423)
- [`archive\Ppmd7a_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L5164)
- [`archive\Ppmd7z_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L5174)
- [`archive\SzAr_DecodeFolder`](../../docs/core_catalog/bindings/archive.lm2#L3768)
- [`archive\XzDecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L3238)
- [`archive\decompress`](../../docs/core_catalog/bindings/archive.lm2#L14952) — `compressedSize` : must be the _exact_ size of some number of compressed and/or skippable frames.
- [`archive\decompressBlock`](../../docs/core_catalog/bindings/archive.lm2#L14568)
- [`archive\decompressDCtx`](../../docs/core_catalog/bindings/archive.lm2#L14578)
- [`archive\decompressionMargin`](../../docs/core_catalog/bindings/archive.lm2#L14684) — Zstd supports in-place decompression, where the input and output buffers overlap.
- [`archive\inflateBack`](../../docs/core_catalog/bindings/archive.lm2#L12344) — inflateBack() does a raw inflate with a single call using a call-back interface for input and output.
- [`archive\inflateGetHeader`](../../docs/core_catalog/bindings/archive.lm2#L12909) — inflateGetHeader() requests that gzip header information be stored in the provided gz_header structure. inflateGetHeader() may be called after inflateInit2() or inflateReset(), and before the first call of inflate().
- [`archive\inflateMark`](../../docs/core_catalog/bindings/archive.lm2#L12883) — This function returns two values, one in the lower 16 bits of the return value, and the other in the remaining upper bits, obtained by shifting the return value down 16 bits.
- [`archive\inflateSync`](../../docs/core_catalog/bindings/archive.lm2#L12893)
- [`archive\inflateSyncPoint`](../../docs/core_catalog/bindings/archive.lm2#L12759)
- [`archive\inflateUndermine`](../../docs/core_catalog/bindings/archive.lm2#L12158)
- [`archive\inflateValidate`](../../docs/core_catalog/bindings/archive.lm2#L12163)
- [`archive\inflate`](../../docs/core_catalog/bindings/archive.lm2#L8414)
- [`archive\mz_inflate`](../../docs/core_catalog/bindings/archive.lm2#L8424)
- [`archive\tinfl_decompress`](../../docs/core_catalog/bindings/archive.lm2#L8831)
- [`archive\tinfl_decompress_mem_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L8680)
- [`archive\tinfl_decompress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9137)
- [`archive\tinfl_decompress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9157)
- [`archive\zlib\inflate`](../../docs/core_catalog/bindings/archive.lm2#L12201) — inflate decompresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full.
- [`archive\LzmaUncompress`](../../docs/core_catalog/bindings/archive.lm2#L4030)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
