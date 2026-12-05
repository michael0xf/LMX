# Archive entries and files

Archive entries and files — the LZ4, LZMA SDK, microtar, miniz, MiniZip, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L242) | Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3111) | LZMA/LZMA2 coding, archive primitives and checksums. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12116) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L1010) | Fast lossless block compression. |
| microtar | [Help](../../docs/core_catalog/bindings/systems_microtar.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8110) | A small TAR reader/writer with explicit read, write, seek and close callbacks. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8374) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L10933) | Reading and writing ZIP archives and finding named entries. |

<a id="purpose-archives"></a>
## Archive entries and files

An archive contains named entries with sizes and data. Open the archive, then select an entry; close the entry before closing the archive. gzip streams and TAR archives have their own reading and completion operations.

### Opening entries and accessing their contents

| Arguments | Meaning and use |
| --- | --- |
| `pZip`, `file`, `zip`, `tar`, `pArchive_filename` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `filename`, `file_index`, `pArchive_name`, `pFilename`, `name`, `entryname`, `src_file_index` | A name or index selects an entry within the archive; the extracted file path is supplied separately. |
| `buf_size`, `pBuf`, `buf`, `size`, `bufsize`, `data`, `pvBuf`, `ptr` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `flags`, `method`, `level`, `raw`, `level_and_flags`, `password`, `zip64`, `windowBits` | Entry format and settings: compression method and level, flags, raw/ZIP64 mode and protection settings where supported by the operation. |
| `zipfi`, `h` | Entry or archive headers and metadata. Get operations receive result storage; text-buffer capacity bounds the written name or comment. |
| `comment`, `extrafield_local`, `size_extrafield_local`, `extrafield_global`, `size_extrafield_global`, `pComment`, `comment_size` | A ZIP comment and extra fields. Each field is supplied with its own length. |
| `pCallback`, `pOpaque`, `read_callback`, `callback_opaque`, `on_extract`, `arg` | A read or extraction callback and the data passed back to that callback by the archive API. |

- [`archive\mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L8242)
- [`archive\mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L8186)
- [`archive\mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L8153)
- [`archive\mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L8214)
- [`archive\mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L8129)
- [`archive\mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L8230)
- [`archive\mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L8141)
- [`archive\mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L8219)
- [`archive\mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9026)
- [`archive\mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L8776)
- [`archive\mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L8579)
- [`archive\mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L8566)
- [`archive\mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8592)
- [`archive\mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L8744)
- [`archive\mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L8761)
- [`archive\mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L9643)
- [`archive\mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L9381)
- [`archive\mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L8959)
- [`archive\mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L9258)
- [`archive\mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9329)
- [`archive\mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L9342)
- [`archive\mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L9368)
- [`archive\mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L9315)
- [`archive\mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L9300)
- [`archive\mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L8798)
- [`archive\mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L8814)
- [`archive\mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L9048)
- [`archive\mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L8730)
- [`archive\mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L8850)
- [`archive\mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L8946)
- [`archive\mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L8906)
- [`archive\unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11435)
- [`archive\unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L11465)
- [`archive\unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L11293)
- [`archive\unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L11076)
- [`archive\unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L11006)
- [`archive\unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L10946)
- [`archive\zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11266)
- [`archive\zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L11097)
- [`archive\zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L11166)
- [`archive\zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L11061)
- [`archive\zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L11144)
- [`archive\zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L11194)
- [`archive\zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L11223)
- [`archive\zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L11117)
- [`archive\zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L513) — Closes a zip entry, flushes buffer and releases resources.
- [`archive\zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L341) — Extracts the current zip entry using a callback function (on_extract).
- [`archive\zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L617) — Extracts the current zip entry into output file.
- [`archive\zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L622) — Compresses a file for the current zip entry.
- [`archive\zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L398) — Extracts the current zip entry into a memory buffer using no memory allocation.
- [`archive\zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L487) — Extracts the part of the current zip entry into a memory buffer using no memory allocation for the buffer.
- [`archive\zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L601) — Opens an entry by name in the zip archive.
- [`archive\zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L415) — Opens a new entry by index in the zip archive.
- [`archive\zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L606) — Opens an entry by name in the zip archive.
- [`archive\zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L585) — Extracts the current zip entry into output buffer.
- [`archive\zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L403) — Compresses an input buffer for the current zip entry.

<a id="example-capi_77ed8f2eca2347c3"></a>
#### Example: `archive\mtar_read_header`

Read an all-zero TAR header block and distinguish normal end-of-archive from a data header.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: archive\microtar\prepared\mtar_read_header(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/systems_microtar.help.lmx#L50) · [LMX test](../../docs/core_catalog/bindings/systems_microtar.help.lmx#L66)

### Entry names, sizes and lookup

| Arguments | Meaning and use |
| --- | --- |
| `file`, `zip`, `pZip` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `file_index`, `pFilename`, `fileIndex` | A name or index selects an entry within the archive; the extracted file path is supplied separately. |
| `pMem`, `size` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `szFileName`, `pfile_info`, `pglobal_info`, `fileNameBufferSize`, `szComment`, `commentBufferSize`, `pStat` | Entry or archive headers and metadata. Get operations receive result storage; text-buffer capacity bounds the written name or comment. |
| `file_pos`, `pos`, `folderIndex`, `offset`, `indexInFolder` | A saved position or index in the archive structure, used to revisit an entry or locate its contents. |

- [`archive\SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L4366)
- [`archive\SzArEx_GetFolderFullPackSize`](../../docs/core_catalog/bindings/archive.lm2#L3966)
- [`archive\SzArEx_GetFolderStreamPos`](../../docs/core_catalog/bindings/archive.lm2#L3912)
- [`archive\mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L9663)
- [`archive\mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L9283)
- [`archive\mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L9355)
- [`archive\mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L9713)
- [`archive\mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L9222)
- [`archive\mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L9227)
- [`archive\mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L9232)
- [`archive\mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L9243)
- [`archive\mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L9386)
- [`archive\mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L9271)
- [`archive\mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L9210)
- [`archive\unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L11241)
- [`archive\unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11246)
- [`archive\unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L10958)
- [`archive\unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L10963)
- [`archive\unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L11017)
- [`archive\unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L11022)
- [`archive\unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11445)
- [`archive\unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L11450)
- [`archive\unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L10968)
- [`archive\unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L10973)
- [`archive\unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L11455)
- [`archive\unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L11460)
- [`archive\unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L11035)
- [`archive\unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L11496)
- [`archive\unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L11501)
- [`archive\unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L11394)
- [`archive\zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L518)
- [`archive\zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L528)
- [`archive\zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L533)
- [`archive\zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L538)
- [`archive\zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L543) — Determines if the current zip entry is a directory entry.
- [`archive\zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L548) — Determines if the current zip entry is a symlink.
- [`archive\zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L553)
- [`archive\zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L558)
- [`archive\zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L563)
- [`archive\zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L633)

<a id="example-capi_7663e78276659375"></a>
#### Example: `archive\unzStringFileNameCompare`

Compare Report.xml and report.XML using explicit case-insensitive matching.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: archive\minizip\prepared\unzStringFileNameCompare(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx#L69)

<a id="example-capi_f65ca532064869ff"></a>
#### Example: `archive\zip_entry_size`

Read the uncompressed size of an in-memory ZIP entry containing abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: archive\kuba_zip\prepared\zip_entry_size(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `zip` | A live read-mode zip_t with the entry sample.txt open; its exact uncompressed bytes are ASCII abc. |

Conditions of this example:

- Build or load an in-memory ZIP fixture with sample.txt containing exactly three bytes; retain the archive and its backing buffer during the query.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx#L62)

### Archive state and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `pZip`, `file`, `zip`, `zipname` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `buf`, `size`, `len` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `errnum`, `err`, `mz_err`, `err_num` | An error code used to obtain text or clear state. In gzerror, errnum receives the stream’s last error code. |
| `szComment`, `uSizeBuf`, `buf`, `len` | Storage for a comment or extra field and the permitted write length. |
| `level`, `mode`, `stream`, `zipname`, `password`, `size` | ZIP-stream settings: source, open mode, compression level and password; size specifies the length of an in-memory source. |

- [`archive\gzerror`](../../docs/core_catalog/bindings/archive.lm2#L12392)
- [`archive\mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L8116)
- [`archive\mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9653)
- [`archive\mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L9668)
- [`archive\mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L9673)
- [`archive\mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9678)
- [`archive\mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L9503)
- [`archive\mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9683)
- [`archive\mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L9688)
- [`archive\mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L9693)
- [`archive\mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L9698)
- [`archive\mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L9703)
- [`archive\mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L8552)
- [`archive\unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L11440)
- [`archive\unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L11279)
- [`archive\unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L10941)
- [`archive\unzeof`](../../docs/core_catalog/bindings/archive.lm2#L11470)
- [`archive\unztell`](../../docs/core_catalog/bindings/archive.lm2#L11475)
- [`archive\unztell64`](../../docs/core_catalog/bindings/archive.lm2#L11480)
- [`archive\zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L287) — Opens zip archive from existing FILE stream with compression level using the given mode.
- [`archive\zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L508)
- [`archive\zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L568) — Determines if the archive has a zip64 end of central directory headers.
- [`archive\zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L328) — Opens zip archive with a password, additionally returning an error code.
- [`archive\zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L300) — Opens zip archive with compression level using the given mode.
- [`archive\zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L444) — Opens zip archive stream into memory.
- [`archive\zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L248) — Looks up the error message string corresponding to an error number.

### Extracting and modifying entries

| Arguments | Meaning and use |
| --- | --- |
| `pZip_filename`, `zip`, `db`, `inStream`, `zipname` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `pArchive_name`, `fileIndex` | A name or index selects an entry within the archive; the extracted file path is supplied separately. |
| `pBuf`, `buf_size`, `len`, `size` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `pComment`, `comment_size` | A ZIP comment and extra fields. Each field is supplied with its own length. |
| `arg`, `on_extract`, `on_extract_entry` | A read or extraction callback and the data passed back to that callback by the archive API. |
| `outBuffer`, `outBufferSize`, `offset`, `outSizeProcessed`, `blockIndex` | In SzArEx_Extract, the buffer and its size retain the decompressed block; offset and outSizeProcessed identify the requested file within it. blockIndex allows that block to be reused. |
| `entries`, `len`, `dir` | Entries to delete and their count, or an extraction destination directory and filename. |

- [`archive\SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L3722) — SzArEx_Extract extracts file from archive
- [`archive\mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L8867)
- [`archive\mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L8665)
- [`archive\mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8618)
- [`archive\mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L8883)
- [`archive\zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L354) — Deletes zip archive entries.
- [`archive\zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L359) — Deletes zip archive entries.
- [`archive\zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L385) — Extracts a zip archive file into directory.
- [`archive\zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L473) — Extracts a zip archive stream into directory.

### Opening and finalizing archives

| Arguments | Meaning and use |
| --- | --- |
| `pZip`, `tar`, `zip`, `zipname`, `file`, `inStream` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `size`, `buf`, `pBuf`, `pMem`, `bufsize`, `len` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `flags`, `level`, `password` | Entry format and settings: compression method and level, flags, raw/ZIP64 mode and protection settings where supported by the operation. |
| `pFilename`, `path`, `size`, `stream`, `pName`, `pFile`, `archive_size`, `existing_size` | An archive source or destination: a path, an open file or an in-memory region with its length. |
| `size_to_reserve_at_beginning`, `initial_allocation_size`, `file_start_ofs`, `file_ofs`, `ppBuf`, `pSize` | Allocation reserves and offsets control archive placement. When finalizing a heap archive, ppBuf and pSize receive its buffer and size. |
| `p`, `pzlib_filefunc_def`, `alloc`, `allocMain`, `allocTemp` | Archive API state and its allocators or file callbacks. Cleanup uses the same set of functions as creation. |

- [`archive\SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L3583)
- [`archive\SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L5229)
- [`archive\SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L3751) — SzArEx_Open Errors: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL
- [`archive\mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L8176)
- [`archive\mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L8181)
- [`archive\mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L8203)
- [`archive\mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L8191)
- [`archive\mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L8165)
- [`archive\mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L9658)
- [`archive\mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L9412)
- [`archive\mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L9708)
- [`archive\mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L9437)
- [`archive\mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9090)
- [`archive\mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9031)
- [`archive\mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9063)
- [`archive\mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L9001)
- [`archive\mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L8605)
- [`archive\mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L8695)
- [`archive\mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L9718)
- [`archive\mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L9723)
- [`archive\mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L9751)
- [`archive\mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L9398)
- [`archive\mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L9014)
- [`archive\mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L9076)
- [`archive\mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L9103)
- [`archive\mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L9739)
- [`archive\mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L9036)
- [`archive\mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L9182)
- [`archive\mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L9196)
- [`archive\mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L9425)
- [`archive\mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L9728)
- [`archive\unzClose`](../../docs/core_catalog/bindings/archive.lm2#L11430)
- [`archive\unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L11554)
- [`archive\unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L11570)
- [`archive\unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L11575)
- [`archive\unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L11559)
- [`archive\unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L11533)
- [`archive\zip_close`](../../docs/core_catalog/bindings/archive.lm2#L498) — Closes the zip archive, releases resources - always finalize.
- [`archive\zip_create`](../../docs/core_catalog/bindings/archive.lm2#L371) — Creates a new archive and puts files into a single zip archive.
- [`archive\zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L503) — Closes the zip archive, releases resources - always finalize.
- [`archive\zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L261) — Opens zip archive from existing FILE stream with compression level using the given mode.
- [`archive\zip_open`](../../docs/core_catalog/bindings/archive.lm2#L273) — Opens zip archive with compression level using the given mode.
- [`archive\zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L313) — Opens zip archive with a password for encryption/decryption using Traditional PKWARE Encryption.
- [`archive\zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L573) — Close zip archive releases resources.
- [`archive\zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L590) — Copy zip archive stream output buffer.
- [`archive\zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L429) — Opens zip archive stream into memory.
- [`archive\zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L458) — Opens zip archive stream into memory with a password.

### Files and byte streams

| Arguments | Meaning and use |
| --- | --- |
| `file` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `buf`, `size`, `len`, `data` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `file`, `p`, `stream` | File, stream or match-finder state. Pass the object prepared by the matching open/init operation and retain it between successive operations. |
| `name`, `path`, `mode`, `pos`, `origin`, `offset`, `processedSize`, `flush` | The name and open mode select a file; position and origin specify a seek. processedSize reports transferred bytes, while flush controls buffered-write completion. |

- [`archive\FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L4969)
- [`archive\FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L4974)
- [`archive\FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L4979)
- [`archive\File_Close`](../../docs/core_catalog/bindings/archive.lm2#L4984)
- [`archive\File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L4989)
- [`archive\File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L5434)
- [`archive\File_Read`](../../docs/core_catalog/bindings/archive.lm2#L5364)
- [`archive\File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L3991)
- [`archive\File_Write`](../../docs/core_catalog/bindings/archive.lm2#L5369)
- [`archive\InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5445)
- [`archive\InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5450)
- [`archive\LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L3308)
- [`archive\LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L3338)
- [`archive\LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L3364)
- [`archive\LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L4760)
- [`archive\OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L5455)
- [`archive\OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L5460)
- [`archive\SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L3219)
- [`archive\SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L3296)
- [`archive\gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L12803) — Clear the error and end-of-file flags for file.
- [`archive\gzclose`](../../docs/core_catalog/bindings/archive.lm2#L12808) — Flush all pending output for file, if necessary, close file and deallocate the (de)compression state.
- [`archive\gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L12813)
- [`archive\gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L12818) — Same as gzclose(), but gzclose_r() is only for use when reading, and gzclose_w() is only for use when writing or appending.
- [`archive\gzeof`](../../docs/core_catalog/bindings/archive.lm2#L12828)
- [`archive\gzflush`](../../docs/core_catalog/bindings/archive.lm2#L12185)
- [`archive\gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L12833) — Read and decompress one byte from file. gzgetc returns this byte or -1 in case of end of file or error.
- [`archive\gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L12838)
- [`archive\gzopen`](../../docs/core_catalog/bindings/archive.lm2#L12932)
- [`archive\gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L12937)
- [`archive\gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L12966)
- [`archive\gzprintf`](../../docs/core_catalog/bindings/archive.lm2#L12427)
- [`archive\gzputc`](../../docs/core_catalog/bindings/archive.lm2#L12174) — Compress and write c, converted to an unsigned char, into file. gzputc returns the value that was written, or -1 in case of error.
- [`archive\gzputs`](../../docs/core_catalog/bindings/archive.lm2#L12403) — Compress and write the given null-terminated string s to file, excluding the terminating null character.
- [`archive\gzread`](../../docs/core_catalog/bindings/archive.lm2#L12375) — Read and decompress up to len uncompressed bytes from file into buf.
- [`archive\gzseek`](../../docs/core_catalog/bindings/archive.lm2#L12357)
- [`archive\gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L12362)
- [`archive\gztell`](../../docs/core_catalog/bindings/archive.lm2#L12739)
- [`archive\gztell64`](../../docs/core_catalog/bindings/archive.lm2#L12744)
- [`archive\gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L12380) — Compress and write the len uncompressed bytes at buf to file. gzwrite returns the number of uncompressed bytes written, or 0 in case of error or if len is 0.
- [`archive\zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11306)

### Buffers and repeated-sequence matching

| Arguments | Meaning and use |
| --- | --- |
| `file` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `size`, `buf` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `p`, `lz4fRead`, `file`, `fp`, `lz4fWrite` | File, stream or match-finder state. Pass the object prepared by the matching open/init operation and retain it between successive operations. |
| `distances`, `num`, `lim`, `lookahead`, `offset`, `origin` | For a match finder, distances receives match lengths and distances, and num specifies positions to skip. In seek operations, offset and origin specify the stream position. |
| `pImage`, `w`, `h`, `num_chans`, `pLen_out`, `flip` | The PNG helper takes pixels, width, height, channel count and row direction; pLen_out receives the encoded image length. |

- [`archive\Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5396)
- [`archive\Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L3631)
- [`archive\Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L4353)
- [`archive\Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L3548)
- [`archive\Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L4929)
- [`archive\DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L4939)
- [`archive\DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L3553)
- [`archive\DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L4944)
- [`archive\DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L4241)
- [`archive\Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L5401)
- [`archive\Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L3636)
- [`archive\LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L1509) — Read lz4file content to buffer. `lz4f` must use LZ4_readOpen to set first. `buf` read data buffer. `size` read data buffer size.
- [`archive\LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L1986) — Close lz4file handle. `lz4f` must use LZ4_readOpen to set first.
- [`archive\LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L2002) — Opens an LZ4 file for reading.
- [`archive\LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1296) — v1.11.0+ Same as LZ4F_readOpen(), with all allocations performed by @customMem : the handle, its buffers, and its decompression context, up to LZ4F_readClose().
- [`archive\LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L1087) — v1.11.0+ Moves the reading position within decoded data, like fseek(). @origin : SEEK_SET (from the beginning) or SEEK_CUR (from current position).
- [`archive\LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L1991)
- [`archive\LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L1521) — Write buffer to lz4file. `lz4f` must use LZ4F_writeOpen to set first. `buf` write data buffer. `size` write data buffer size.
- [`archive\LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L2012) — Close lz4file handle. `lz4f` must use LZ4F_writeOpen to set first.
- [`archive\LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L2024) — Opens an LZ4 file for writing.
- [`archive\LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1366) — v1.11.0+ Same as LZ4F_writeOpen(), with all allocations performed by @customMem : the handle, its buffer, and its compression context, up to LZ4F_writeClose().
- [`archive\LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L3442)
- [`archive\Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L5352)
- [`archive\Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L5179)
- [`archive\Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L5184)
- [`archive\SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5194)
- [`archive\SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L5199)
- [`archive\SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L3376)
- [`archive\SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L3381)
- [`archive\SzFree`](../../docs/core_catalog/bindings/archive.lm2#L3182)
- [`archive\SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L3187)
- [`archive\SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L4840)
- [`archive\fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11585)
- [`archive\fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L11590)
- [`archive\fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L11544)
- [`archive\tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L8397)
- [`archive\tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L8509)
- [`archive\tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L8526)
- [`archive\zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L10995)
- [`archive\zipClose`](../../docs/core_catalog/bindings/archive.lm2#L10984)
- [`archive\zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L11485)
- [`archive\zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L11513)
- [`archive\zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L11518)
- [`archive\zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L11318)
- [`archive\zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L11350)
- [`archive\zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L11355)
- [`archive\zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L11337)
- [`archive\zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L11323)
- [`archive\zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L11419)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
