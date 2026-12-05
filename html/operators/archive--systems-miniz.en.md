# miniz

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Group: `archive`.

<a id="library-systems-miniz"></a>
## miniz

Deflate, zlib-compatible compression and ZIP support include standalone checksums.

[Library help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/systems_miniz.lm3) · [Operation catalog](../../docs/core_catalog/catalog/systems_miniz.lmx)

### Example

Calculate the finalized CRC-32 of ASCII 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_miniz\capi_21c948acc80dbbdd(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_crc` | `0` — Initial CRC accumulator for a new input. |
| `arg_ptr` | A readable byte buffer containing the nine ASCII digits 123456789. |
| `arg_buf_len` | `9` — Exact input byte length. |

Conditions of this example:

- The checksum call borrows the bytes and allocates no archive or compressor state.

The example check expects: `3421780262`.

[Example, result check and source references](../../docs/core_catalog/bindings/systems_miniz.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `miniz/miniz.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\deflateInit`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L502) | `static int deflateInit ( mz_streamp pStream , int level )` |
| [`archive\deflateInit2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L506) | `static int deflateInit2 ( mz_streamp pStream , int level , int method , int window_bits , int mem_level , int strategy )` |
| [`archive\inflateInit`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L542) | `static int inflateInit ( mz_streamp pStream )` |
| [`archive\inflateInit2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L547) | `static int inflateInit2 ( mz_streamp pStream , int window_bits )` |
| [`archive\miniz__adler32`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L583) | `static mz_ulong adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )` |
| [`archive\miniz__compress`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L526) | `static int compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )` |
| [`archive\miniz__compress2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L530) | `static int compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )` |
| [`archive\miniz__compressBound`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L534) | `static mz_ulong compressBound ( mz_ulong source_len )` |
| [`archive\miniz__crc32`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L578) | `static mz_ulong crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )` |
| [`archive\miniz__deflate`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L514) | `static int deflate ( mz_streamp pStream , int flush )` |
| [`archive\miniz__deflateBound`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L522) | `static mz_ulong deflateBound ( mz_streamp pStream , mz_ulong source_len )` |
| [`archive\miniz__deflateEnd`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L518) | `static int deflateEnd ( mz_streamp pStream )` |
| [`archive\miniz__deflateReset`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L510) | `static int deflateReset ( mz_streamp pStream )` |
| [`archive\miniz__inflate`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L557) | `static int inflate ( mz_streamp pStream , int flush )` |
| [`archive\miniz__inflateEnd`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L562) | `static int inflateEnd ( mz_streamp pStream )` |
| [`archive\miniz__inflateReset`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L552) | `static int inflateReset ( mz_streamp pStream )` |
| [`archive\miniz__uncompress`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L567) | `static int uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )` |
| [`archive\miniz__uncompress2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L572) | `static int uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )` |
| [`archive\miniz__zError`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L591) | `static const char * zError ( int err )` |
| [`archive\mz_adler32`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L250) | mz\_adler32() returns the initial adler-32 value to use when called with ptr==NULL. `MINIZ_EXPORT mz_ulong mz_adler32 ( mz_ulong adler , const unsigned char * ptr , size_t buf_len )` |
| [`archive\mz_compress`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L402) | `MINIZ_EXPORT int mz_compress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )` |
| [`archive\mz_compress2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L403) | `MINIZ_EXPORT int mz_compress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len , int level )` |
| [`archive\mz_compressBound`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L406) | mz\_compressBound() returns a (very) conservative upper bound on the amount of data that could be generated by calling mz\_compress(). `MINIZ_EXPORT mz_ulong mz_compressBound ( mz_ulong source_len )` |
| [`archive\mz_crc32`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L254) | mz\_crc32() returns the initial CRC-32 value to use when called with ptr==NULL. `MINIZ_EXPORT mz_ulong mz_crc32 ( mz_ulong crc , const unsigned char * ptr , size_t buf_len )` |
| [`archive\mz_deflate`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L389) | `MINIZ_EXPORT int mz_deflate ( mz_streamp pStream , int flush )` |
| [`archive\mz_deflateBound`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L398) | mz\_deflateBound() returns a (very) conservative upper bound on the amount of data that could be generated by deflate(), assuming flush is set to only MZ\_NO\_FLUSH or MZ\_FINISH. `MINIZ_EXPORT mz_ulong mz_deflateBound ( mz_streamp pStream , mz_ulong source_len )` |
| [`archive\mz_deflateEnd`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L395) | `MINIZ_EXPORT int mz_deflateEnd ( mz_streamp pStream )` |
| [`archive\mz_deflateInit`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L367) | `MINIZ_EXPORT int mz_deflateInit ( mz_streamp pStream , int level )` |
| [`archive\mz_deflateInit2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L374) | `MINIZ_EXPORT int mz_deflateInit2 ( mz_streamp pStream , int level , int method , int window_bits , int mem_level , int strategy )` |
| [`archive\mz_deflateReset`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L377) | `MINIZ_EXPORT int mz_deflateReset ( mz_streamp pStream )` |
| [`archive\mz_error`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L448) | `MINIZ_EXPORT const char * mz_error ( int err )` |
| [`archive\mz_free`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L246) | mz\_free() internally uses the MZ\_FREE() macro (which by default calls free() unless you've modified the MZ\_MALLOC macro) to release a block allocated from the heap. `MINIZ_EXPORT void mz_free ( void * p )` |
| [`archive\mz_inflate`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L436) | `MINIZ_EXPORT int mz_inflate ( mz_streamp pStream , int flush )` |
| [`archive\mz_inflateEnd`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L439) | `MINIZ_EXPORT int mz_inflateEnd ( mz_streamp pStream )` |
| [`archive\mz_inflateInit`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L413) | `MINIZ_EXPORT int mz_inflateInit ( mz_streamp pStream )` |
| [`archive\mz_inflateInit2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L417) | `MINIZ_EXPORT int mz_inflateInit2 ( mz_streamp pStream , int window_bits )` |
| [`archive\mz_inflateReset`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L420) | `MINIZ_EXPORT int mz_inflateReset ( mz_streamp pStream )` |
| [`archive\mz_uncompress`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L443) | `MINIZ_EXPORT int mz_uncompress ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong source_len )` |
| [`archive\mz_uncompress2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L444) | `MINIZ_EXPORT int mz_uncompress2 ( unsigned char * pDest , mz_ulong * pDest_len , const unsigned char * pSource , mz_ulong * pSource_len )` |
| [`archive\mz_version`](../../third_party/lmx_c99_compact/vendor/miniz/miniz.h#L352) | `MINIZ_EXPORT const char * mz_version ( void )` |

#### `miniz/miniz_common.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\miniz_def_alloc_func`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_common.h#L80) | `extern MINIZ_EXPORT void * miniz_def_alloc_func ( void * opaque , size_t items , size_t size )` |
| [`archive\miniz_def_free_func`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_common.h#L81) | `extern MINIZ_EXPORT void miniz_def_free_func ( void * opaque , void * address )` |
| [`archive\miniz_def_realloc_func`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_common.h#L82) | `extern MINIZ_EXPORT void * miniz_def_realloc_func ( void * opaque , void * address , size_t items , size_t size )` |

#### `miniz/miniz_tdef.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\tdefl_compress`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L172) | `MINIZ_EXPORT tdefl_status tdefl_compress ( tdefl_compressor * d , const void * pIn_buf , size_t * pIn_buf_size , void * pOut_buf , size_t * pOut_buf_size , tdefl_flush flush )` |
| [`archive\tdefl_compress_buffer`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L176) | tdefl\_compress\_buffer() always consumes the entire input buffer. `MINIZ_EXPORT tdefl_status tdefl_compress_buffer ( tdefl_compressor * d , const void * pIn_buf , size_t in_buf_size , tdefl_flush flush )` |
| [`archive\tdefl_compress_mem_to_heap`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L56) | `MINIZ_EXPORT void * tdefl_compress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )` |
| [`archive\tdefl_compress_mem_to_mem`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L60) | `MINIZ_EXPORT size_t tdefl_compress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )` |
| [`archive\tdefl_compress_mem_to_output`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L79) | `MINIZ_EXPORT mz_bool tdefl_compress_mem_to_output ( const void * pBuf , size_t buf_len , tdefl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )` |
| [`archive\tdefl_compressor_alloc`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L191) | `MINIZ_EXPORT tdefl_compressor * tdefl_compressor_alloc ( void )` |
| [`archive\tdefl_compressor_free`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L192) | `MINIZ_EXPORT void tdefl_compressor_free ( tdefl_compressor * pComp )` |
| [`archive\tdefl_create_comp_flags_from_zip_params`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L185) | `MINIZ_EXPORT mz_uint tdefl_create_comp_flags_from_zip_params ( int level , int window_bits , int strategy )` |
| [`archive\tdefl_get_adler32`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L179) | `MINIZ_EXPORT mz_uint32 tdefl_get_adler32 ( tdefl_compressor * d )` |
| [`archive\tdefl_get_prev_return_status`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L178) | `MINIZ_EXPORT tdefl_status tdefl_get_prev_return_status ( tdefl_compressor * d )` |
| [`archive\tdefl_init`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L169) | `MINIZ_EXPORT tdefl_status tdefl_init ( tdefl_compressor * d , tdefl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )` |
| [`archive\tdefl_write_image_to_png_file_in_memory`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L73) | `MINIZ_EXPORT void * tdefl_write_image_to_png_file_in_memory ( const void * pImage , int w , int h , int num_chans , size_t * pLen_out )` |
| [`archive\tdefl_write_image_to_png_file_in_memory_ex`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tdef.h#L72) | `MINIZ_EXPORT void * tdefl_write_image_to_png_file_in_memory_ex ( const void * pImage , int w , int h , int num_chans , size_t * pLen_out , mz_uint level , mz_bool flip )` |

#### `miniz/miniz_tinfl.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\tinfl_decompress`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tinfl.h#L104) | `MINIZ_EXPORT tinfl_status tinfl_decompress ( tinfl_decompressor * r , const mz_uint8 * pIn_buf_next , size_t * pIn_buf_size , mz_uint8 * pOut_buf_start , mz_uint8 * pOut_buf_next , size_t * pOut_buf_size , const mz_uint32 decomp_flags )` |
| [`archive\tinfl_decompress_mem_to_callback`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tinfl.h#L42) | `MINIZ_EXPORT int tinfl_decompress_mem_to_callback ( const void * pIn_buf , size_t * pIn_buf_size , tinfl_put_buf_func_ptr pPut_buf_func , void * pPut_buf_user , int flags )` |
| [`archive\tinfl_decompress_mem_to_heap`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tinfl.h#L32) | `MINIZ_EXPORT void * tinfl_decompress_mem_to_heap ( const void * pSrc_buf , size_t src_buf_len , size_t * pOut_len , int flags )` |
| [`archive\tinfl_decompress_mem_to_mem`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tinfl.h#L37) | `MINIZ_EXPORT size_t tinfl_decompress_mem_to_mem ( void * pOut_buf , size_t out_buf_len , const void * pSrc_buf , size_t src_buf_len , int flags )` |
| [`archive\tinfl_decompressor_alloc`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tinfl.h#L51) | `MINIZ_EXPORT tinfl_decompressor * tinfl_decompressor_alloc ( void )` |
| [`archive\tinfl_decompressor_free`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_tinfl.h#L52) | `MINIZ_EXPORT void tinfl_decompressor_free ( tinfl_decompressor * pDecomp )` |

#### `miniz/miniz_zip.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\mz_zip_add_mem_to_archive_file_in_place`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L437) | `MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )` |
| [`archive\mz_zip_add_mem_to_archive_file_in_place_v2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L438) | `MINIZ_EXPORT mz_bool mz_zip_add_mem_to_archive_file_in_place_v2 ( const char * pZip_filename , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_zip_error * pErr )` |
| [`archive\mz_zip_clear_last_error`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L258) | `MINIZ_EXPORT mz_zip_error mz_zip_clear_last_error ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_end`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L353) | `MINIZ_EXPORT mz_bool mz_zip_end ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_extract_archive_file_to_heap`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L444) | `MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap ( const char * pZip_filename , const char * pArchive_name , size_t * pSize , mz_uint flags )` |
| [`archive\mz_zip_extract_archive_file_to_heap_v2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L445) | `MINIZ_EXPORT void * mz_zip_extract_archive_file_to_heap_v2 ( const char * pZip_filename , const char * pArchive_name , const char * pComment , size_t * pSize , mz_uint flags , mz_zip_error * pErr )` |
| [`archive\mz_zip_get_archive_file_start_offset`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L248) | `MINIZ_EXPORT mz_uint64 mz_zip_get_archive_file_start_offset ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_get_archive_size`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L247) | `MINIZ_EXPORT mz_uint64 mz_zip_get_archive_size ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_get_central_dir_size`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L290) | `MINIZ_EXPORT size_t mz_zip_get_central_dir_size ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_get_cfile`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L249) | `MINIZ_EXPORT MZ_FILE * mz_zip_get_cfile ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_get_error_string`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L260) | `MINIZ_EXPORT const char * mz_zip_get_error_string ( mz_zip_error mz_err )` |
| [`archive\mz_zip_get_last_error`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L259) | `MINIZ_EXPORT mz_zip_error mz_zip_get_last_error ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_get_mode`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L241) | `MINIZ_EXPORT mz_zip_mode mz_zip_get_mode ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_get_type`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L242) | `MINIZ_EXPORT mz_zip_type mz_zip_get_type ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_is_zip64`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L286) | `MINIZ_EXPORT mz_bool mz_zip_is_zip64 ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_peek_last_error`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L257) | `MINIZ_EXPORT mz_zip_error mz_zip_peek_last_error ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_read_archive_data`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L252) | `MINIZ_EXPORT size_t mz_zip_read_archive_data ( mz_zip_archive * pZip , mz_uint64 file_ofs , void * pBuf , size_t n )` |
| [`archive\mz_zip_reader_end`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L233) | `MINIZ_EXPORT mz_bool mz_zip_reader_end ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_reader_extract_file_iter_new`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L313) | `MINIZ_EXPORT mz_zip_reader_extract_iter_state * mz_zip_reader_extract_file_iter_new ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_file_to_callback`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L309) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_callback ( mz_zip_archive * pZip , const char * pFilename , mz_file_write_func pCallback , void * pOpaque , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_file_to_cfile`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L325) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_cfile ( mz_zip_archive * pZip , const char * pArchive_filename , MZ_FILE * pFile , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_file_to_file`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L321) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_file ( mz_zip_archive * pZip , const char * pArchive_filename , const char * pDst_filename , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_file_to_heap`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L305) | `MINIZ_EXPORT void * mz_zip_reader_extract_file_to_heap ( mz_zip_archive * pZip , const char * pFilename , size_t * pSize , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_file_to_mem`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L299) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_mem ( mz_zip_archive * pZip , const char * pFilename , void * pBuf , size_t buf_size , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_file_to_mem_no_alloc`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L295) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_file_to_mem_no_alloc ( mz_zip_archive * pZip , const char * pFilename , void * pBuf , size_t buf_size , mz_uint flags , void * pUser_read_buf , size_t user_read_buf_size )` |
| [`archive\mz_zip_reader_extract_iter_free`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L315) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_iter_free ( mz_zip_reader_extract_iter_state * pState )` |
| [`archive\mz_zip_reader_extract_iter_new`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L312) | `MINIZ_EXPORT mz_zip_reader_extract_iter_state * mz_zip_reader_extract_iter_new ( mz_zip_archive * pZip , mz_uint file_index , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_iter_read`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L314) | `MINIZ_EXPORT size_t mz_zip_reader_extract_iter_read ( mz_zip_reader_extract_iter_state * pState , void * pvBuf , size_t buf_size )` |
| [`archive\mz_zip_reader_extract_to_callback`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L308) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_callback ( mz_zip_archive * pZip , mz_uint file_index , mz_file_write_func pCallback , void * pOpaque , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_to_cfile`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L324) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_cfile ( mz_zip_archive * pZip , mz_uint file_index , MZ_FILE * File , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_to_file`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L320) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_file ( mz_zip_archive * pZip , mz_uint file_index , const char * pDst_filename , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_to_heap`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L304) | `MINIZ_EXPORT void * mz_zip_reader_extract_to_heap ( mz_zip_archive * pZip , mz_uint file_index , size_t * pSize , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_to_mem`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L298) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_mem ( mz_zip_archive * pZip , mz_uint file_index , void * pBuf , size_t buf_size , mz_uint flags )` |
| [`archive\mz_zip_reader_extract_to_mem_no_alloc`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L294) | `MINIZ_EXPORT mz_bool mz_zip_reader_extract_to_mem_no_alloc ( mz_zip_archive * pZip , mz_uint file_index , void * pBuf , size_t buf_size , mz_uint flags , void * pUser_read_buf , size_t user_read_buf_size )` |
| [`archive\mz_zip_reader_file_stat`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L282) | `MINIZ_EXPORT mz_bool mz_zip_reader_file_stat ( mz_zip_archive * pZip , mz_uint file_index , mz_zip_archive_file_stat * pStat )` |
| [`archive\mz_zip_reader_get_filename`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L273) | `MINIZ_EXPORT mz_uint mz_zip_reader_get_filename ( mz_zip_archive * pZip , mz_uint file_index , char * pFilename , mz_uint filename_buf_size )` |
| [`archive\mz_zip_reader_get_num_files`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L245) | `MINIZ_EXPORT mz_uint mz_zip_reader_get_num_files ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_reader_init`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L215) | `MINIZ_EXPORT mz_bool mz_zip_reader_init ( mz_zip_archive * pZip , mz_uint64 size , mz_uint flags )` |
| [`archive\mz_zip_reader_init_cfile`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L229) | `MINIZ_EXPORT mz_bool mz_zip_reader_init_cfile ( mz_zip_archive * pZip , MZ_FILE * pFile , mz_uint64 archive_size , mz_uint flags )` |
| [`archive\mz_zip_reader_init_file`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L223) | `MINIZ_EXPORT mz_bool mz_zip_reader_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint32 flags )` |
| [`archive\mz_zip_reader_init_file_v2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L224) | `MINIZ_EXPORT mz_bool mz_zip_reader_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags , mz_uint64 file_start_ofs , mz_uint64 archive_size )` |
| [`archive\mz_zip_reader_init_mem`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L217) | `MINIZ_EXPORT mz_bool mz_zip_reader_init_mem ( mz_zip_archive * pZip , const void * pMem , size_t size , mz_uint flags )` |
| [`archive\mz_zip_reader_is_file_a_directory`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L263) | `MINIZ_EXPORT mz_bool mz_zip_reader_is_file_a_directory ( mz_zip_archive * pZip , mz_uint file_index )` |
| [`archive\mz_zip_reader_is_file_encrypted`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L266) | `MINIZ_EXPORT mz_bool mz_zip_reader_is_file_encrypted ( mz_zip_archive * pZip , mz_uint file_index )` |
| [`archive\mz_zip_reader_is_file_supported`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L269) | `MINIZ_EXPORT mz_bool mz_zip_reader_is_file_supported ( mz_zip_archive * pZip , mz_uint file_index )` |
| [`archive\mz_zip_reader_locate_file`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L278) | `MINIZ_EXPORT int mz_zip_reader_locate_file ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags )` |
| [`archive\mz_zip_reader_locate_file_v2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L279) | `MINIZ_EXPORT mz_bool mz_zip_reader_locate_file_v2 ( mz_zip_archive * pZip , const char * pName , const char * pComment , mz_uint flags , mz_uint32 * file_index )` |
| [`archive\mz_zip_set_last_error`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L256) | `MINIZ_EXPORT mz_zip_error mz_zip_set_last_error ( mz_zip_archive * pZip , mz_zip_error err_num )` |
| [`archive\mz_zip_validate_archive`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L344) | `MINIZ_EXPORT mz_bool mz_zip_validate_archive ( mz_zip_archive * pZip , mz_uint flags )` |
| [`archive\mz_zip_validate_file`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L341) | `MINIZ_EXPORT mz_bool mz_zip_validate_file ( mz_zip_archive * pZip , mz_uint file_index , mz_uint flags )` |
| [`archive\mz_zip_validate_file_archive`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L349) | `MINIZ_EXPORT mz_bool mz_zip_validate_file_archive ( const char * pFilename , mz_uint flags , mz_zip_error * pErr )` |
| [`archive\mz_zip_validate_mem_archive`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L347) | `MINIZ_EXPORT mz_bool mz_zip_validate_mem_archive ( const void * pMem , size_t size , mz_uint flags , mz_zip_error * pErr )` |
| [`archive\mz_zip_writer_add_cfile`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L409) | `MINIZ_EXPORT mz_bool mz_zip_writer_add_cfile ( mz_zip_archive * pZip , const char * pArchive_name , MZ_FILE * pSrc_file , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )` |
| [`archive\mz_zip_writer_add_file`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L406) | `MINIZ_EXPORT mz_bool mz_zip_writer_add_file ( mz_zip_archive * pZip , const char * pArchive_name , const char * pSrc_filename , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags )` |
| [`archive\mz_zip_writer_add_from_zip_reader`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L416) | `MINIZ_EXPORT mz_bool mz_zip_writer_add_from_zip_reader ( mz_zip_archive * pZip , mz_zip_archive * pSource_zip , mz_uint src_file_index )` |
| [`archive\mz_zip_writer_add_mem`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L386) | `MINIZ_EXPORT mz_bool mz_zip_writer_add_mem ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , mz_uint level_and_flags )` |
| [`archive\mz_zip_writer_add_mem_ex`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L390) | `MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 )` |
| [`archive\mz_zip_writer_add_mem_ex_v2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L393) | `MINIZ_EXPORT mz_bool mz_zip_writer_add_mem_ex_v2 ( mz_zip_archive * pZip , const char * pArchive_name , const void * pBuf , size_t buf_size , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , mz_uint64 uncomp_size , mz_uint32 uncomp_crc32 , MZ_TIME_T * last_modified , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )` |
| [`archive\mz_zip_writer_add_read_buf_callback`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L399) | `MINIZ_EXPORT mz_bool mz_zip_writer_add_read_buf_callback ( mz_zip_archive * pZip , const char * pArchive_name , mz_file_read_func read_callback , void * callback_opaque , mz_uint64 max_size , const MZ_TIME_T * pFile_time , const void * pComment , mz_uint16 comment_size , mz_uint level_and_flags , const char * user_extra_data_local , mz_uint user_extra_data_local_len , const char * user_extra_data_central , mz_uint user_extra_data_central_len )` |
| [`archive\mz_zip_writer_end`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L429) | `MINIZ_EXPORT mz_bool mz_zip_writer_end ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_writer_finalize_archive`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L421) | `MINIZ_EXPORT mz_bool mz_zip_writer_finalize_archive ( mz_zip_archive * pZip )` |
| [`archive\mz_zip_writer_finalize_heap_archive`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L425) | `MINIZ_EXPORT mz_bool mz_zip_writer_finalize_heap_archive ( mz_zip_archive * pZip , void * * ppBuf , size_t * pSize )` |
| [`archive\mz_zip_writer_init`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L362) | `MINIZ_EXPORT mz_bool mz_zip_writer_init ( mz_zip_archive * pZip , mz_uint64 existing_size )` |
| [`archive\mz_zip_writer_init_cfile`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L371) | `MINIZ_EXPORT mz_bool mz_zip_writer_init_cfile ( mz_zip_archive * pZip , MZ_FILE * pFile , mz_uint flags )` |
| [`archive\mz_zip_writer_init_file`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L369) | `MINIZ_EXPORT mz_bool mz_zip_writer_init_file ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning )` |
| [`archive\mz_zip_writer_init_file_v2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L370) | `MINIZ_EXPORT mz_bool mz_zip_writer_init_file_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint64 size_to_reserve_at_beginning , mz_uint flags )` |
| [`archive\mz_zip_writer_init_from_reader`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L380) | `MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader ( mz_zip_archive * pZip , const char * pFilename )` |
| [`archive\mz_zip_writer_init_from_reader_v2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L381) | `MINIZ_EXPORT mz_bool mz_zip_writer_init_from_reader_v2 ( mz_zip_archive * pZip , const char * pFilename , mz_uint flags )` |
| [`archive\mz_zip_writer_init_heap`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L365) | `MINIZ_EXPORT mz_bool mz_zip_writer_init_heap ( mz_zip_archive * pZip , size_t size_to_reserve_at_beginning , size_t initial_allocation_size )` |
| [`archive\mz_zip_writer_init_heap_v2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L366) | `MINIZ_EXPORT mz_bool mz_zip_writer_init_heap_v2 ( mz_zip_archive * pZip , size_t size_to_reserve_at_beginning , size_t initial_allocation_size , mz_uint flags )` |
| [`archive\mz_zip_writer_init_v2`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L363) | `MINIZ_EXPORT mz_bool mz_zip_writer_init_v2 ( mz_zip_archive * pZip , mz_uint64 existing_size , mz_uint flags )` |
| [`archive\mz_zip_zero_struct`](../../third_party/lmx_c99_compact/vendor/miniz/miniz_zip.h#L239) | `MINIZ_EXPORT void mz_zip_zero_struct ( mz_zip_archive * pZip )` |

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
