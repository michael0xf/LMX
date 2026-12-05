# Kuba ZIP

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Group: `archive`.

<a id="library-archives-kuba-zip"></a>
## Kuba ZIP

Create, read and append ZIP archives through an archive handle and an explicitly opened current entry. Close the entry before closing the archive.

[Library help](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/archives_kuba_zip.lm3) · [Operation catalog](../../docs/core_catalog/catalog/archives_kuba_zip.lmx)

### Example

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
| `zip` | A live read-mode zip\_t with the entry sample.txt open; its exact uncompressed bytes are ASCII abc. |

Conditions of this example:

- Build or load an in-memory ZIP fixture with sample.txt containing exactly three bytes; retain the archive and its backing buffer during the query.

The example check expects: `3`.

[Example, result check and source references](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`archive\zip_close`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L216) | Closes the zip archive, releases resources - always finalize. `extern ZIP_EXPORT void zip_close ( struct zip_t * zip )` |
| [`archive\zip_create`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L699) | Creates a new archive and puts files into a single zip archive. `extern ZIP_EXPORT int zip_create ( const char * zipname , const char * filenames [ ] , size_t len )` |
| [`archive\zip_cstream_close`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L686) | Closes the zip archive, releases resources - always finalize. `extern ZIP_EXPORT void zip_cstream_close ( struct zip_t * zip )` |
| [`archive\zip_cstream_open`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L659) | Opens zip archive from existing FILE stream with compression level using the given mode. `extern ZIP_EXPORT struct zip_t * zip_cstream_open ( FILE * stream , int level , char mode )` |
| [`archive\zip_cstream_openwitherror`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L678) | Opens zip archive from existing FILE stream with compression level using the given mode. `extern ZIP_EXPORT struct zip_t * zip_cstream_openwitherror ( FILE * stream , int level , char mode , int * errnum )` |
| [`archive\zip_entries_delete`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L526) | Deletes zip archive entries. `extern ZIP_EXPORT ssize_t zip_entries_delete ( struct zip_t * zip , char * const entries [ ] , size_t len )` |
| [`archive\zip_entries_deletebyindex`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L537) | Deletes zip archive entries. `extern ZIP_EXPORT ssize_t zip_entries_deletebyindex ( struct zip_t * zip , size_t entries [ ] , size_t len )` |
| [`archive\zip_entries_total`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L514) | `extern ZIP_EXPORT ssize_t zip_entries_total ( struct zip_t * zip )` |
| [`archive\zip_entry_close`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L287) | Closes a zip entry, flushes buffer and releases resources. `extern ZIP_EXPORT int zip_entry_close ( struct zip_t * zip )` |
| [`archive\zip_entry_comp_size`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L360) | `extern ZIP_EXPORT unsigned long long zip_entry_comp_size ( struct zip_t * zip )` |
| [`archive\zip_entry_crc32`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L369) | `extern ZIP_EXPORT unsigned int zip_entry_crc32 ( struct zip_t * zip )` |
| [`archive\zip_entry_dir_offset`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L379) | `extern ZIP_EXPORT unsigned long long zip_entry_dir_offset ( struct zip_t * zip )` |
| [`archive\zip_entry_extract`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L498) | Extracts the current zip entry using a callback function (on\_extract). `extern ZIP_EXPORT int zip_entry_extract ( struct zip_t * zip , size_t ( * on_extract ) ( void * arg , uint64_t offset , const void * data , size_t size ) , void * arg )` |
| [`archive\zip_entry_fread`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L485) | Extracts the current zip entry into output file. `extern ZIP_EXPORT int zip_entry_fread ( struct zip_t * zip , const char * filename )` |
| [`archive\zip_entry_fwrite`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L412) | Compresses a file for the current zip entry. `extern ZIP_EXPORT int zip_entry_fwrite ( struct zip_t * zip , const char * filename )` |
| [`archive\zip_entry_header_offset`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L388) | `extern ZIP_EXPORT unsigned long long zip_entry_header_offset ( struct zip_t * zip )` |
| [`archive\zip_entry_index`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L312) | `extern ZIP_EXPORT ssize_t zip_entry_index ( struct zip_t * zip )` |
| [`archive\zip_entry_isdir`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L322) | Determines if the current zip entry is a directory entry. `extern ZIP_EXPORT int zip_entry_isdir ( struct zip_t * zip )` |
| [`archive\zip_entry_issymlink`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L332) | Determines if the current zip entry is a symlink. `extern ZIP_EXPORT int zip_entry_issymlink ( struct zip_t * zip )` |
| [`archive\zip_entry_name`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L303) | `extern ZIP_EXPORT const char * zip_entry_name ( struct zip_t * zip )` |
| [`archive\zip_entry_noallocread`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L453) | Extracts the current zip entry into a memory buffer using no memory allocation. `extern ZIP_EXPORT ssize_t zip_entry_noallocread ( struct zip_t * zip , void * buf , size_t bufsize )` |
| [`archive\zip_entry_noallocreadwithoffset`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L472) | Extracts the part of the current zip entry into a memory buffer using no memory allocation for the buffer. `extern ZIP_EXPORT ssize_t zip_entry_noallocreadwithoffset ( struct zip_t * zip , size_t offset , size_t size , void * buf )` |
| [`archive\zip_entry_open`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L250) | Opens an entry by name in the zip archive. `extern ZIP_EXPORT int zip_entry_open ( struct zip_t * zip , const char * entryname )` |
| [`archive\zip_entry_openbyindex`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L278) | Opens a new entry by index in the zip archive. `extern ZIP_EXPORT int zip_entry_openbyindex ( struct zip_t * zip , size_t index )` |
| [`archive\zip_entry_opencasesensitive`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L264) | Opens an entry by name in the zip archive. `extern ZIP_EXPORT int zip_entry_opencasesensitive ( struct zip_t * zip , const char * entryname )` |
| [`archive\zip_entry_read`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L433) | Extracts the current zip entry into output buffer. `extern ZIP_EXPORT ssize_t zip_entry_read ( struct zip_t * zip , void * * buf , size_t * bufsize )` |
| [`archive\zip_entry_size`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L342) | `extern ZIP_EXPORT unsigned long long zip_entry_size ( struct zip_t * zip )` |
| [`archive\zip_entry_uncomp_size`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L351) | `extern ZIP_EXPORT unsigned long long zip_entry_uncomp_size ( struct zip_t * zip )` |
| [`archive\zip_entry_write`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L401) | Compresses an input buffer for the current zip entry. `extern ZIP_EXPORT int zip_entry_write ( struct zip_t * zip , const void * buf , size_t bufsize )` |
| [`archive\zip_extract`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L722) | Extracts a zip archive file into directory. `extern ZIP_EXPORT int zip_extract ( const char * zipname , const char * dir , int ( * on_extract_entry ) ( const char * filename , void * arg ) , void * arg )` |
| [`archive\zip_is64`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L226) | Determines if the archive has a zip64 end of central directory headers. `extern ZIP_EXPORT int zip_is64 ( struct zip_t * zip )` |
| [`archive\zip_offset`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L236) | `extern ZIP_EXPORT int zip_offset ( struct zip_t * zip , uint64_t * offset )` |
| [`archive\zip_open`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L159) | Opens zip archive with compression level using the given mode. `extern ZIP_EXPORT struct zip_t * zip_open ( const char * zipname , int level , char mode )` |
| [`archive\zip_open_with_password`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L191) | Opens zip archive with a password for encryption/decryption using Traditional PKWARE Encryption. `extern ZIP_EXPORT struct zip_t * zip_open_with_password ( const char * zipname , int level , char mode , const char * password )` |
| [`archive\zip_open_with_password_and_error`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L208) | Opens zip archive with a password, additionally returning an error code. `extern ZIP_EXPORT struct zip_t * zip_open_with_password_and_error ( const char * zipname , int level , char mode , const char * password , int * errnum )` |
| [`archive\zip_openwitherror`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L177) | Opens zip archive with compression level using the given mode. `extern ZIP_EXPORT struct zip_t * zip_openwitherror ( const char * zipname , int level , char mode , int * errnum )` |
| [`archive\zip_stream_close`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L643) | Close zip archive releases resources. `extern ZIP_EXPORT void zip_stream_close ( struct zip_t * zip )` |
| [`archive\zip_stream_copy`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L633) | Copy zip archive stream output buffer. `extern ZIP_EXPORT ssize_t zip_stream_copy ( struct zip_t * zip , void * * buf , size_t * bufsize )` |
| [`archive\zip_stream_extract`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L563) | Extracts a zip archive stream into directory. `extern ZIP_EXPORT int zip_stream_extract ( const char * stream , size_t size , const char * dir , int ( * on_extract ) ( const char * filename , void * arg ) , void * arg )` |
| [`archive\zip_stream_open`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L584) | Opens zip archive stream into memory. `extern ZIP_EXPORT struct zip_t * zip_stream_open ( const char * stream , size_t size , int level , char mode )` |
| [`archive\zip_stream_open_with_password`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L599) | Opens zip archive stream into memory with a password. `extern ZIP_EXPORT struct zip_t * zip_stream_open_with_password ( const char * stream , size_t size , int level , char mode , const char * password )` |
| [`archive\zip_stream_openwitherror`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L619) | Opens zip archive stream into memory. `extern ZIP_EXPORT struct zip_t * zip_stream_openwitherror ( const char * stream , size_t size , int level , char mode , int * errnum )` |
| [`archive\zip_strerror`](../../third_party/lmx_c99_compact/vendor/kuba_zip/src/zip.h#L137) | Looks up the error message string corresponding to an error number. `extern ZIP_EXPORT const char * zip_strerror ( int errnum )` |

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
