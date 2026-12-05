# minizip

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Group: `archive`.

<a id="library-xlsxio-minizip"></a>
## minizip

ZIP archive reading includes filename comparison with an explicit case policy.

[Library help](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/xlsxio_minizip.lm3) · [Operation catalog](../../docs/core_catalog/catalog/xlsxio_minizip.lmx)

### Example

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

[Example, result check and source references](../../docs/core_catalog/bindings/xlsxio_minizip.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `zlib/contrib/minizip/ioapi.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\call_zopen64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L169) | `voidpf call_zopen64 ( const zlib_filefunc64_32_def * pfilefunc , const void * filename , int mode )` |
| [`archive\call_zseek64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L170) | `long call_zseek64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream , ZPOS64_T offset , int origin )` |
| [`archive\call_ztell64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L171) | `ZPOS64_T call_ztell64 ( const zlib_filefunc64_32_def * pfilefunc , voidpf filestream )` |
| [`archive\fill_fopen64_filefunc`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L149) | `void fill_fopen64_filefunc ( zlib_filefunc64_def * pzlib_filefunc_def )` |
| [`archive\fill_fopen_filefunc`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L150) | `void fill_fopen_filefunc ( zlib_filefunc_def * pzlib_filefunc_def )` |
| [`archive\fill_zlib_filefunc64_32_def_from_filefunc32`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/ioapi.h#L173) | `void fill_zlib_filefunc64_32_def_from_filefunc32 ( zlib_filefunc64_32_def * p_filefunc64_32 , const zlib_filefunc_def * p_filefunc32 )` |

#### `zlib/contrib/minizip/mztools.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\unzRepair`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/mztools.h#L25) | `extern int ZEXPORT unzRepair ( const char * file , const char * fileOut , const char * fileOutTmp , uLong * nRecovered , uLong * bytesRecovered )` |

#### `zlib/contrib/minizip/unzip.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\unzClose`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L199) | `extern int ZEXPORT unzClose ( unzFile file )` |
| [`archive\unzCloseCurrentFile`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L379) | `extern int ZEXPORT unzCloseCurrentFile ( unzFile file )` |
| [`archive\unzGetCurrentFileInfo`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L298) | `extern int ZEXPORT unzGetCurrentFileInfo ( unzFile file , unz_file_info * pfile_info , char * szFileName , uLong fileNameBufferSize , void * extraField , uLong extraFieldBufferSize , char * szComment , uLong commentBufferSize )` |
| [`archive\unzGetCurrentFileInfo64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L289) | `extern int ZEXPORT unzGetCurrentFileInfo64 ( unzFile file , unz_file_info64 * pfile_info , char * szFileName , uLong fileNameBufferSize , void * extraField , uLong extraFieldBufferSize , char * szComment , uLong commentBufferSize )` |
| [`archive\unzGetCurrentFileZStreamPos64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L327) | Addition for GDAL : START `extern ZPOS64_T ZEXPORT unzGetCurrentFileZStreamPos64 ( unzFile file )` |
| [`archive\unzGetFilePos`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L265) | `extern int ZEXPORT unzGetFilePos ( unzFile file , unz_file_pos * file_pos )` |
| [`archive\unzGetFilePos64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L279) | `extern int ZEXPORT unzGetFilePos64 ( unzFile file , unz64_file_pos * file_pos )` |
| [`archive\unzGetGlobalComment`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L217) | `extern int ZEXPORT unzGetGlobalComment ( unzFile file , char * szComment , uLong uSizeBuf )` |
| [`archive\unzGetGlobalInfo`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L206) | `extern int ZEXPORT unzGetGlobalInfo ( unzFile file , unz_global_info * pglobal_info )` |
| [`archive\unzGetGlobalInfo64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L209) | `extern int ZEXPORT unzGetGlobalInfo64 ( unzFile file , unz_global_info64 * pglobal_info )` |
| [`archive\unzGetLocalExtrafield`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L411) | `extern int ZEXPORT unzGetLocalExtrafield ( unzFile file , voidp buf , unsigned len )` |
| [`archive\unzGetOffset`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L431) | `extern uLong ZEXPORT unzGetOffset ( unzFile file )` |
| [`archive\unzGetOffset64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L430) | `extern ZPOS64_T ZEXPORT unzGetOffset64 ( unzFile file )` |
| [`archive\unzGoToFilePos`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L269) | `extern int ZEXPORT unzGoToFilePos ( unzFile file , unz_file_pos * file_pos )` |
| [`archive\unzGoToFilePos64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L283) | `extern int ZEXPORT unzGoToFilePos64 ( unzFile file , const unz64_file_pos * file_pos )` |
| [`archive\unzGoToFirstFile`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L230) | `extern int ZEXPORT unzGoToFirstFile ( unzFile file )` |
| [`archive\unzGoToNextFile`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L236) | `extern int ZEXPORT unzGoToNextFile ( unzFile file )` |
| [`archive\unzLocateFile`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L243) | `extern int ZEXPORT unzLocateFile ( unzFile file , const char * szFileName , int iCaseSensitivity )` |
| [`archive\unzOpen`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L167) | `extern unzFile ZEXPORT unzOpen ( const char * path )` |
| [`archive\unzOpen2`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L185) | `extern unzFile ZEXPORT unzOpen2 ( const char * path , zlib_filefunc_def * pzlib_filefunc_def )` |
| [`archive\unzOpen2_64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L192) | `extern unzFile ZEXPORT unzOpen2_64 ( const void * path , zlib_filefunc64_def * pzlib_filefunc_def )` |
| [`archive\unzOpen64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L168) | `extern unzFile ZEXPORT unzOpen64 ( const void * path )` |
| [`archive\unzOpenCurrentFile`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L337) | `extern int ZEXPORT unzOpenCurrentFile ( unzFile file )` |
| [`archive\unzOpenCurrentFile2`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L351) | `extern int ZEXPORT unzOpenCurrentFile2 ( unzFile file , int * method , int * level , int raw )` |
| [`archive\unzOpenCurrentFile3`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L364) | `extern int ZEXPORT unzOpenCurrentFile3 ( unzFile file , int * method , int * level , int raw , const char * password )` |
| [`archive\unzOpenCurrentFilePassword`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L343) | `extern int ZEXPORT unzOpenCurrentFilePassword ( unzFile file , const char * password )` |
| [`archive\unzReadCurrentFile`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L385) | `extern int ZEXPORT unzReadCurrentFile ( unzFile file , voidp buf , unsigned len )` |
| [`archive\unzSetOffset`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L435) | `extern int ZEXPORT unzSetOffset ( unzFile file , uLong pos )` |
| [`archive\unzSetOffset64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L434) | `extern int ZEXPORT unzSetOffset64 ( unzFile file , ZPOS64_T pos )` |
| [`archive\unzStringFileNameCompare`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L154) | `extern int ZEXPORT unzStringFileNameCompare ( const char * fileName1 , const char * fileName2 , int iCaseSensitivity )` |
| [`archive\unzeof`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L406) | `extern int ZEXPORT unzeof ( unzFile file )` |
| [`archive\unztell`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L399) | `extern z_off_t ZEXPORT unztell ( unzFile file )` |
| [`archive\unztell64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/unzip.h#L401) | `extern ZPOS64_T ZEXPORT unztell64 ( unzFile file )` |

#### `zlib/contrib/minizip/zip.h`

| Operation | Reference and C signature |
| --- | --- |
| [`archive\zipAlreadyThere`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L335) | `extern int ZEXPORT zipAlreadyThere ( zipFile file , char const * name )` |
| [`archive\zipClose`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L347) | `extern int ZEXPORT zipClose ( zipFile file , const char * global_comment )` |
| [`archive\zipCloseFileInZip`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L322) | `extern int ZEXPORT zipCloseFileInZip ( zipFile file )` |
| [`archive\zipCloseFileInZipRaw`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L327) | `extern int ZEXPORT zipCloseFileInZipRaw ( zipFile file , uLong uncompressed_size , uLong crc32 )` |
| [`archive\zipCloseFileInZipRaw64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L331) | `extern int ZEXPORT zipCloseFileInZipRaw64 ( zipFile file , ZPOS64_T uncompressed_size , uLong crc32 )` |
| [`archive\zipOpen`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L117) | `extern zipFile ZEXPORT zipOpen ( const char * pathname , int append )` |
| [`archive\zipOpen2`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L138) | `extern zipFile ZEXPORT zipOpen2 ( const char * pathname , int append , zipcharpc * globalcomment , zlib_filefunc_def * pzlib_filefunc_def )` |
| [`archive\zipOpen2_64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L143) | `extern zipFile ZEXPORT zipOpen2_64 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_def * pzlib_filefunc_def )` |
| [`archive\zipOpen3`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L148) | `extern zipFile ZEXPORT zipOpen3 ( const void * pathname , int append , zipcharpc * globalcomment , zlib_filefunc64_32_def * pzlib_filefunc64_32_def )` |
| [`archive\zipOpen64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L118) | `extern zipFile ZEXPORT zipOpen64 ( const void * pathname , int append )` |
| [`archive\zipOpenNewFileInZip`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L153) | `extern int ZEXPORT zipOpenNewFileInZip ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level )` |
| [`archive\zipOpenNewFileInZip2`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L198) | `extern int ZEXPORT zipOpenNewFileInZip2 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw )` |
| [`archive\zipOpenNewFileInZip2_64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L211) | `extern int ZEXPORT zipOpenNewFileInZip2_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int zip64 )` |
| [`archive\zipOpenNewFileInZip3`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L227) | `extern int ZEXPORT zipOpenNewFileInZip3 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting )` |
| [`archive\zipOpenNewFileInZip3_64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L244) | `extern int ZEXPORT zipOpenNewFileInZip3_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , int zip64 )` |
| [`archive\zipOpenNewFileInZip4`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L269) | `extern int ZEXPORT zipOpenNewFileInZip4 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase )` |
| [`archive\zipOpenNewFileInZip4_64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L289) | `extern int ZEXPORT zipOpenNewFileInZip4_64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int raw , int windowBits , int memLevel , int strategy , const char * password , uLong crcForCrypting , uLong versionMadeBy , uLong flagBase , int zip64 )` |
| [`archive\zipOpenNewFileInZip64`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L164) | `extern int ZEXPORT zipOpenNewFileInZip64 ( zipFile file , const char * filename , const zip_fileinfo * zipfi , const void * extrafield_local , uInt size_extrafield_local , const void * extrafield_global , uInt size_extrafield_global , const char * comment , int method , int level , int zip64 )` |
| [`archive\zipRemoveExtraInfoBlock`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L354) | `extern int ZEXPORT zipRemoveExtraInfoBlock ( char * pData , int * dataLen , short sHeader )` |
| [`archive\zipWriteInFileInZip`](../../third_party/lmx_c99_compact/vendor/zlib/contrib/minizip/zip.h#L315) | `extern int ZEXPORT zipWriteInFileInZip ( zipFile file , const void * buf , unsigned len )` |

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
