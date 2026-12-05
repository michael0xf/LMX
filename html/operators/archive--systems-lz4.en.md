# lz4

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Group: `archive`.

<a id="library-systems-lz4"></a>
## lz4

Fast lossless block compression. The block API requires the original size or a bounded decompression destination to be managed separately.

[Library help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) · [Operation catalog](../../docs/core_catalog/catalog/systems_lz4.lmx)

### Example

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

[Example, result check and source references](../../docs/core_catalog/bindings/systems_lz4.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `lz4/lib/lz4.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\LZ4_attach_dictionary`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L424) | `LZ4LIB_API void LZ4_attach_dictionary ( LZ4_stream_t * workingStream , const LZ4_stream_t * dictionaryStream )` |
| [`archive\LZ4_compressBound`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L233) | Provides the maximum size that LZ4 compression may output in a "worst case" scenario (input data not compressible) This function is primarily useful for memory allocation purposes (destination buffer size). `LZ4LIB_API int LZ4_compressBound ( int inputSize )` |
| [`archive\LZ4_compress_default`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L195) | Compresses 'srcSize' bytes from buffer 'src' into already allocated 'dst' buffer of size 'dstCapacity'. `LZ4LIB_API int LZ4_compress_default ( const char * src , char * dst , int srcSize , int dstCapacity )` |
| [`archive\LZ4_compress_destSize`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L281) | Reverse the logic : compresses as much data as possible from 'src' buffer into already allocated buffer 'dst', of size >= 'dstCapacity'. `LZ4LIB_API int LZ4_compress_destSize ( const char * src , char * dst , int * srcSizePtr , int targetDstSize )` |
| [`archive\LZ4_compress_destSize_extState`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L634) | introduced in v1.10.0 Same as LZ4\_compress\_destSize(), but using an externally allocated state. `int LZ4_compress_destSize_extState ( void * state , const char * src , char * dst , int * srcSizePtr , int targetDstSize , int acceleration )` |
| [`archive\LZ4_compress_fast`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L243) | Same as LZ4\_compress\_default(), but allows selection of "acceleration" factor. `LZ4LIB_API int LZ4_compress_fast ( const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )` |
| [`archive\LZ4_compress_fast_continue`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L450) | Compress 'src' content using data from previously compressed blocks, for better compression ratio. 'dst' buffer must be already allocated. `LZ4LIB_API int LZ4_compress_fast_continue ( LZ4_stream_t * streamPtr , const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )` |
| [`archive\LZ4_compress_fast_extState`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L253) | `LZ4LIB_API int LZ4_compress_fast_extState ( void * state , const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )` |
| [`archive\LZ4_compress_fast_extState_fastReset`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L628) | A variant of LZ4\_compress\_fast\_extState(). `LZ4LIB_STATIC_API int LZ4_compress_fast_extState_fastReset ( void * state , const char * src , char * dst , int srcSize , int dstCapacity , int acceleration )` |
| [`archive\LZ4_createStream`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L340) | `LZ4LIB_API LZ4_stream_t * LZ4_createStream ( void )` |
| [`archive\LZ4_createStreamDecode`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L474) | `LZ4LIB_API LZ4_streamDecode_t * LZ4_createStreamDecode ( void )` |
| [`archive\LZ4_decoderRingBufferSize`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L499) | `LZ4LIB_API int LZ4_decoderRingBufferSize ( int maxBlockSize )` |
| [`archive\LZ4_decompress_fast`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L852) | `LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider using LZ4_decompress_safe_partial() instead" ) LZ4LIB_API int LZ4_decompress_fast ( const char * src , char * dst , int originalSize )` |
| [`archive\LZ4_decompress_fast_continue`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L855) | `LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider migrating towards LZ4_decompress_safe_continue() instead. " "Note that the contract will change (requires block's compressed size, instead of decompressed size)" ) LZ4LIB_API int LZ4_decompress_fast_continue ( LZ4_streamDecode_t * LZ4_streamDecode , const char * src , char * dst , int originalSize )` |
| [`archive\LZ4_decompress_fast_usingDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L857) | `LZ4_DEPRECATED ( "This function is deprecated and unsafe. Consider using LZ4_decompress_safe_partial_usingDict() instead" ) LZ4LIB_API int LZ4_decompress_fast_usingDict ( const char * src , char * dst , int originalSize , const char * dictStart , int dictSize )` |
| [`archive\LZ4_decompress_safe`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L215) | `LZ4LIB_API int LZ4_decompress_safe ( const char * src , char * dst , int compressedSize , int dstCapacity )` |
| [`archive\LZ4_decompress_safe_continue`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L541) | This decoding function allows decompression of consecutive blocks in "streaming" mode. `LZ4LIB_API int LZ4_decompress_safe_continue ( LZ4_streamDecode_t * LZ4_streamDecode , const char * src , char * dst , int srcSize , int dstCapacity )` |
| [`archive\LZ4_decompress_safe_partial`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L317) | Decompress an LZ4 compressed block, of size 'srcSize' at position 'src', into destination buffer 'dst' of size 'dstCapacity'. `LZ4LIB_API int LZ4_decompress_safe_partial ( const char * src , char * dst , int srcSize , int targetOutputSize , int dstCapacity )` |
| [`archive\LZ4_decompress_safe_partial_usingDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L566) | Behaves the same as LZ4\_decompress\_safe\_partial() with the added ability to specify a memory segment for past data. `LZ4LIB_API int LZ4_decompress_safe_partial_usingDict ( const char * src , char * dst , int compressedSize , int targetOutputSize , int maxOutputSize , const char * dictStart , int dictSize )` |
| [`archive\LZ4_decompress_safe_usingDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L555) | Works the same as a combination of LZ4\_setStreamDecode() followed by LZ4\_decompress\_safe\_continue() However, it's stateless: it doesn't need any LZ4\_streamDecode\_t state. `LZ4LIB_API int LZ4_decompress_safe_usingDict ( const char * src , char * dst , int srcSize , int dstCapacity , const char * dictStart , int dictSize )` |
| [`archive\LZ4_freeStream`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L341) | `LZ4LIB_API int LZ4_freeStream ( LZ4_stream_t * streamPtr )` |
| [`archive\LZ4_freeStreamDecode`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L475) | `LZ4LIB_API int LZ4_freeStreamDecode ( LZ4_streamDecode_t * LZ4_stream )` |
| [`archive\LZ4_initStream`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L766) | v1.9.0+ An LZ4\_stream\_t structure must be initialized at least once. `LZ4LIB_API LZ4_stream_t * LZ4_initStream ( void * stateBuffer , size_t size )` |
| [`archive\LZ4_loadDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L380) | Use this function to reference a static dictionary into LZ4\_stream\_t. `LZ4LIB_API int LZ4_loadDict ( LZ4_stream_t * streamPtr , const char * dictionary , int dictSize )` |
| [`archive\LZ4_loadDictSlow`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L389) | v1.10.0+ Same as LZ4\_loadDict(), but uses a bit more cpu to reference the dictionary content more thoroughly. `LZ4LIB_API int LZ4_loadDictSlow ( LZ4_stream_t * streamPtr , const char * dictionary , int dictSize )` |
| [`archive\LZ4_resetStream`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L863) | `LZ4_DEPRECATED ( "use LZ4_initStream(s, sizeof(*s)) instead" ) LZ4LIB_API void LZ4_resetStream ( LZ4_stream_t * streamPtr )` |
| [`archive\LZ4_resetStream_fast`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L367) | v1.9.0+ Use this to prepare an LZ4\_stream\_t for a new chain of dependent blocks (e.g., LZ4\_compress\_fast\_continue()). `LZ4LIB_API void LZ4_resetStream_fast ( LZ4_stream_t * streamPtr )` |
| [`archive\LZ4_saveDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L459) | If last 64KB data cannot be guaranteed to remain available at its current memory location, save it into a safer place (char\* safeBuffer). `LZ4LIB_API int LZ4_saveDict ( LZ4_stream_t * streamPtr , char * safeBuffer , int maxDictSize )` |
| [`archive\LZ4_setStreamDecode`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L486) | An LZ4\_streamDecode\_t context can be allocated once and re-used multiple times. `LZ4LIB_API int LZ4_setStreamDecode ( LZ4_streamDecode_t * LZ4_streamDecode , const char * dictionary , int dictSize )` |
| [`archive\LZ4_sizeofState`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L252) | `LZ4LIB_API int LZ4_sizeofState ( void )` |
| [`archive\LZ4_versionNumber`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L146) | `LZ4LIB_API int LZ4_versionNumber ( void )` |
| [`archive\LZ4_versionString`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L147) | `LZ4LIB_API const char * LZ4_versionString ( void )` |

#### `lz4/lib/lz4file.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\LZ4F_read`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4file.h#L83) | Read lz4file content to buffer. \`lz4f\` must use LZ4\_readOpen to set first. \`buf\` read data buffer. \`size\` read data buffer size. `LZ4FLIB_STATIC_API size_t LZ4F_read ( LZ4_readFile_t * lz4fRead , void * buf , size_t size )` |
| [`archive\LZ4F_readClose`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4file.h#L108) | Close lz4file handle. \`lz4f\` must use LZ4\_readOpen to set first. `LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_readClose ( LZ4_readFile_t * lz4fRead )` |
| [`archive\LZ4F_readOpen`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4file.h#L66) | Opens an LZ4 file for reading. `LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_readOpen ( LZ4_readFile_t * * lz4fRead , FILE * fp )` |
| [`archive\LZ4F_readOpen_advanced`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4file.h#L72) | v1.11.0+ Same as LZ4F\_readOpen(), with all allocations performed by @customMem : the handle, its buffers, and its decompression context, up to LZ4F\_readClose(). `LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_readOpen_advanced ( LZ4_readFile_t * * lz4fRead , FILE * fp , LZ4F_CustomMem customMem )` |
| [`archive\LZ4F_seek`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4file.h#L97) | v1.11.0+ Moves the reading position within decoded data, like fseek(). @origin : SEEK\_SET (from the beginning) or SEEK\_CUR (from current position). `LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_seek ( LZ4_readFile_t * lz4fRead , long long offset , int origin )` |
| [`archive\LZ4F_tell`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4file.h#L102) | `LZ4FLIB_STATIC_API unsigned long long LZ4F_tell ( const LZ4_readFile_t * lz4fRead )` |
| [`archive\LZ4F_write`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4file.h#L142) | Write buffer to lz4file. \`lz4f\` must use LZ4F\_writeOpen to set first. \`buf\` write data buffer. \`size\` write data buffer size. `LZ4FLIB_STATIC_API size_t LZ4F_write ( LZ4_writeFile_t * lz4fWrite , const void * buf , size_t size )` |
| [`archive\LZ4F_writeClose`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4file.h#L151) | Close lz4file handle. \`lz4f\` must use LZ4F\_writeOpen to set first. `LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_writeClose ( LZ4_writeFile_t * lz4fWrite )` |
| [`archive\LZ4F_writeOpen`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4file.h#L127) | Opens an LZ4 file for writing. `LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_writeOpen ( LZ4_writeFile_t * * lz4fWrite , FILE * fp , const LZ4F_preferences_t * prefsPtr )` |
| [`archive\LZ4F_writeOpen_advanced`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4file.h#L133) | v1.11.0+ Same as LZ4F\_writeOpen(), with all allocations performed by @customMem : the handle, its buffer, and its compression context, up to LZ4F\_writeClose(). `LZ4FLIB_STATIC_API LZ4F_errorCode_t LZ4F_writeOpen_advanced ( LZ4_writeFile_t * * lz4fWrite , FILE * fp , const LZ4F_preferences_t * prefsPtr , LZ4F_CustomMem customMem )` |

#### `lz4/lib/lz4frame.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\LZ4F_cctx_size`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L905) | Context size inspection : v1.11.0+ These functions return the total memory footprint of the provided context. `LZ4FLIB_STATIC_API size_t LZ4F_cctx_size ( const LZ4F_cctx * cctx )` |
| [`archive\LZ4F_compressBegin`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L386) | will write the frame header into dstBuffer. `LZ4FLIB_API size_t LZ4F_compressBegin ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_preferences_t * prefsPtr )` |
| [`archive\LZ4F_compressBegin_usingCDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L740) | `LZ4FLIB_API size_t LZ4F_compressBegin_usingCDict ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_CDict * cdict , const LZ4F_preferences_t * prefsPtr )` |
| [`archive\LZ4F_compressBegin_usingDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L672) | `LZ4FLIB_API size_t LZ4F_compressBegin_usingDict ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const void * dictBuffer , size_t dictSize , const LZ4F_preferences_t * prefsPtr )` |
| [`archive\LZ4F_compressBound`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L412) | `LZ4FLIB_API size_t LZ4F_compressBound ( size_t srcSize , const LZ4F_preferences_t * prefsPtr )` |
| [`archive\LZ4F_compressEnd`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L466) | To properly finish an LZ4 frame, invoke LZ4F\_compressEnd(). `LZ4FLIB_API size_t LZ4F_compressEnd ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_compressOptions_t * cOptPtr )` |
| [`archive\LZ4F_compressFrame`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L284) | Compress srcBuffer content into an LZ4-compressed frame. `LZ4FLIB_API size_t LZ4F_compressFrame ( void * dstBuffer , size_t dstCapacity , const void * srcBuffer , size_t srcSize , const LZ4F_preferences_t * preferencesPtr )` |
| [`archive\LZ4F_compressFrameBound`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L294) | Returns the maximum possible compressed size with LZ4F\_compressFrame() given srcSize and preferences. \`preferencesPtr\` is optional. `LZ4FLIB_API size_t LZ4F_compressFrameBound ( size_t srcSize , const LZ4F_preferences_t * preferencesPtr )` |
| [`archive\LZ4F_compressFrame_usingCDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L725) | `LZ4FLIB_API size_t LZ4F_compressFrame_usingCDict ( LZ4F_cctx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const LZ4F_CDict * cdict , const LZ4F_preferences_t * preferencesPtr )` |
| [`archive\LZ4F_compressUpdate`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L429) | LZ4F\_compressUpdate() can be called repetitively to compress as much data as necessary. `LZ4FLIB_API size_t LZ4F_compressUpdate ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const void * srcBuffer , size_t srcSize , const LZ4F_compressOptions_t * cOptPtr )` |
| [`archive\LZ4F_compressionLevel_max`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L300) | `LZ4FLIB_API int LZ4F_compressionLevel_max ( void )` |
| [`archive\LZ4F_createCDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L708) | `LZ4FLIB_API LZ4F_CDict * LZ4F_createCDict ( const void * dictBuffer , size_t dictSize )` |
| [`archive\LZ4F_createCDict_advanced`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L900) | `LZ4FLIB_STATIC_API LZ4F_CDict * LZ4F_createCDict_advanced ( LZ4F_CustomMem customMem , const void * dictBuffer , size_t dictSize )` |
| [`archive\LZ4F_createCompressionContext`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L354) | The first thing to do is to create a compressionContext object, which will keep track of operation state during streaming compression. `LZ4FLIB_API LZ4F_errorCode_t LZ4F_createCompressionContext ( LZ4F_cctx * * cctxPtr , unsigned version )` |
| [`archive\LZ4F_createCompressionContext_advanced`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L898) | `LZ4FLIB_STATIC_API LZ4F_cctx * LZ4F_createCompressionContext_advanced ( LZ4F_CustomMem customMem , unsigned version )` |
| [`archive\LZ4F_createDecompressionContext`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L500) | Create an LZ4F\_dctx object, to track all decompression operations. @version provided MUST be LZ4F\_VERSION. @dctxPtr MUST be valid. `LZ4FLIB_API LZ4F_errorCode_t LZ4F_createDecompressionContext ( LZ4F_dctx * * dctxPtr , unsigned version )` |
| [`archive\LZ4F_createDecompressionContext_advanced`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L899) | `LZ4FLIB_STATIC_API LZ4F_dctx * LZ4F_createDecompressionContext_advanced ( LZ4F_CustomMem customMem , unsigned version )` |
| [`archive\LZ4F_dctx_size`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L906) | `LZ4FLIB_STATIC_API size_t LZ4F_dctx_size ( const LZ4F_dctx * dctx )` |
| [`archive\LZ4F_decompress`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L625) | Incrementally decompresses an LZ4 frame into user-provided buffers. `LZ4FLIB_API size_t LZ4F_decompress ( LZ4F_dctx * dctx , void * dstBuffer , size_t * dstSizePtr , const void * srcBuffer , size_t * srcSizePtr , const LZ4F_decompressOptions_t * dOptPtr )` |
| [`archive\LZ4F_decompress_usingDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L682) | `LZ4FLIB_API size_t LZ4F_decompress_usingDict ( LZ4F_dctx * dctxPtr , void * dstBuffer , size_t * dstSizePtr , const void * srcBuffer , size_t * srcSizePtr , const void * dict , size_t dictSize , const LZ4F_decompressOptions_t * decompressOptionsPtr )` |
| [`archive\LZ4F_flush`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L448) | When data must be generated and sent immediately, without waiting for a block to be completely filled, it's possible to call LZ4\_flush(). `LZ4FLIB_API size_t LZ4F_flush ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const LZ4F_compressOptions_t * cOptPtr )` |
| [`archive\LZ4F_freeCDict`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L709) | `LZ4FLIB_API void LZ4F_freeCDict ( LZ4F_CDict * CDict )` |
| [`archive\LZ4F_freeCompressionContext`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L355) | `LZ4FLIB_API LZ4F_errorCode_t LZ4F_freeCompressionContext ( LZ4F_cctx * cctx )` |
| [`archive\LZ4F_freeDecompressionContext`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L501) | `LZ4FLIB_API LZ4F_errorCode_t LZ4F_freeDecompressionContext ( LZ4F_dctx * dctx )` |
| [`archive\LZ4F_getBlockSize`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L826) | `LZ4FLIB_STATIC_API size_t LZ4F_getBlockSize ( LZ4F_blockSizeID_t blockSizeID )` |
| [`archive\LZ4F_getErrorCode`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L815) | `LZ4FLIB_STATIC_API LZ4F_errorCodes LZ4F_getErrorCode ( size_t functionResult )` |
| [`archive\LZ4F_getErrorName`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L120) | `LZ4FLIB_API const char * LZ4F_getErrorName ( LZ4F_errorCode_t code )` |
| [`archive\LZ4F_getFrameInfo`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L567) | This function extracts frame parameters (max blockSize, dictID, etc.). `LZ4FLIB_API size_t LZ4F_getFrameInfo ( LZ4F_dctx * dctx , LZ4F_frameInfo_t * frameInfoPtr , const void * srcBuffer , size_t * srcSizePtr )` |
| [`archive\LZ4F_getMaxNbWorkers`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L833) | `LZ4FLIB_STATIC_API unsigned LZ4F_getMaxNbWorkers ( void )` |
| [`archive\LZ4F_getVersion`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L337) | `LZ4FLIB_API unsigned LZ4F_getVersion ( void )` |
| [`archive\LZ4F_headerSize`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L521) | v1.9.0+ Provide the header size of a frame starting at \`src\`. \`srcSize\` must be >= LZ4F\_MIN\_SIZE\_TO\_KNOW\_HEADER\_LENGTH, which is enough to decode the header length. `LZ4FLIB_API size_t LZ4F_headerSize ( const void * src , size_t srcSize )` |
| [`archive\LZ4F_isError`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L119) | `LZ4FLIB_API unsigned LZ4F_isError ( LZ4F_errorCode_t code )` |
| [`archive\LZ4F_resetDecompressionContext`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L636) | added in v1.8.0 In case of an error, the context is left in "undefined" state. `LZ4FLIB_API void LZ4F_resetDecompressionContext ( LZ4F_dctx * dctx )` |
| [`archive\LZ4F_resumeFrame`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L870) | `LZ4FLIB_STATIC_API size_t LZ4F_resumeFrame ( LZ4F_dctx * dctx , const LZ4F_frameInfo_t * frameInfo , unsigned long long decodedPos , const void * dict , size_t dictSize )` |
| [`archive\LZ4F_uncompressedUpdate`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4frame.h#L841) | `LZ4F_DEPRECATED ( "use LZ4F_compressUpdate() with LZ4F_compressOptions_t.uncompressed instead" ) LZ4FLIB_STATIC_API size_t LZ4F_uncompressedUpdate ( LZ4F_cctx * cctx , void * dstBuffer , size_t dstCapacity , const void * srcBuffer , size_t srcSize , const LZ4F_compressOptions_t * cOptPtr )` |

#### `lz4/lib/lz4hc.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\LZ4_attach_HC_dictionary`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L216) | `LZ4LIB_API void LZ4_attach_HC_dictionary ( LZ4_streamHC_t * working_stream , const LZ4_streamHC_t * dictionary_stream )` |
| [`archive\LZ4_compress_HC`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L69) | Compress data from \`src\` into \`dst\`, using the powerful but slower "HC" algorithm. \`dst\` must be already allocated. `LZ4LIB_API int LZ4_compress_HC ( const char * src , char * dst , int srcSize , int dstCapacity , int compressionLevel )` |
| [`archive\LZ4_compress_HC_continue`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L163) | `LZ4LIB_API int LZ4_compress_HC_continue ( LZ4_streamHC_t * streamHCPtr , const char * src , char * dst , int srcSize , int maxDstSize )` |
| [`archive\LZ4_compress_HC_continue_destSize`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L177) | v1.9.0+ Similar to LZ4\_compress\_HC\_continue(), but will read as much data as possible from \`src\` to fit into \`targetDstSize\` budget. `LZ4LIB_API int LZ4_compress_HC_continue_destSize ( LZ4_streamHC_t * LZ4_streamHCPtr , const char * src , char * dst , int * srcSizePtr , int targetDstSize )` |
| [`archive\LZ4_compress_HC_destSize`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L94) | v1.9.0+ Will compress as much data as possible from \`src\` to fit into \`targetDstSize\` budget. `LZ4LIB_API int LZ4_compress_HC_destSize ( void * stateHC , const char * src , char * dst , int * srcSizePtr , int targetDstSize , int compressionLevel )` |
| [`archive\LZ4_compress_HC_extStateHC`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L83) | `LZ4LIB_API int LZ4_compress_HC_extStateHC ( void * stateHC , const char * src , char * dst , int srcSize , int maxDstSize , int compressionLevel )` |
| [`archive\LZ4_compress_HC_extStateHC_fastReset`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L391) | A variant of LZ4\_compress\_HC\_extStateHC(). `LZ4LIB_STATIC_API int LZ4_compress_HC_extStateHC_fastReset ( void * state , const char * src , char * dst , int srcSize , int dstCapacity , int compressionLevel )` |
| [`archive\LZ4_createStreamHC`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L112) | LZ4\_createStreamHC() and LZ4\_freeStreamHC() : These functions create and release memory for LZ4 HC streaming state. `LZ4LIB_API LZ4_streamHC_t * LZ4_createStreamHC ( void )` |
| [`archive\LZ4_favorDecompressionSpeed`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L347) | `LZ4LIB_STATIC_API void LZ4_favorDecompressionSpeed ( LZ4_streamHC_t * LZ4_streamHCPtr , int favor )` |
| [`archive\LZ4_freeStreamHC`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L113) | `LZ4LIB_API int LZ4_freeStreamHC ( LZ4_streamHC_t * streamHCPtr )` |
| [`archive\LZ4_initStreamHC`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L285) | v1.9.0+ Required before first use of a statically allocated LZ4\_streamHC\_t. `LZ4LIB_API LZ4_streamHC_t * LZ4_initStreamHC ( void * buffer , size_t size )` |
| [`archive\LZ4_loadDictHC`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L161) | `LZ4LIB_API int LZ4_loadDictHC ( LZ4_streamHC_t * streamHCPtr , const char * dictionary , int dictSize )` |
| [`archive\LZ4_resetStreamHC`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L304) | `LZ4_DEPRECATED ( "use LZ4_initStreamHC(s, sizeof(*s)) then LZ4_resetStreamHC_fast(s, level) instead" ) LZ4LIB_API void LZ4_resetStreamHC ( LZ4_streamHC_t * streamHCPtr , int compressionLevel )` |
| [`archive\LZ4_resetStreamHC_fast`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L160) | `LZ4LIB_API void LZ4_resetStreamHC_fast ( LZ4_streamHC_t * streamHCPtr , int compressionLevel )` |
| [`archive\LZ4_saveDictHC`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L188) | save history content (up to 64 KB) into a user-provided buffer @param safeBuffer. `LZ4LIB_API int LZ4_saveDictHC ( LZ4_streamHC_t * streamHCPtr , char * safeBuffer , int maxDictSize )` |
| [`archive\LZ4_setCompressionLevel`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L338) | v1.8.0+ (experimental) It's possible to change compression level between successive invocations of LZ4\_compress\_HC\_continue\*() for dynamic adaptation. `LZ4LIB_STATIC_API void LZ4_setCompressionLevel ( LZ4_streamHC_t * LZ4_streamHCPtr , int compressionLevel )` |
| [`archive\LZ4_sizeofStateHC`](../../third_party/lmx_c99_compact/vendor/lz4/lib/lz4hc.h#L82) | `LZ4LIB_API int LZ4_sizeofStateHC ( void )` |

#### `lz4/lib/xxhash.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\XXH32`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L169) | Calculate the 32-bit hash of sequence "length" bytes stored at memory address "input". `XXH_PUBLIC_API XXH32_hash_t XXH32 ( const void * input , size_t length , unsigned int seed )` |
| [`archive\XXH32_canonicalFromHash`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L205) | `XXH_PUBLIC_API void XXH32_canonicalFromHash ( XXH32_canonical_t * dst , XXH32_hash_t hash )` |
| [`archive\XXH32_copyState`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L175) | `XXH_PUBLIC_API void XXH32_copyState ( XXH32_state_t * dst_state , const XXH32_state_t * src_state )` |
| [`archive\XXH32_createState`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L173) | `XXH_PUBLIC_API XXH32_state_t * XXH32_createState ( void )` |
| [`archive\XXH32_digest`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L179) | `XXH_PUBLIC_API XXH32_hash_t XXH32_digest ( const XXH32_state_t * statePtr )` |
| [`archive\XXH32_freeState`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L174) | `XXH_PUBLIC_API XXH_errorcode XXH32_freeState ( XXH32_state_t * statePtr )` |
| [`archive\XXH32_hashFromCanonical`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L206) | `XXH_PUBLIC_API XXH32_hash_t XXH32_hashFromCanonical ( const XXH32_canonical_t * src )` |
| [`archive\XXH32_reset`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L177) | `XXH_PUBLIC_API XXH_errorcode XXH32_reset ( XXH32_state_t * statePtr , unsigned int seed )` |
| [`archive\XXH32_update`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L178) | `XXH_PUBLIC_API XXH_errorcode XXH32_update ( XXH32_state_t * statePtr , const void * input , size_t length )` |
| [`archive\XXH64`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L226) | Calculate the 64-bit hash of sequence of length "len" stored at memory address "input". "seed" can be used to alter the result predictably. `XXH_PUBLIC_API XXH64_hash_t XXH64 ( const void * input , size_t length , unsigned long long seed )` |
| [`archive\XXH64_canonicalFromHash`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L240) | `XXH_PUBLIC_API void XXH64_canonicalFromHash ( XXH64_canonical_t * dst , XXH64_hash_t hash )` |
| [`archive\XXH64_copyState`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L232) | `XXH_PUBLIC_API void XXH64_copyState ( XXH64_state_t * dst_state , const XXH64_state_t * src_state )` |
| [`archive\XXH64_createState`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L230) | `XXH_PUBLIC_API XXH64_state_t * XXH64_createState ( void )` |
| [`archive\XXH64_digest`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L236) | `XXH_PUBLIC_API XXH64_hash_t XXH64_digest ( const XXH64_state_t * statePtr )` |
| [`archive\XXH64_freeState`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L231) | `XXH_PUBLIC_API XXH_errorcode XXH64_freeState ( XXH64_state_t * statePtr )` |
| [`archive\XXH64_hashFromCanonical`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L241) | `XXH_PUBLIC_API XXH64_hash_t XXH64_hashFromCanonical ( const XXH64_canonical_t * src )` |
| [`archive\XXH64_reset`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L234) | `XXH_PUBLIC_API XXH_errorcode XXH64_reset ( XXH64_state_t * statePtr , unsigned long long seed )` |
| [`archive\XXH64_update`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L235) | `XXH_PUBLIC_API XXH_errorcode XXH64_update ( XXH64_state_t * statePtr , const void * input , size_t length )` |
| [`archive\XXH_versionNumber`](../../third_party/lmx_c99_compact/vendor/lz4/lib/xxhash.h#L156) | `XXH_PUBLIC_API unsigned XXH_versionNumber ( void )` |

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
