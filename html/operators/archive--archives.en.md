# Archive entries and files

Archive entries and files — the LZ4, LZMA SDK, microtar, miniz, MiniZip, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Group: `archive`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_kuba_zip.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_kuba_zip.lmx) |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | [Catalog](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx) |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_zlib.lm3) | [Catalog](../../docs/core_catalog/catalog/base_zlib.lmx) |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_lz4.lmx) |
| microtar | [Help](../../docs/core_catalog/bindings/systems_microtar.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_microtar.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_microtar.lmx) |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_miniz.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_miniz.lmx) |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/xlsxio_minizip.lm3) | [Catalog](../../docs/core_catalog/catalog/xlsxio_minizip.lmx) |

<a id="purpose-archives"></a>
## Archive entries and files

- [`archive\Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L125)
- [`archive\Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L126)
- [`archive\Buf_Create`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L127)
- [`archive\Buf_Free`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L128)
- [`archive\Buf_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L129)
- [`archive\DynBuf_Construct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L175)
- [`archive\DynBuf_Free`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L176)
- [`archive\DynBuf_SeekToBeg`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L177)
- [`archive\DynBuf_Write`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L178)
- [`archive\FileInStream_CreateVTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L187)
- [`archive\FileOutStream_CreateVTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L188)
- [`archive\FileSeqInStream_CreateVTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L189)
- [`archive\File_Close`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L190)
- [`archive\File_Construct`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L191)
- [`archive\File_GetLength`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L192)
- [`archive\File_Read`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L193)
- [`archive\File_Seek`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L194)
- [`archive\File_Write`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L195)
- [`archive\Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L216)
- [`archive\Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L217)
- [`archive\InFile_Open`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L234)
- [`archive\InFile_OpenW`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L235)
- [`archive\LZ4F_read`](../../docs/core_catalog/catalog/systems_lz4.lmx#L97) — Read lz4file content to buffer. `lz4f` must use LZ4_readOpen to set first. `buf` read data buffer. `size` read data buffer size.
- [`archive\LZ4F_readClose`](../../docs/core_catalog/catalog/systems_lz4.lmx#L98) — Close lz4file handle. `lz4f` must use LZ4_readOpen to set first.
- [`archive\LZ4F_readOpen`](../../docs/core_catalog/catalog/systems_lz4.lmx#L99) — Opens an LZ4 file for reading.
- [`archive\LZ4F_readOpen_advanced`](../../docs/core_catalog/catalog/systems_lz4.lmx#L100) — v1.11.0+ Same as LZ4F_readOpen(), with all allocations performed by @customMem : the handle, its buffers, and its decompression context, up to LZ4F_readClose().
- [`archive\LZ4F_seek`](../../docs/core_catalog/catalog/systems_lz4.lmx#L103) — v1.11.0+ Moves the reading position within decoded data, like fseek(). @origin : SEEK_SET (from the beginning) or SEEK_CUR (from current position).
- [`archive\LZ4F_tell`](../../docs/core_catalog/catalog/systems_lz4.lmx#L104)
- [`archive\LZ4F_write`](../../docs/core_catalog/catalog/systems_lz4.lmx#L106) — Write buffer to lz4file. `lz4f` must use LZ4F_writeOpen to set first. `buf` write data buffer. `size` write data buffer size.
- [`archive\LZ4F_writeClose`](../../docs/core_catalog/catalog/systems_lz4.lmx#L107) — Close lz4file handle. `lz4f` must use LZ4F_writeOpen to set first.
- [`archive\LZ4F_writeOpen`](../../docs/core_catalog/catalog/systems_lz4.lmx#L108) — Opens an LZ4 file for writing.
- [`archive\LZ4F_writeOpen_advanced`](../../docs/core_catalog/catalog/systems_lz4.lmx#L109) — v1.11.0+ Same as LZ4F_writeOpen(), with all allocations performed by @customMem : the handle, its buffer, and its compression context, up to LZ4F_writeClose().
- [`archive\LookInStream_LookRead`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L243)
- [`archive\LookInStream_Read`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L244)
- [`archive\LookInStream_Read2`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L245)
- [`archive\LookInStream_SeekTo`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L246)
- [`archive\LookToRead2_CreateVTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L247)
- [`archive\OutFile_Open`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L365)
- [`archive\OutFile_OpenW`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L366)
- [`archive\Ppmd7z_EncodeSymbols`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L393)
- [`archive\Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L394)
- [`archive\Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L395)
- [`archive\SecToLook_CreateVTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L413)
- [`archive\SecToRead_CreateVTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L414)
- [`archive\SeqInStream_ReadByte`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L427)
- [`archive\SeqInStream_ReadMax`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L428)
- [`archive\SzAlloc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L446)
- [`archive\SzAllocTemp`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L447)
- [`archive\SzArEx_Extract`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L448) — SzArEx_Extract extracts file from archive
- [`archive\SzArEx_Free`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L449)
- [`archive\SzArEx_GetFileNameUtf16`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L450)
- [`archive\SzArEx_GetFolderFullPackSize`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L452)
- [`archive\SzArEx_GetFolderStreamPos`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L453)
- [`archive\SzArEx_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L454)
- [`archive\SzArEx_Open`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L456) — SzArEx_Open Errors: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL
- [`archive\SzFree`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L461)
- [`archive\SzFreeTemp`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L462)
- [`archive\SzGetNextFolderItem`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L463)
- [`archive\fill_fopen64_filefunc`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L57)
- [`archive\fill_fopen_filefunc`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L58)
- [`archive\fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L59)
- [`archive\gzclearerr`](../../docs/core_catalog/catalog/base_zlib.lmx#L94) — Clear the error and end-of-file flags for file.
- [`archive\gzclose`](../../docs/core_catalog/catalog/base_zlib.lmx#L95) — Flush all pending output for file, if necessary, close file and deallocate the (de)compression state.
- [`archive\gzclose_r`](../../docs/core_catalog/catalog/base_zlib.lmx#L96)
- [`archive\gzclose_w`](../../docs/core_catalog/catalog/base_zlib.lmx#L97) — Same as gzclose(), but gzclose_r() is only for use when reading, and gzclose_w() is only for use when writing or appending.
- [`archive\gzeof`](../../docs/core_catalog/catalog/base_zlib.lmx#L100)
- [`archive\gzerror`](../../docs/core_catalog/catalog/base_zlib.lmx#L101)
- [`archive\gzflush`](../../docs/core_catalog/catalog/base_zlib.lmx#L102)
- [`archive\gzgetc`](../../docs/core_catalog/catalog/base_zlib.lmx#L105) — Read and decompress one byte from file. gzgetc returns this byte or -1 in case of end of file or error.
- [`archive\gzgetc_`](../../docs/core_catalog/catalog/base_zlib.lmx#L107)
- [`archive\gzopen`](../../docs/core_catalog/catalog/base_zlib.lmx#L113)
- [`archive\gzopen64`](../../docs/core_catalog/catalog/base_zlib.lmx#L114)
- [`archive\gzopen_w`](../../docs/core_catalog/catalog/base_zlib.lmx#L115)
- [`archive\gzprintf`](../../docs/core_catalog/catalog/base_zlib.lmx#L116)
- [`archive\gzputc`](../../docs/core_catalog/catalog/base_zlib.lmx#L117) — Compress and write c, converted to an unsigned char, into file. gzputc returns the value that was written, or -1 in case of error.
- [`archive\gzputs`](../../docs/core_catalog/catalog/base_zlib.lmx#L118) — Compress and write the given null-terminated string s to file, excluding the terminating null character.
- [`archive\gzread`](../../docs/core_catalog/catalog/base_zlib.lmx#L119) — Read and decompress up to len uncompressed bytes from file into buf.
- [`archive\gzseek`](../../docs/core_catalog/catalog/base_zlib.lmx#L122)
- [`archive\gzseek64`](../../docs/core_catalog/catalog/base_zlib.lmx#L123)
- [`archive\gztell`](../../docs/core_catalog/catalog/base_zlib.lmx#L126)
- [`archive\gztell64`](../../docs/core_catalog/catalog/base_zlib.lmx#L127)
- [`archive\gzwrite`](../../docs/core_catalog/catalog/base_zlib.lmx#L130) — Compress and write the len uncompressed bytes at buf to file. gzwrite returns the number of uncompressed bytes written, or 0 in case of error or if len is 0.
- [`archive\mtar_close`](../../docs/core_catalog/catalog/systems_microtar.lmx#L42)
- [`archive\mtar_finalize`](../../docs/core_catalog/catalog/systems_microtar.lmx#L43)
- [`archive\mtar_find`](../../docs/core_catalog/catalog/systems_microtar.lmx#L44)
- [`archive\mtar_next`](../../docs/core_catalog/catalog/systems_microtar.lmx#L45)
- [`archive\mtar_open`](../../docs/core_catalog/catalog/systems_microtar.lmx#L46)
- [`archive\mtar_read_data`](../../docs/core_catalog/catalog/systems_microtar.lmx#L47)
- [`archive\mtar_read_header`](../../docs/core_catalog/catalog/systems_microtar.lmx#L48)
- [`archive\mtar_rewind`](../../docs/core_catalog/catalog/systems_microtar.lmx#L49)
- [`archive\mtar_seek`](../../docs/core_catalog/catalog/systems_microtar.lmx#L50)
- [`archive\mtar_strerror`](../../docs/core_catalog/catalog/systems_microtar.lmx#L51)
- [`archive\mtar_write_data`](../../docs/core_catalog/catalog/systems_microtar.lmx#L52)
- [`archive\mtar_write_dir_header`](../../docs/core_catalog/catalog/systems_microtar.lmx#L53)
- [`archive\mtar_write_file_header`](../../docs/core_catalog/catalog/systems_microtar.lmx#L54)
- [`archive\mtar_write_header`](../../docs/core_catalog/catalog/systems_microtar.lmx#L55)
- [`archive\mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/catalog/systems_miniz.lmx#L113)
- [`archive\mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L114)
- [`archive\mz_zip_clear_last_error`](../../docs/core_catalog/catalog/systems_miniz.lmx#L115)
- [`archive\mz_zip_end`](../../docs/core_catalog/catalog/systems_miniz.lmx#L116)
- [`archive\mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/catalog/systems_miniz.lmx#L117)
- [`archive\mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L118)
- [`archive\mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/catalog/systems_miniz.lmx#L119)
- [`archive\mz_zip_get_archive_size`](../../docs/core_catalog/catalog/systems_miniz.lmx#L120)
- [`archive\mz_zip_get_central_dir_size`](../../docs/core_catalog/catalog/systems_miniz.lmx#L121)
- [`archive\mz_zip_get_cfile`](../../docs/core_catalog/catalog/systems_miniz.lmx#L122)
- [`archive\mz_zip_get_error_string`](../../docs/core_catalog/catalog/systems_miniz.lmx#L123)
- [`archive\mz_zip_get_last_error`](../../docs/core_catalog/catalog/systems_miniz.lmx#L124)
- [`archive\mz_zip_get_mode`](../../docs/core_catalog/catalog/systems_miniz.lmx#L125)
- [`archive\mz_zip_get_type`](../../docs/core_catalog/catalog/systems_miniz.lmx#L126)
- [`archive\mz_zip_is_zip64`](../../docs/core_catalog/catalog/systems_miniz.lmx#L127)
- [`archive\mz_zip_peek_last_error`](../../docs/core_catalog/catalog/systems_miniz.lmx#L128)
- [`archive\mz_zip_read_archive_data`](../../docs/core_catalog/catalog/systems_miniz.lmx#L129)
- [`archive\mz_zip_reader_end`](../../docs/core_catalog/catalog/systems_miniz.lmx#L130)
- [`archive\mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/catalog/systems_miniz.lmx#L131)
- [`archive\mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/catalog/systems_miniz.lmx#L132)
- [`archive\mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/catalog/systems_miniz.lmx#L133)
- [`archive\mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/catalog/systems_miniz.lmx#L134)
- [`archive\mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/catalog/systems_miniz.lmx#L135)
- [`archive\mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/catalog/systems_miniz.lmx#L136)
- [`archive\mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/catalog/systems_miniz.lmx#L137)
- [`archive\mz_zip_reader_extract_iter_free`](../../docs/core_catalog/catalog/systems_miniz.lmx#L138)
- [`archive\mz_zip_reader_extract_iter_new`](../../docs/core_catalog/catalog/systems_miniz.lmx#L139)
- [`archive\mz_zip_reader_extract_iter_read`](../../docs/core_catalog/catalog/systems_miniz.lmx#L140)
- [`archive\mz_zip_reader_extract_to_callback`](../../docs/core_catalog/catalog/systems_miniz.lmx#L141)
- [`archive\mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/catalog/systems_miniz.lmx#L142)
- [`archive\mz_zip_reader_extract_to_file`](../../docs/core_catalog/catalog/systems_miniz.lmx#L143)
- [`archive\mz_zip_reader_extract_to_heap`](../../docs/core_catalog/catalog/systems_miniz.lmx#L144)
- [`archive\mz_zip_reader_extract_to_mem`](../../docs/core_catalog/catalog/systems_miniz.lmx#L145)
- [`archive\mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/catalog/systems_miniz.lmx#L146)
- [`archive\mz_zip_reader_file_stat`](../../docs/core_catalog/catalog/systems_miniz.lmx#L147)
- [`archive\mz_zip_reader_get_filename`](../../docs/core_catalog/catalog/systems_miniz.lmx#L148)
- [`archive\mz_zip_reader_get_num_files`](../../docs/core_catalog/catalog/systems_miniz.lmx#L149)
- [`archive\mz_zip_reader_init`](../../docs/core_catalog/catalog/systems_miniz.lmx#L150)
- [`archive\mz_zip_reader_init_cfile`](../../docs/core_catalog/catalog/systems_miniz.lmx#L151)
- [`archive\mz_zip_reader_init_file`](../../docs/core_catalog/catalog/systems_miniz.lmx#L152)
- [`archive\mz_zip_reader_init_file_v2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L153)
- [`archive\mz_zip_reader_init_mem`](../../docs/core_catalog/catalog/systems_miniz.lmx#L154)
- [`archive\mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/catalog/systems_miniz.lmx#L155)
- [`archive\mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/catalog/systems_miniz.lmx#L156)
- [`archive\mz_zip_reader_is_file_supported`](../../docs/core_catalog/catalog/systems_miniz.lmx#L157)
- [`archive\mz_zip_reader_locate_file`](../../docs/core_catalog/catalog/systems_miniz.lmx#L158)
- [`archive\mz_zip_reader_locate_file_v2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L159)
- [`archive\mz_zip_set_last_error`](../../docs/core_catalog/catalog/systems_miniz.lmx#L160)
- [`archive\mz_zip_validate_archive`](../../docs/core_catalog/catalog/systems_miniz.lmx#L167)
- [`archive\mz_zip_validate_file`](../../docs/core_catalog/catalog/systems_miniz.lmx#L168)
- [`archive\mz_zip_validate_file_archive`](../../docs/core_catalog/catalog/systems_miniz.lmx#L169)
- [`archive\mz_zip_validate_mem_archive`](../../docs/core_catalog/catalog/systems_miniz.lmx#L170)
- [`archive\mz_zip_writer_add_cfile`](../../docs/core_catalog/catalog/systems_miniz.lmx#L171)
- [`archive\mz_zip_writer_add_file`](../../docs/core_catalog/catalog/systems_miniz.lmx#L172)
- [`archive\mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/catalog/systems_miniz.lmx#L173)
- [`archive\mz_zip_writer_add_mem`](../../docs/core_catalog/catalog/systems_miniz.lmx#L174)
- [`archive\mz_zip_writer_add_mem_ex`](../../docs/core_catalog/catalog/systems_miniz.lmx#L175)
- [`archive\mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L176)
- [`archive\mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/catalog/systems_miniz.lmx#L177)
- [`archive\mz_zip_writer_end`](../../docs/core_catalog/catalog/systems_miniz.lmx#L178)
- [`archive\mz_zip_writer_finalize_archive`](../../docs/core_catalog/catalog/systems_miniz.lmx#L179)
- [`archive\mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/catalog/systems_miniz.lmx#L180)
- [`archive\mz_zip_writer_init`](../../docs/core_catalog/catalog/systems_miniz.lmx#L181)
- [`archive\mz_zip_writer_init_cfile`](../../docs/core_catalog/catalog/systems_miniz.lmx#L182)
- [`archive\mz_zip_writer_init_file`](../../docs/core_catalog/catalog/systems_miniz.lmx#L183)
- [`archive\mz_zip_writer_init_file_v2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L184)
- [`archive\mz_zip_writer_init_from_reader`](../../docs/core_catalog/catalog/systems_miniz.lmx#L185)
- [`archive\mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L186)
- [`archive\mz_zip_writer_init_heap`](../../docs/core_catalog/catalog/systems_miniz.lmx#L187)
- [`archive\mz_zip_writer_init_heap_v2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L188)
- [`archive\mz_zip_writer_init_v2`](../../docs/core_catalog/catalog/systems_miniz.lmx#L189)
- [`archive\mz_zip_zero_struct`](../../docs/core_catalog/catalog/systems_miniz.lmx#L190)
- [`archive\tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/catalog/systems_miniz.lmx#L198)
- [`archive\tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/catalog/systems_miniz.lmx#L203)
- [`archive\tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/catalog/systems_miniz.lmx#L204)
- [`archive\unzClose`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L68)
- [`archive\unzCloseCurrentFile`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L69)
- [`archive\unzGetCurrentFileInfo`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L70)
- [`archive\unzGetCurrentFileInfo64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L71)
- [`archive\unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L72)
- [`archive\unzGetFilePos`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L73)
- [`archive\unzGetFilePos64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L74)
- [`archive\unzGetGlobalComment`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L75)
- [`archive\unzGetGlobalInfo`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L76)
- [`archive\unzGetGlobalInfo64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L77)
- [`archive\unzGetLocalExtrafield`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L78)
- [`archive\unzGetOffset`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L79)
- [`archive\unzGetOffset64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L80)
- [`archive\unzGoToFilePos`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L81)
- [`archive\unzGoToFilePos64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L82)
- [`archive\unzGoToFirstFile`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L83)
- [`archive\unzGoToNextFile`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L84)
- [`archive\unzLocateFile`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L85)
- [`archive\unzOpen`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L86)
- [`archive\unzOpen2`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L87)
- [`archive\unzOpen2_64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L88)
- [`archive\unzOpen64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L89)
- [`archive\unzOpenCurrentFile`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L90)
- [`archive\unzOpenCurrentFile2`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L91)
- [`archive\unzOpenCurrentFile3`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L92)
- [`archive\unzOpenCurrentFilePassword`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L93)
- [`archive\unzReadCurrentFile`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L94)
- [`archive\unzRepair`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L95)
- [`archive\unzSetOffset`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L96)
- [`archive\unzSetOffset64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L97)
- [`archive\unzStringFileNameCompare`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L98)
- [`archive\unzeof`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L99)
- [`archive\unztell`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L100)
- [`archive\unztell64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L101)
- [`archive\zipAlreadyThere`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L103)
- [`archive\zipClose`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L104)
- [`archive\zipCloseFileInZip`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L105)
- [`archive\zipCloseFileInZipRaw`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L106)
- [`archive\zipCloseFileInZipRaw64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L107)
- [`archive\zipOpen`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L108)
- [`archive\zipOpen2`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L109)
- [`archive\zipOpen2_64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L110)
- [`archive\zipOpen3`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L111)
- [`archive\zipOpen64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L112)
- [`archive\zipOpenNewFileInZip`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L113)
- [`archive\zipOpenNewFileInZip2`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L114)
- [`archive\zipOpenNewFileInZip2_64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L115)
- [`archive\zipOpenNewFileInZip3`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L116)
- [`archive\zipOpenNewFileInZip3_64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L117)
- [`archive\zipOpenNewFileInZip4`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L118)
- [`archive\zipOpenNewFileInZip4_64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L119)
- [`archive\zipOpenNewFileInZip64`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L120)
- [`archive\zipRemoveExtraInfoBlock`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L121)
- [`archive\zipWriteInFileInZip`](../../docs/core_catalog/catalog/xlsxio_minizip.lmx#L122)
- [`archive\zip_close`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L42) — Closes the zip archive, releases resources - always finalize.
- [`archive\zip_create`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L43) — Creates a new archive and puts files into a single zip archive.
- [`archive\zip_cstream_close`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L44) — Closes the zip archive, releases resources - always finalize.
- [`archive\zip_cstream_open`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L45) — Opens zip archive from existing FILE stream with compression level using the given mode.
- [`archive\zip_cstream_openwitherror`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L46) — Opens zip archive from existing FILE stream with compression level using the given mode.
- [`archive\zip_entries_delete`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L47) — Deletes zip archive entries.
- [`archive\zip_entries_deletebyindex`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L48) — Deletes zip archive entries.
- [`archive\zip_entries_total`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L49)
- [`archive\zip_entry_close`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L50) — Closes a zip entry, flushes buffer and releases resources.
- [`archive\zip_entry_comp_size`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L51)
- [`archive\zip_entry_dir_offset`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L53)
- [`archive\zip_entry_extract`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L54) — Extracts the current zip entry using a callback function (on_extract).
- [`archive\zip_entry_fread`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L55) — Extracts the current zip entry into output file.
- [`archive\zip_entry_fwrite`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L56) — Compresses a file for the current zip entry.
- [`archive\zip_entry_header_offset`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L57)
- [`archive\zip_entry_index`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L58)
- [`archive\zip_entry_isdir`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L59) — Determines if the current zip entry is a directory entry.
- [`archive\zip_entry_issymlink`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L60) — Determines if the current zip entry is a symlink.
- [`archive\zip_entry_name`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L61)
- [`archive\zip_entry_noallocread`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L62) — Extracts the current zip entry into a memory buffer using no memory allocation.
- [`archive\zip_entry_noallocreadwithoffset`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L63) — Extracts the part of the current zip entry into a memory buffer using no memory allocation for the buffer.
- [`archive\zip_entry_open`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L64) — Opens an entry by name in the zip archive.
- [`archive\zip_entry_openbyindex`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L65) — Opens a new entry by index in the zip archive.
- [`archive\zip_entry_opencasesensitive`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L66) — Opens an entry by name in the zip archive.
- [`archive\zip_entry_read`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L67) — Extracts the current zip entry into output buffer.
- [`archive\zip_entry_size`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L68)
- [`archive\zip_entry_uncomp_size`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L69)
- [`archive\zip_entry_write`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L70) — Compresses an input buffer for the current zip entry.
- [`archive\zip_extract`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L71) — Extracts a zip archive file into directory.
- [`archive\zip_is64`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L72) — Determines if the archive has a zip64 end of central directory headers.
- [`archive\zip_offset`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L73)
- [`archive\zip_open`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L74) — Opens zip archive with compression level using the given mode.
- [`archive\zip_open_with_password`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L75) — Opens zip archive with a password for encryption/decryption using Traditional PKWARE Encryption.
- [`archive\zip_open_with_password_and_error`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L76) — Opens zip archive with a password, additionally returning an error code.
- [`archive\zip_openwitherror`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L77) — Opens zip archive with compression level using the given mode.
- [`archive\zip_stream_close`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L78) — Close zip archive releases resources.
- [`archive\zip_stream_copy`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L79) — Copy zip archive stream output buffer.
- [`archive\zip_stream_extract`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L80) — Extracts a zip archive stream into directory.
- [`archive\zip_stream_open`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L81) — Opens zip archive stream into memory.
- [`archive\zip_stream_open_with_password`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L82) — Opens zip archive stream into memory with a password.
- [`archive\zip_stream_openwitherror`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L83) — Opens zip archive stream into memory.
- [`archive\zip_strerror`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L84) — Looks up the error message string corresponding to an error number.

<a id="example-capi_f65ca532064869ff"></a>
### Example: `archive\zip_entry_size`

Read the uncompressed size of an in-memory ZIP entry containing abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_kuba_zip\capi_f65ca532064869ff(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `zip` | A live read-mode zip_t with the entry sample.txt open; its exact uncompressed bytes are ASCII abc. |

Conditions of this example:

- Build or load an in-memory ZIP fixture with sample.txt containing exactly three bytes; retain the archive and its backing buffer during the query.

The example check expects: `3`.

[Example and result check](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx)

<a id="example-capi_77ed8f2eca2347c3"></a>
### Example: `archive\mtar_read_header`

Read an all-zero TAR header block and distinguish normal end-of-archive from a data header.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_microtar\capi_77ed8f2eca2347c3(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_tar` | A valid mtar_t with position zero and synchronous in-memory read/seek callbacks over at least 512 zero bytes. |
| `arg_h` | An admitted writable mtar_header_t output object whose contents are ignored for MTAR_ENULLRECORD. |

Conditions of this example:

- The read callback supplies the entire requested header and returns MTAR_ESUCCESS; the seek callback accepts rewind to offset zero.
- The fixture owns both the memory-backed archive and output structure; no filesystem or network access is necessary.

The example check expects: `-7`.

[Example and result check](../../docs/core_catalog/bindings/systems_microtar.help.lmx)

<a id="example-capi_7663e78276659375"></a>
### Example: `archive\unzStringFileNameCompare`

Compare Report.xml and report.XML using explicit case-insensitive matching.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_xlsxio_minizip\capi_7663e78276659375(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_fileName1` | A readable NUL-terminated string Report.xml. |
| `arg_fileName2` | A readable NUL-terminated string report.XML. |
| `arg_iCaseSensitivity` | `2` — Explicit case-insensitive comparison mode; do not use platform-dependent mode zero. |

Conditions of this example:

- Both names are borrowed read-only. The helper does not open a ZIP archive.

The example check expects: `0`.

[Example and result check](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
