# Archive entries and files

Archive entries and files — the LZ4, LZMA SDK, microtar, miniz, MiniZip, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_kuba_zip.lm3) | Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | LZMA/LZMA2 coding, archive primitives and checksums. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_zlib.lm3) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_lz4.lm3) | Fast lossless block compression. |
| microtar | [Help](../../docs/core_catalog/bindings/systems_microtar.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_microtar.lm3) | A small TAR reader/writer with explicit read, write, seek and close callbacks. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_miniz.lm3) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/xlsxio_minizip.lm3) | Reading and writing ZIP archives and finding named entries. |

<a id="purpose-archives"></a>
## Archive entries and files

An archive contains named entries with sizes and data. Open the archive, then select an entry; close the entry before closing the archive. gzip streams and TAR archives have their own reading and completion operations.

### Opening entries and accessing their contents

- `archive\mtar_find`
- `archive\mtar_next`
- `archive\mtar_read_data`
- `archive\mtar_read_header`
- `archive\mtar_write_data`
- `archive\mtar_write_dir_header`
- `archive\mtar_write_file_header`
- `archive\mtar_write_header`
- `archive\mz_zip_reader_extract_file_iter_new`
- `archive\mz_zip_reader_extract_file_to_callback`
- `archive\mz_zip_reader_extract_file_to_cfile`
- `archive\mz_zip_reader_extract_file_to_file`
- `archive\mz_zip_reader_extract_file_to_heap`
- `archive\mz_zip_reader_extract_file_to_mem`
- `archive\mz_zip_reader_extract_file_to_mem_no_alloc`
- `archive\mz_zip_reader_extract_iter_free`
- `archive\mz_zip_reader_extract_iter_new`
- `archive\mz_zip_reader_extract_iter_read`
- `archive\mz_zip_reader_extract_to_callback`
- `archive\mz_zip_reader_extract_to_cfile`
- `archive\mz_zip_reader_extract_to_file`
- `archive\mz_zip_reader_extract_to_heap`
- `archive\mz_zip_reader_extract_to_mem`
- `archive\mz_zip_reader_extract_to_mem_no_alloc`
- `archive\mz_zip_writer_add_cfile`
- `archive\mz_zip_writer_add_file`
- `archive\mz_zip_writer_add_from_zip_reader`
- `archive\mz_zip_writer_add_mem`
- `archive\mz_zip_writer_add_mem_ex`
- `archive\mz_zip_writer_add_mem_ex_v2`
- `archive\mz_zip_writer_add_read_buf_callback`
- `archive\unzCloseCurrentFile`
- `archive\unzOpenCurrentFile`
- `archive\unzOpenCurrentFile2`
- `archive\unzOpenCurrentFile3`
- `archive\unzOpenCurrentFilePassword`
- `archive\unzReadCurrentFile`
- `archive\zipOpenNewFileInZip`
- `archive\zipOpenNewFileInZip2`
- `archive\zipOpenNewFileInZip2_64`
- `archive\zipOpenNewFileInZip3`
- `archive\zipOpenNewFileInZip3_64`
- `archive\zipOpenNewFileInZip4`
- `archive\zipOpenNewFileInZip4_64`
- `archive\zipOpenNewFileInZip64`
- `archive\zip_entry_close` — Closes a zip entry, flushes buffer and releases resources.
- `archive\zip_entry_extract` — Extracts the current zip entry using a callback function (on_extract).
- `archive\zip_entry_fread` — Extracts the current zip entry into output file.
- `archive\zip_entry_fwrite` — Compresses a file for the current zip entry.
- `archive\zip_entry_noallocread` — Extracts the current zip entry into a memory buffer using no memory allocation.
- `archive\zip_entry_noallocreadwithoffset` — Extracts the part of the current zip entry into a memory buffer using no memory allocation for the buffer.
- `archive\zip_entry_open` — Opens an entry by name in the zip archive.
- `archive\zip_entry_openbyindex` — Opens a new entry by index in the zip archive.
- `archive\zip_entry_opencasesensitive` — Opens an entry by name in the zip archive.
- `archive\zip_entry_read` — Extracts the current zip entry into output buffer.
- `archive\zip_entry_write` — Compresses an input buffer for the current zip entry.

<a id="example-capi_77ed8f2eca2347c3"></a>
#### Example: `archive\mtar_read_header`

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

[LMX example](../../docs/core_catalog/bindings/systems_microtar.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/systems_microtar.help.lmx#L65)

### Entry names, sizes and lookup

- `archive\SzArEx_GetFileNameUtf16`
- `archive\SzArEx_GetFolderFullPackSize`
- `archive\SzArEx_GetFolderStreamPos`
- `archive\mz_zip_get_archive_file_start_offset`
- `archive\mz_zip_reader_file_stat`
- `archive\mz_zip_reader_get_filename`
- `archive\mz_zip_reader_get_num_files`
- `archive\mz_zip_reader_is_file_a_directory`
- `archive\mz_zip_reader_is_file_encrypted`
- `archive\mz_zip_reader_is_file_supported`
- `archive\mz_zip_validate_archive`
- `archive\mz_zip_validate_file`
- `archive\mz_zip_validate_file_archive`
- `archive\mz_zip_validate_mem_archive`
- `archive\unzGetCurrentFileInfo`
- `archive\unzGetCurrentFileInfo64`
- `archive\unzGetFilePos`
- `archive\unzGetFilePos64`
- `archive\unzGetGlobalInfo`
- `archive\unzGetGlobalInfo64`
- `archive\unzGetOffset`
- `archive\unzGetOffset64`
- `archive\unzGoToFilePos`
- `archive\unzGoToFilePos64`
- `archive\unzGoToFirstFile`
- `archive\unzGoToNextFile`
- `archive\unzLocateFile`
- `archive\unzSetOffset`
- `archive\unzSetOffset64`
- `archive\unzStringFileNameCompare`
- `archive\zip_entry_comp_size`
- `archive\zip_entry_dir_offset`
- `archive\zip_entry_header_offset`
- `archive\zip_entry_index`
- `archive\zip_entry_isdir` — Determines if the current zip entry is a directory entry.
- `archive\zip_entry_issymlink` — Determines if the current zip entry is a symlink.
- `archive\zip_entry_name`
- `archive\zip_entry_size`
- `archive\zip_entry_uncomp_size`
- `archive\zip_offset`

<a id="example-capi_7663e78276659375"></a>
#### Example: `archive\unzStringFileNameCompare`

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

[LMX example](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx#L51) · [LMX test](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx#L68)

<a id="example-capi_f65ca532064869ff"></a>
#### Example: `archive\zip_entry_size`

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

[LMX example](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx#L61)

### Archive state and diagnostics

- `archive\gzerror`
- `archive\mtar_strerror`
- `archive\mz_zip_clear_last_error`
- `archive\mz_zip_get_archive_size`
- `archive\mz_zip_get_central_dir_size`
- `archive\mz_zip_get_cfile`
- `archive\mz_zip_get_error_string`
- `archive\mz_zip_get_last_error`
- `archive\mz_zip_get_mode`
- `archive\mz_zip_get_type`
- `archive\mz_zip_is_zip64`
- `archive\mz_zip_peek_last_error`
- `archive\mz_zip_set_last_error`
- `archive\unzGetCurrentFileZStreamPos64`
- `archive\unzGetGlobalComment`
- `archive\unzGetLocalExtrafield`
- `archive\unzeof`
- `archive\unztell`
- `archive\unztell64`
- `archive\zip_cstream_openwitherror` — Opens zip archive from existing FILE stream with compression level using the given mode.
- `archive\zip_entries_total`
- `archive\zip_is64` — Determines if the archive has a zip64 end of central directory headers.
- `archive\zip_open_with_password_and_error` — Opens zip archive with a password, additionally returning an error code.
- `archive\zip_openwitherror` — Opens zip archive with compression level using the given mode.
- `archive\zip_stream_openwitherror` — Opens zip archive stream into memory.
- `archive\zip_strerror` — Looks up the error message string corresponding to an error number.

### Extracting and modifying entries

- `archive\SzArEx_Extract` — SzArEx_Extract extracts file from archive
- `archive\mz_zip_add_mem_to_archive_file_in_place`
- `archive\mz_zip_add_mem_to_archive_file_in_place_v2`
- `archive\mz_zip_extract_archive_file_to_heap`
- `archive\mz_zip_extract_archive_file_to_heap_v2`
- `archive\zip_entries_delete` — Deletes zip archive entries.
- `archive\zip_entries_deletebyindex` — Deletes zip archive entries.
- `archive\zip_extract` — Extracts a zip archive file into directory.
- `archive\zip_stream_extract` — Extracts a zip archive stream into directory.

### Opening and finalizing archives

- `archive\SzArEx_Free`
- `archive\SzArEx_Init`
- `archive\SzArEx_Open` — SzArEx_Open Errors: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL
- `archive\mtar_close`
- `archive\mtar_finalize`
- `archive\mtar_open`
- `archive\mtar_rewind`
- `archive\mtar_seek`
- `archive\mz_zip_end`
- `archive\mz_zip_read_archive_data`
- `archive\mz_zip_reader_end`
- `archive\mz_zip_reader_init`
- `archive\mz_zip_reader_init_cfile`
- `archive\mz_zip_reader_init_file`
- `archive\mz_zip_reader_init_file_v2`
- `archive\mz_zip_reader_init_mem`
- `archive\mz_zip_reader_locate_file`
- `archive\mz_zip_reader_locate_file_v2`
- `archive\mz_zip_writer_end`
- `archive\mz_zip_writer_finalize_archive`
- `archive\mz_zip_writer_finalize_heap_archive`
- `archive\mz_zip_writer_init`
- `archive\mz_zip_writer_init_cfile`
- `archive\mz_zip_writer_init_file`
- `archive\mz_zip_writer_init_file_v2`
- `archive\mz_zip_writer_init_from_reader`
- `archive\mz_zip_writer_init_from_reader_v2`
- `archive\mz_zip_writer_init_heap`
- `archive\mz_zip_writer_init_heap_v2`
- `archive\mz_zip_writer_init_v2`
- `archive\mz_zip_zero_struct`
- `archive\unzClose`
- `archive\unzOpen`
- `archive\unzOpen2`
- `archive\unzOpen2_64`
- `archive\unzOpen64`
- `archive\unzRepair`
- `archive\zip_close` — Closes the zip archive, releases resources - always finalize.
- `archive\zip_create` — Creates a new archive and puts files into a single zip archive.
- `archive\zip_cstream_close` — Closes the zip archive, releases resources - always finalize.
- `archive\zip_cstream_open` — Opens zip archive from existing FILE stream with compression level using the given mode.
- `archive\zip_open` — Opens zip archive with compression level using the given mode.
- `archive\zip_open_with_password` — Opens zip archive with a password for encryption/decryption using Traditional PKWARE Encryption.
- `archive\zip_stream_close` — Close zip archive releases resources.
- `archive\zip_stream_copy` — Copy zip archive stream output buffer.
- `archive\zip_stream_open` — Opens zip archive stream into memory.
- `archive\zip_stream_open_with_password` — Opens zip archive stream into memory with a password.

### Files and byte streams

- `archive\FileInStream_CreateVTable`
- `archive\FileOutStream_CreateVTable`
- `archive\FileSeqInStream_CreateVTable`
- `archive\File_Close`
- `archive\File_Construct`
- `archive\File_GetLength`
- `archive\File_Read`
- `archive\File_Seek`
- `archive\File_Write`
- `archive\InFile_Open`
- `archive\InFile_OpenW`
- `archive\LookInStream_LookRead`
- `archive\LookInStream_Read`
- `archive\LookInStream_Read2`
- `archive\LookInStream_SeekTo`
- `archive\OutFile_Open`
- `archive\OutFile_OpenW`
- `archive\SeqInStream_ReadByte`
- `archive\SeqInStream_ReadMax`
- `archive\gzclearerr` — Clear the error and end-of-file flags for file.
- `archive\gzclose` — Flush all pending output for file, if necessary, close file and deallocate the (de)compression state.
- `archive\gzclose_r`
- `archive\gzclose_w` — Same as gzclose(), but gzclose_r() is only for use when reading, and gzclose_w() is only for use when writing or appending.
- `archive\gzeof`
- `archive\gzflush`
- `archive\gzgetc` — Read and decompress one byte from file. gzgetc returns this byte or -1 in case of end of file or error.
- `archive\gzgetc_`
- `archive\gzopen`
- `archive\gzopen64`
- `archive\gzopen_w`
- `archive\gzprintf`
- `archive\gzputc` — Compress and write c, converted to an unsigned char, into file. gzputc returns the value that was written, or -1 in case of error.
- `archive\gzputs` — Compress and write the given null-terminated string s to file, excluding the terminating null character.
- `archive\gzread` — Read and decompress up to len uncompressed bytes from file into buf.
- `archive\gzseek`
- `archive\gzseek64`
- `archive\gztell`
- `archive\gztell64`
- `archive\gzwrite` — Compress and write the len uncompressed bytes at buf to file. gzwrite returns the number of uncompressed bytes written, or 0 in case of error or if len is 0.
- `archive\zipWriteInFileInZip`

### Buffers and repeated-sequence matching

- `archive\Bt3Zip_MatchFinder_GetMatches`
- `archive\Bt3Zip_MatchFinder_Skip`
- `archive\Buf_Create`
- `archive\Buf_Free`
- `archive\Buf_Init`
- `archive\DynBuf_Construct`
- `archive\DynBuf_Free`
- `archive\DynBuf_SeekToBeg`
- `archive\DynBuf_Write`
- `archive\Hc3Zip_MatchFinder_GetMatches`
- `archive\Hc3Zip_MatchFinder_Skip`
- `archive\LZ4F_read` — Read lz4file content to buffer. `lz4f` must use LZ4_readOpen to set first. `buf` read data buffer. `size` read data buffer size.
- `archive\LZ4F_readClose` — Close lz4file handle. `lz4f` must use LZ4_readOpen to set first.
- `archive\LZ4F_readOpen` — Opens an LZ4 file for reading.
- `archive\LZ4F_readOpen_advanced` — v1.11.0+ Same as LZ4F_readOpen(), with all allocations performed by @customMem : the handle, its buffers, and its decompression context, up to LZ4F_readClose().
- `archive\LZ4F_seek` — v1.11.0+ Moves the reading position within decoded data, like fseek(). @origin : SEEK_SET (from the beginning) or SEEK_CUR (from current position).
- `archive\LZ4F_tell`
- `archive\LZ4F_write` — Write buffer to lz4file. `lz4f` must use LZ4F_writeOpen to set first. `buf` write data buffer. `size` write data buffer size.
- `archive\LZ4F_writeClose` — Close lz4file handle. `lz4f` must use LZ4F_writeOpen to set first.
- `archive\LZ4F_writeOpen` — Opens an LZ4 file for writing.
- `archive\LZ4F_writeOpen_advanced` — v1.11.0+ Same as LZ4F_writeOpen(), with all allocations performed by @customMem : the handle, its buffer, and its compression context, up to LZ4F_writeClose().
- `archive\LookToRead2_CreateVTable`
- `archive\Ppmd7z_EncodeSymbols`
- `archive\Ppmd7z_Flush_RangeEnc`
- `archive\Ppmd7z_Init_RangeEnc`
- `archive\SecToLook_CreateVTable`
- `archive\SecToRead_CreateVTable`
- `archive\SzAlloc`
- `archive\SzAllocTemp`
- `archive\SzFree`
- `archive\SzFreeTemp`
- `archive\SzGetNextFolderItem`
- `archive\fill_fopen64_filefunc`
- `archive\fill_fopen_filefunc`
- `archive\fill_zlib_filefunc64_32_def_from_filefunc32`
- `archive\tdefl_create_comp_flags_from_zip_params`
- `archive\tdefl_write_image_to_png_file_in_memory`
- `archive\tdefl_write_image_to_png_file_in_memory_ex`
- `archive\zipAlreadyThere`
- `archive\zipClose`
- `archive\zipCloseFileInZip`
- `archive\zipCloseFileInZipRaw`
- `archive\zipCloseFileInZipRaw64`
- `archive\zipOpen`
- `archive\zipOpen2`
- `archive\zipOpen2_64`
- `archive\zipOpen3`
- `archive\zipOpen64`
- `archive\zipRemoveExtraInfoBlock`

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
