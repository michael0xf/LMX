# Archive entries and files

Archive entries and files — the LZ4, LZMA SDK, microtar, miniz, MiniZip, zip and zlib libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| zip | [Help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L269) | Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3441) | LZMA/LZMA2 coding, archive primitives and checksums. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13469) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L1123) | Fast lossless block compression. |
| microtar | [Help](../../docs/core_catalog/bindings/systems_microtar.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L9047) | A small TAR reader/writer with explicit read, write, seek and close callbacks. |
| miniz | [Help](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L9339) | Deflate, zlib-compatible compression and ZIP support include standalone checksums. |
| MiniZip | [Help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12166) | Reading and writing ZIP archives and finding named entries. |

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

- [`archive\mtar_find`](../../docs/core_catalog/bindings/archive.lm2#L19637)
- [`archive\mtar_next`](../../docs/core_catalog/bindings/archive.lm2#L19638)
- [`archive\mtar_read_data`](../../docs/core_catalog/bindings/archive.lm2#L19640)
- [`archive\mtar_read_header`](../../docs/core_catalog/bindings/archive.lm2#L19641)
- [`archive\mtar_write_data`](../../docs/core_catalog/bindings/archive.lm2#L19645)
- [`archive\mtar_write_dir_header`](../../docs/core_catalog/bindings/archive.lm2#L19646)
- [`archive\mtar_write_file_header`](../../docs/core_catalog/bindings/archive.lm2#L19647)
- [`archive\mtar_write_header`](../../docs/core_catalog/bindings/archive.lm2#L19648)
- [`archive\mz_zip_reader_extract_file_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L19688)
- [`archive\mz_zip_reader_extract_file_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L19689)
- [`archive\mz_zip_reader_extract_file_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L19690)
- [`archive\mz_zip_reader_extract_file_to_file`](../../docs/core_catalog/bindings/archive.lm2#L19691)
- [`archive\mz_zip_reader_extract_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L19692)
- [`archive\mz_zip_reader_extract_file_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L19693)
- [`archive\mz_zip_reader_extract_file_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L19694)
- [`archive\mz_zip_reader_extract_iter_free`](../../docs/core_catalog/bindings/archive.lm2#L19695)
- [`archive\mz_zip_reader_extract_iter_new`](../../docs/core_catalog/bindings/archive.lm2#L19696)
- [`archive\mz_zip_reader_extract_iter_read`](../../docs/core_catalog/bindings/archive.lm2#L19697)
- [`archive\mz_zip_reader_extract_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L19698)
- [`archive\mz_zip_reader_extract_to_cfile`](../../docs/core_catalog/bindings/archive.lm2#L19699)
- [`archive\mz_zip_reader_extract_to_file`](../../docs/core_catalog/bindings/archive.lm2#L19700)
- [`archive\mz_zip_reader_extract_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L19701)
- [`archive\mz_zip_reader_extract_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L19702)
- [`archive\mz_zip_reader_extract_to_mem_no_alloc`](../../docs/core_catalog/bindings/archive.lm2#L19703)
- [`archive\mz_zip_writer_add_cfile`](../../docs/core_catalog/bindings/archive.lm2#L19722)
- [`archive\mz_zip_writer_add_file`](../../docs/core_catalog/bindings/archive.lm2#L19723)
- [`archive\mz_zip_writer_add_from_zip_reader`](../../docs/core_catalog/bindings/archive.lm2#L19724)
- [`archive\mz_zip_writer_add_mem`](../../docs/core_catalog/bindings/archive.lm2#L19725)
- [`archive\mz_zip_writer_add_mem_ex`](../../docs/core_catalog/bindings/archive.lm2#L19726)
- [`archive\mz_zip_writer_add_mem_ex_v2`](../../docs/core_catalog/bindings/archive.lm2#L19727)
- [`archive\mz_zip_writer_add_read_buf_callback`](../../docs/core_catalog/bindings/archive.lm2#L19728)
- [`archive\unzCloseCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L19790)
- [`archive\unzOpenCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L19811)
- [`archive\unzOpenCurrentFile2`](../../docs/core_catalog/bindings/archive.lm2#L19812)
- [`archive\unzOpenCurrentFile3`](../../docs/core_catalog/bindings/archive.lm2#L19813)
- [`archive\unzOpenCurrentFilePassword`](../../docs/core_catalog/bindings/archive.lm2#L19814)
- [`archive\unzReadCurrentFile`](../../docs/core_catalog/bindings/archive.lm2#L19815)
- [`archive\zipOpenNewFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L19864)
- [`archive\zipOpenNewFileInZip2`](../../docs/core_catalog/bindings/archive.lm2#L19865)
- [`archive\zipOpenNewFileInZip2_64`](../../docs/core_catalog/bindings/archive.lm2#L19866)
- [`archive\zipOpenNewFileInZip3`](../../docs/core_catalog/bindings/archive.lm2#L19867)
- [`archive\zipOpenNewFileInZip3_64`](../../docs/core_catalog/bindings/archive.lm2#L19868)
- [`archive\zipOpenNewFileInZip4`](../../docs/core_catalog/bindings/archive.lm2#L19869)
- [`archive\zipOpenNewFileInZip4_64`](../../docs/core_catalog/bindings/archive.lm2#L19870)
- [`archive\zipOpenNewFileInZip64`](../../docs/core_catalog/bindings/archive.lm2#L19871)
- [`archive\zip_entry_close`](../../docs/core_catalog/bindings/archive.lm2#L19882) — Closes a zip entry, flushes buffer and releases resources.
- [`archive\zip_entry_extract`](../../docs/core_catalog/bindings/archive.lm2#L19886) — Extracts the current zip entry using a callback function (on_extract).
- [`archive\zip_entry_fread`](../../docs/core_catalog/bindings/archive.lm2#L19887) — Extracts the current zip entry into output file.
- [`archive\zip_entry_fwrite`](../../docs/core_catalog/bindings/archive.lm2#L19888) — Compresses a file for the current zip entry.
- [`archive\zip_entry_noallocread`](../../docs/core_catalog/bindings/archive.lm2#L19894) — Extracts the current zip entry into a memory buffer using no memory allocation.
- [`archive\zip_entry_noallocreadwithoffset`](../../docs/core_catalog/bindings/archive.lm2#L19895) — Extracts the part of the current zip entry into a memory buffer using no memory allocation for the buffer.
- [`archive\zip_entry_open`](../../docs/core_catalog/bindings/archive.lm2#L19896) — Opens an entry by name in the zip archive.
- [`archive\zip_entry_openbyindex`](../../docs/core_catalog/bindings/archive.lm2#L19897) — Opens a new entry by index in the zip archive.
- [`archive\zip_entry_opencasesensitive`](../../docs/core_catalog/bindings/archive.lm2#L19898) — Opens an entry by name in the zip archive.
- [`archive\zip_entry_read`](../../docs/core_catalog/bindings/archive.lm2#L19899) — Extracts the current zip entry into output buffer.
- [`archive\zip_entry_write`](../../docs/core_catalog/bindings/archive.lm2#L19902) — Compresses an input buffer for the current zip entry.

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

- [`archive\SzArEx_GetFileNameUtf16`](../../docs/core_catalog/bindings/archive.lm2#L19274)
- [`archive\SzArEx_GetFolderFullPackSize`](../../docs/core_catalog/bindings/archive.lm2#L19275)
- [`archive\SzArEx_GetFolderStreamPos`](../../docs/core_catalog/bindings/archive.lm2#L19276)
- [`archive\mz_zip_get_archive_file_start_offset`](../../docs/core_catalog/bindings/archive.lm2#L19676)
- [`archive\mz_zip_reader_file_stat`](../../docs/core_catalog/bindings/archive.lm2#L19704)
- [`archive\mz_zip_reader_get_filename`](../../docs/core_catalog/bindings/archive.lm2#L19705)
- [`archive\mz_zip_reader_get_num_files`](../../docs/core_catalog/bindings/archive.lm2#L19706)
- [`archive\mz_zip_reader_is_file_a_directory`](../../docs/core_catalog/bindings/archive.lm2#L19712)
- [`archive\mz_zip_reader_is_file_encrypted`](../../docs/core_catalog/bindings/archive.lm2#L19713)
- [`archive\mz_zip_reader_is_file_supported`](../../docs/core_catalog/bindings/archive.lm2#L19714)
- [`archive\mz_zip_validate_archive`](../../docs/core_catalog/bindings/archive.lm2#L19718)
- [`archive\mz_zip_validate_file`](../../docs/core_catalog/bindings/archive.lm2#L19719)
- [`archive\mz_zip_validate_file_archive`](../../docs/core_catalog/bindings/archive.lm2#L19720)
- [`archive\mz_zip_validate_mem_archive`](../../docs/core_catalog/bindings/archive.lm2#L19721)
- [`archive\unzGetCurrentFileInfo`](../../docs/core_catalog/bindings/archive.lm2#L19791)
- [`archive\unzGetCurrentFileInfo64`](../../docs/core_catalog/bindings/archive.lm2#L19792)
- [`archive\unzGetFilePos`](../../docs/core_catalog/bindings/archive.lm2#L19794)
- [`archive\unzGetFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L19795)
- [`archive\unzGetGlobalInfo`](../../docs/core_catalog/bindings/archive.lm2#L19797)
- [`archive\unzGetGlobalInfo64`](../../docs/core_catalog/bindings/archive.lm2#L19798)
- [`archive\unzGetOffset`](../../docs/core_catalog/bindings/archive.lm2#L19800)
- [`archive\unzGetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L19801)
- [`archive\unzGoToFilePos`](../../docs/core_catalog/bindings/archive.lm2#L19802)
- [`archive\unzGoToFilePos64`](../../docs/core_catalog/bindings/archive.lm2#L19803)
- [`archive\unzGoToFirstFile`](../../docs/core_catalog/bindings/archive.lm2#L19804)
- [`archive\unzGoToNextFile`](../../docs/core_catalog/bindings/archive.lm2#L19805)
- [`archive\unzLocateFile`](../../docs/core_catalog/bindings/archive.lm2#L19806)
- [`archive\unzSetOffset`](../../docs/core_catalog/bindings/archive.lm2#L19817)
- [`archive\unzSetOffset64`](../../docs/core_catalog/bindings/archive.lm2#L19818)
- [`archive\unzStringFileNameCompare`](../../docs/core_catalog/bindings/archive.lm2#L19819)
- [`archive\zip_entry_comp_size`](../../docs/core_catalog/bindings/archive.lm2#L19883)
- [`archive\zip_entry_dir_offset`](../../docs/core_catalog/bindings/archive.lm2#L19885)
- [`archive\zip_entry_header_offset`](../../docs/core_catalog/bindings/archive.lm2#L19889)
- [`archive\zip_entry_index`](../../docs/core_catalog/bindings/archive.lm2#L19890)
- [`archive\zip_entry_isdir`](../../docs/core_catalog/bindings/archive.lm2#L19891) — Determines if the current zip entry is a directory entry.
- [`archive\zip_entry_issymlink`](../../docs/core_catalog/bindings/archive.lm2#L19892) — Determines if the current zip entry is a symlink.
- [`archive\zip_entry_name`](../../docs/core_catalog/bindings/archive.lm2#L19893)
- [`archive\zip_entry_size`](../../docs/core_catalog/bindings/archive.lm2#L19900)
- [`archive\zip_entry_uncomp_size`](../../docs/core_catalog/bindings/archive.lm2#L19901)
- [`archive\zip_offset`](../../docs/core_catalog/bindings/archive.lm2#L19905)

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

- [`archive\gzerror`](../../docs/core_catalog/bindings/archive.lm2#L19544)
- [`archive\mtar_strerror`](../../docs/core_catalog/bindings/archive.lm2#L19644)
- [`archive\mz_zip_clear_last_error`](../../docs/core_catalog/bindings/archive.lm2#L19672)
- [`archive\mz_zip_get_archive_size`](../../docs/core_catalog/bindings/archive.lm2#L19677)
- [`archive\mz_zip_get_central_dir_size`](../../docs/core_catalog/bindings/archive.lm2#L19678)
- [`archive\mz_zip_get_cfile`](../../docs/core_catalog/bindings/archive.lm2#L19679)
- [`archive\mz_zip_get_error_string`](../../docs/core_catalog/bindings/archive.lm2#L19680)
- [`archive\mz_zip_get_last_error`](../../docs/core_catalog/bindings/archive.lm2#L19681)
- [`archive\mz_zip_get_mode`](../../docs/core_catalog/bindings/archive.lm2#L19682)
- [`archive\mz_zip_get_type`](../../docs/core_catalog/bindings/archive.lm2#L19683)
- [`archive\mz_zip_is_zip64`](../../docs/core_catalog/bindings/archive.lm2#L19684)
- [`archive\mz_zip_peek_last_error`](../../docs/core_catalog/bindings/archive.lm2#L19685)
- [`archive\mz_zip_set_last_error`](../../docs/core_catalog/bindings/archive.lm2#L19717)
- [`archive\unzGetCurrentFileZStreamPos64`](../../docs/core_catalog/bindings/archive.lm2#L19793)
- [`archive\unzGetGlobalComment`](../../docs/core_catalog/bindings/archive.lm2#L19796)
- [`archive\unzGetLocalExtrafield`](../../docs/core_catalog/bindings/archive.lm2#L19799)
- [`archive\unzeof`](../../docs/core_catalog/bindings/archive.lm2#L19820)
- [`archive\unztell`](../../docs/core_catalog/bindings/archive.lm2#L19821)
- [`archive\unztell64`](../../docs/core_catalog/bindings/archive.lm2#L19822)
- [`archive\zip_cstream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L19878) — Opens zip archive from existing FILE stream with compression level using the given mode.
- [`archive\zip_entries_total`](../../docs/core_catalog/bindings/archive.lm2#L19881)
- [`archive\zip_is64`](../../docs/core_catalog/bindings/archive.lm2#L19904) — Determines if the archive has a zip64 end of central directory headers.
- [`archive\zip_open_with_password_and_error`](../../docs/core_catalog/bindings/archive.lm2#L19908) — Opens zip archive with a password, additionally returning an error code.
- [`archive\zip_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L19909) — Opens zip archive with compression level using the given mode.
- [`archive\zip_stream_openwitherror`](../../docs/core_catalog/bindings/archive.lm2#L19915) — Opens zip archive stream into memory.
- [`archive\zip_strerror`](../../docs/core_catalog/bindings/archive.lm2#L19916) — Looks up the error message string corresponding to an error number.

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

- [`archive\SzArEx_Extract`](../../docs/core_catalog/bindings/archive.lm2#L19272) — SzArEx_Extract extracts file from archive
- [`archive\mz_zip_add_mem_to_archive_file_in_place`](../../docs/core_catalog/bindings/archive.lm2#L19670)
- [`archive\mz_zip_add_mem_to_archive_file_in_place_v2`](../../docs/core_catalog/bindings/archive.lm2#L19671)
- [`archive\mz_zip_extract_archive_file_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L19674)
- [`archive\mz_zip_extract_archive_file_to_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L19675)
- [`archive\zip_entries_delete`](../../docs/core_catalog/bindings/archive.lm2#L19879) — Deletes zip archive entries.
- [`archive\zip_entries_deletebyindex`](../../docs/core_catalog/bindings/archive.lm2#L19880) — Deletes zip archive entries.
- [`archive\zip_extract`](../../docs/core_catalog/bindings/archive.lm2#L19903) — Extracts a zip archive file into directory.
- [`archive\zip_stream_extract`](../../docs/core_catalog/bindings/archive.lm2#L19912) — Extracts a zip archive stream into directory.

### Opening and finalizing archives

| Arguments | Meaning and use |
| --- | --- |
| `pZip`, `tar`, `zip`, `zipname`, `file`, `inStream` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `size`, `buf`, `pBuf`, `pMem`, `bufsize`, `len` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `flags`, `level`, `password` | Entry format and settings: compression method and level, flags, raw/ZIP64 mode and protection settings where supported by the operation. |
| `pFilename`, `path`, `size`, `stream`, `pName`, `pFile`, `archive_size`, `existing_size` | An archive source or destination: a path, an open file or an in-memory region with its length. |
| `size_to_reserve_at_beginning`, `initial_allocation_size`, `file_start_ofs`, `file_ofs`, `ppBuf`, `pSize` | Allocation reserves and offsets control archive placement. When finalizing a heap archive, ppBuf and pSize receive its buffer and size. |
| `p`, `pzlib_filefunc_def`, `alloc`, `allocMain`, `allocTemp` | Archive API state and its allocators or file callbacks. Cleanup uses the same set of functions as creation. |

- [`archive\SzArEx_Free`](../../docs/core_catalog/bindings/archive.lm2#L19273)
- [`archive\SzArEx_Init`](../../docs/core_catalog/bindings/archive.lm2#L19277)
- [`archive\SzArEx_Open`](../../docs/core_catalog/bindings/archive.lm2#L19278) — SzArEx_Open Errors: SZ_ERROR_NO_ARCHIVE SZ_ERROR_ARCHIVE SZ_ERROR_UNSUPPORTED SZ_ERROR_MEM SZ_ERROR_CRC SZ_ERROR_INPUT_EOF SZ_ERROR_FAIL
- [`archive\mtar_close`](../../docs/core_catalog/bindings/archive.lm2#L19635)
- [`archive\mtar_finalize`](../../docs/core_catalog/bindings/archive.lm2#L19636)
- [`archive\mtar_open`](../../docs/core_catalog/bindings/archive.lm2#L19639)
- [`archive\mtar_rewind`](../../docs/core_catalog/bindings/archive.lm2#L19642)
- [`archive\mtar_seek`](../../docs/core_catalog/bindings/archive.lm2#L19643)
- [`archive\mz_zip_end`](../../docs/core_catalog/bindings/archive.lm2#L19673)
- [`archive\mz_zip_read_archive_data`](../../docs/core_catalog/bindings/archive.lm2#L19686)
- [`archive\mz_zip_reader_end`](../../docs/core_catalog/bindings/archive.lm2#L19687)
- [`archive\mz_zip_reader_init`](../../docs/core_catalog/bindings/archive.lm2#L19707)
- [`archive\mz_zip_reader_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L19708)
- [`archive\mz_zip_reader_init_file`](../../docs/core_catalog/bindings/archive.lm2#L19709)
- [`archive\mz_zip_reader_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L19710)
- [`archive\mz_zip_reader_init_mem`](../../docs/core_catalog/bindings/archive.lm2#L19711)
- [`archive\mz_zip_reader_locate_file`](../../docs/core_catalog/bindings/archive.lm2#L19715)
- [`archive\mz_zip_reader_locate_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L19716)
- [`archive\mz_zip_writer_end`](../../docs/core_catalog/bindings/archive.lm2#L19729)
- [`archive\mz_zip_writer_finalize_archive`](../../docs/core_catalog/bindings/archive.lm2#L19730)
- [`archive\mz_zip_writer_finalize_heap_archive`](../../docs/core_catalog/bindings/archive.lm2#L19731)
- [`archive\mz_zip_writer_init`](../../docs/core_catalog/bindings/archive.lm2#L19732)
- [`archive\mz_zip_writer_init_cfile`](../../docs/core_catalog/bindings/archive.lm2#L19733)
- [`archive\mz_zip_writer_init_file`](../../docs/core_catalog/bindings/archive.lm2#L19734)
- [`archive\mz_zip_writer_init_file_v2`](../../docs/core_catalog/bindings/archive.lm2#L19735)
- [`archive\mz_zip_writer_init_from_reader`](../../docs/core_catalog/bindings/archive.lm2#L19736)
- [`archive\mz_zip_writer_init_from_reader_v2`](../../docs/core_catalog/bindings/archive.lm2#L19737)
- [`archive\mz_zip_writer_init_heap`](../../docs/core_catalog/bindings/archive.lm2#L19738)
- [`archive\mz_zip_writer_init_heap_v2`](../../docs/core_catalog/bindings/archive.lm2#L19739)
- [`archive\mz_zip_writer_init_v2`](../../docs/core_catalog/bindings/archive.lm2#L19740)
- [`archive\mz_zip_zero_struct`](../../docs/core_catalog/bindings/archive.lm2#L19741)
- [`archive\unzClose`](../../docs/core_catalog/bindings/archive.lm2#L19789)
- [`archive\unzOpen`](../../docs/core_catalog/bindings/archive.lm2#L19807)
- [`archive\unzOpen2`](../../docs/core_catalog/bindings/archive.lm2#L19808)
- [`archive\unzOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L19809)
- [`archive\unzOpen64`](../../docs/core_catalog/bindings/archive.lm2#L19810)
- [`archive\unzRepair`](../../docs/core_catalog/bindings/archive.lm2#L19816)
- [`archive\zip_close`](../../docs/core_catalog/bindings/archive.lm2#L19874) — Closes the zip archive, releases resources - always finalize.
- [`archive\zip_create`](../../docs/core_catalog/bindings/archive.lm2#L19875) — Creates a new archive and puts files into a single zip archive.
- [`archive\zip_cstream_close`](../../docs/core_catalog/bindings/archive.lm2#L19876) — Closes the zip archive, releases resources - always finalize.
- [`archive\zip_cstream_open`](../../docs/core_catalog/bindings/archive.lm2#L19877) — Opens zip archive from existing FILE stream with compression level using the given mode.
- [`archive\zip_open`](../../docs/core_catalog/bindings/archive.lm2#L19906) — Opens zip archive with compression level using the given mode.
- [`archive\zip_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L19907) — Opens zip archive with a password for encryption/decryption using Traditional PKWARE Encryption.
- [`archive\zip_stream_close`](../../docs/core_catalog/bindings/archive.lm2#L19910) — Close zip archive releases resources.
- [`archive\zip_stream_copy`](../../docs/core_catalog/bindings/archive.lm2#L19911) — Copy zip archive stream output buffer.
- [`archive\zip_stream_open`](../../docs/core_catalog/bindings/archive.lm2#L19913) — Opens zip archive stream into memory.
- [`archive\zip_stream_open_with_password`](../../docs/core_catalog/bindings/archive.lm2#L19914) — Opens zip archive stream into memory with a password.

### Files and byte streams

| Arguments | Meaning and use |
| --- | --- |
| `file` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `buf`, `size`, `len`, `data` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `file`, `p`, `stream` | File, stream or match-finder state. Pass the object prepared by the matching open/init operation and retain it between successive operations. |
| `name`, `path`, `mode`, `pos`, `origin`, `offset`, `processedSize`, `flush` | The name and open mode select a file; position and origin specify a seek. processedSize reports transferred bytes, while flush controls buffered-write completion. |

- [`archive\FileInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L19077)
- [`archive\FileOutStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L19078)
- [`archive\FileSeqInStream_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L19079)
- [`archive\File_Close`](../../docs/core_catalog/bindings/archive.lm2#L19080)
- [`archive\File_Construct`](../../docs/core_catalog/bindings/archive.lm2#L19081)
- [`archive\File_GetLength`](../../docs/core_catalog/bindings/archive.lm2#L19082)
- [`archive\File_Read`](../../docs/core_catalog/bindings/archive.lm2#L19083)
- [`archive\File_Seek`](../../docs/core_catalog/bindings/archive.lm2#L19084)
- [`archive\File_Write`](../../docs/core_catalog/bindings/archive.lm2#L19085)
- [`archive\InFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L19092)
- [`archive\InFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L19093)
- [`archive\LookInStream_LookRead`](../../docs/core_catalog/bindings/archive.lm2#L19142)
- [`archive\LookInStream_Read`](../../docs/core_catalog/bindings/archive.lm2#L19143)
- [`archive\LookInStream_Read2`](../../docs/core_catalog/bindings/archive.lm2#L19144)
- [`archive\LookInStream_SeekTo`](../../docs/core_catalog/bindings/archive.lm2#L19145)
- [`archive\OutFile_Open`](../../docs/core_catalog/bindings/archive.lm2#L19237)
- [`archive\OutFile_OpenW`](../../docs/core_catalog/bindings/archive.lm2#L19238)
- [`archive\SeqInStream_ReadByte`](../../docs/core_catalog/bindings/archive.lm2#L19262)
- [`archive\SeqInStream_ReadMax`](../../docs/core_catalog/bindings/archive.lm2#L19263)
- [`archive\gzclearerr`](../../docs/core_catalog/bindings/archive.lm2#L19537) — Clear the error and end-of-file flags for file.
- [`archive\gzclose`](../../docs/core_catalog/bindings/archive.lm2#L19538) — Flush all pending output for file, if necessary, close file and deallocate the (de)compression state.
- [`archive\gzclose_r`](../../docs/core_catalog/bindings/archive.lm2#L19539)
- [`archive\gzclose_w`](../../docs/core_catalog/bindings/archive.lm2#L19540) — Same as gzclose(), but gzclose_r() is only for use when reading, and gzclose_w() is only for use when writing or appending.
- [`archive\gzeof`](../../docs/core_catalog/bindings/archive.lm2#L19543)
- [`archive\gzflush`](../../docs/core_catalog/bindings/archive.lm2#L19545)
- [`archive\gzgetc`](../../docs/core_catalog/bindings/archive.lm2#L19548) — Read and decompress one byte from file. gzgetc returns this byte or -1 in case of end of file or error.
- [`archive\gzgetc_`](../../docs/core_catalog/bindings/archive.lm2#L19549)
- [`archive\gzopen`](../../docs/core_catalog/bindings/archive.lm2#L19553)
- [`archive\gzopen64`](../../docs/core_catalog/bindings/archive.lm2#L19554)
- [`archive\gzopen_w`](../../docs/core_catalog/bindings/archive.lm2#L19555)
- [`archive\gzprintf`](../../docs/core_catalog/bindings/archive.lm2#L19556)
- [`archive\gzputc`](../../docs/core_catalog/bindings/archive.lm2#L19557) — Compress and write c, converted to an unsigned char, into file. gzputc returns the value that was written, or -1 in case of error.
- [`archive\gzputs`](../../docs/core_catalog/bindings/archive.lm2#L19558) — Compress and write the given null-terminated string s to file, excluding the terminating null character.
- [`archive\gzread`](../../docs/core_catalog/bindings/archive.lm2#L19559) — Read and decompress up to len uncompressed bytes from file into buf.
- [`archive\gzseek`](../../docs/core_catalog/bindings/archive.lm2#L19561)
- [`archive\gzseek64`](../../docs/core_catalog/bindings/archive.lm2#L19562)
- [`archive\gztell`](../../docs/core_catalog/bindings/archive.lm2#L19564)
- [`archive\gztell64`](../../docs/core_catalog/bindings/archive.lm2#L19565)
- [`archive\gzwrite`](../../docs/core_catalog/bindings/archive.lm2#L19568) — Compress and write the len uncompressed bytes at buf to file. gzwrite returns the number of uncompressed bytes written, or 0 in case of error or if len is 0.
- [`archive\zipWriteInFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L19873)

### Buffers and repeated-sequence matching

| Arguments | Meaning and use |
| --- | --- |
| `file` | An open archive, its stream or file path. Current-entry operations use the archive in which that entry was opened. |
| `size`, `buf` | A content buffer and its byte size. A read receives storage for data; a write receives the data to store. |
| `p`, `lz4fRead`, `file`, `fp`, `lz4fWrite` | File, stream or match-finder state. Pass the object prepared by the matching open/init operation and retain it between successive operations. |
| `distances`, `num`, `lim`, `lookahead`, `offset`, `origin` | For a match finder, distances receives match lengths and distances, and num specifies positions to skip. In seek operations, offset and origin specify the stream position. |
| `pImage`, `w`, `h`, `num_chans`, `pLen_out`, `flip` | The PNG helper takes pixels, width, height, channel count and row direction; pLen_out receives the encoded image length. |

- [`archive\Bt3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L18998)
- [`archive\Bt3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L18999)
- [`archive\Buf_Create`](../../docs/core_catalog/bindings/archive.lm2#L19000)
- [`archive\Buf_Free`](../../docs/core_catalog/bindings/archive.lm2#L19001)
- [`archive\Buf_Init`](../../docs/core_catalog/bindings/archive.lm2#L19002)
- [`archive\DynBuf_Construct`](../../docs/core_catalog/bindings/archive.lm2#L19069)
- [`archive\DynBuf_Free`](../../docs/core_catalog/bindings/archive.lm2#L19070)
- [`archive\DynBuf_SeekToBeg`](../../docs/core_catalog/bindings/archive.lm2#L19071)
- [`archive\DynBuf_Write`](../../docs/core_catalog/bindings/archive.lm2#L19072)
- [`archive\Hc3Zip_MatchFinder_GetMatches`](../../docs/core_catalog/bindings/archive.lm2#L19089)
- [`archive\Hc3Zip_MatchFinder_Skip`](../../docs/core_catalog/bindings/archive.lm2#L19090)
- [`archive\LZ4F_read`](../../docs/core_catalog/bindings/archive.lm2#L19128) — Read lz4file content to buffer. `lz4f` must use LZ4_readOpen to set first. `buf` read data buffer. `size` read data buffer size.
- [`archive\LZ4F_readClose`](../../docs/core_catalog/bindings/archive.lm2#L19129) — Close lz4file handle. `lz4f` must use LZ4_readOpen to set first.
- [`archive\LZ4F_readOpen`](../../docs/core_catalog/bindings/archive.lm2#L19130) — Opens an LZ4 file for reading.
- [`archive\LZ4F_readOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19131) — v1.11.0+ Same as LZ4F_readOpen(), with all allocations performed by @customMem : the handle, its buffers, and its decompression context, up to LZ4F_readClose().
- [`archive\LZ4F_seek`](../../docs/core_catalog/bindings/archive.lm2#L19134) — v1.11.0+ Moves the reading position within decoded data, like fseek(). @origin : SEEK_SET (from the beginning) or SEEK_CUR (from current position).
- [`archive\LZ4F_tell`](../../docs/core_catalog/bindings/archive.lm2#L19135)
- [`archive\LZ4F_write`](../../docs/core_catalog/bindings/archive.lm2#L19137) — Write buffer to lz4file. `lz4f` must use LZ4F_writeOpen to set first. `buf` write data buffer. `size` write data buffer size.
- [`archive\LZ4F_writeClose`](../../docs/core_catalog/bindings/archive.lm2#L19138) — Close lz4file handle. `lz4f` must use LZ4F_writeOpen to set first.
- [`archive\LZ4F_writeOpen`](../../docs/core_catalog/bindings/archive.lm2#L19139) — Opens an LZ4 file for writing.
- [`archive\LZ4F_writeOpen_advanced`](../../docs/core_catalog/bindings/archive.lm2#L19140) — v1.11.0+ Same as LZ4F_writeOpen(), with all allocations performed by @customMem : the handle, its buffer, and its compression context, up to LZ4F_writeClose().
- [`archive\LookToRead2_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L19146)
- [`archive\Ppmd7z_EncodeSymbols`](../../docs/core_catalog/bindings/archive.lm2#L19250)
- [`archive\Ppmd7z_Flush_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L19251)
- [`archive\Ppmd7z_Init_RangeEnc`](../../docs/core_catalog/bindings/archive.lm2#L19252)
- [`archive\SecToLook_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L19254)
- [`archive\SecToRead_CreateVTable`](../../docs/core_catalog/bindings/archive.lm2#L19255)
- [`archive\SzAlloc`](../../docs/core_catalog/bindings/archive.lm2#L19270)
- [`archive\SzAllocTemp`](../../docs/core_catalog/bindings/archive.lm2#L19271)
- [`archive\SzFree`](../../docs/core_catalog/bindings/archive.lm2#L19281)
- [`archive\SzFreeTemp`](../../docs/core_catalog/bindings/archive.lm2#L19282)
- [`archive\SzGetNextFolderItem`](../../docs/core_catalog/bindings/archive.lm2#L19283)
- [`archive\fill_fopen64_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L19501)
- [`archive\fill_fopen_filefunc`](../../docs/core_catalog/bindings/archive.lm2#L19502)
- [`archive\fill_zlib_filefunc64_32_def_from_filefunc32`](../../docs/core_catalog/bindings/archive.lm2#L19503)
- [`archive\tdefl_create_comp_flags_from_zip_params`](../../docs/core_catalog/bindings/archive.lm2#L19772)
- [`archive\tdefl_write_image_to_png_file_in_memory`](../../docs/core_catalog/bindings/archive.lm2#L19776)
- [`archive\tdefl_write_image_to_png_file_in_memory_ex`](../../docs/core_catalog/bindings/archive.lm2#L19777)
- [`archive\zipAlreadyThere`](../../docs/core_catalog/bindings/archive.lm2#L19854)
- [`archive\zipClose`](../../docs/core_catalog/bindings/archive.lm2#L19855)
- [`archive\zipCloseFileInZip`](../../docs/core_catalog/bindings/archive.lm2#L19856)
- [`archive\zipCloseFileInZipRaw`](../../docs/core_catalog/bindings/archive.lm2#L19857)
- [`archive\zipCloseFileInZipRaw64`](../../docs/core_catalog/bindings/archive.lm2#L19858)
- [`archive\zipOpen`](../../docs/core_catalog/bindings/archive.lm2#L19859)
- [`archive\zipOpen2`](../../docs/core_catalog/bindings/archive.lm2#L19860)
- [`archive\zipOpen2_64`](../../docs/core_catalog/bindings/archive.lm2#L19861)
- [`archive\zipOpen3`](../../docs/core_catalog/bindings/archive.lm2#L19862)
- [`archive\zipOpen64`](../../docs/core_catalog/bindings/archive.lm2#L19863)
- [`archive\zipRemoveExtraInfoBlock`](../../docs/core_catalog/bindings/archive.lm2#L19872)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
