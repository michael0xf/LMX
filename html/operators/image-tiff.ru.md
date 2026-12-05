# TIFF

[Все группы операторов](../operators.ru.md)

Группа: `image\tiff`.

<a id="library-knowledge-extra-libtiff"></a>
## libtiff

Чтение и запись TIFF и вспомогательные преобразования цветовых пространств.

[Справка библиотеки](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3) · [Каталог операций](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx)

### Пример

Зарезервированный нулевой отсчёт LogL10 преобразуется в нулевую яркость.

```lmx
Examples:
    usage:
        int: arg1 0
        return: double
        run:
            return: C99Direct_capi_a5bc24f63861b7ce\invoke(arg1 := arg1)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | `0` — Encoded ten-bit luminance sample. |

Условия примера:

- Admit a build with the public LogLuv helper exported; a static internal-only configuration cannot satisfy this binding.

В проверке примера ожидается: `0.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\tiff\LogL10fromY`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L630) | `extern int LogL10fromY ( double , int )` |
| [`image\tiff\LogL10toY`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L617) | `extern double LogL10toY ( int )` |
| [`image\tiff\LogL16fromY`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L629) | `extern int LogL16fromY ( double , int )` |
| [`image\tiff\LogL16toY`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L616) | `extern double LogL16toY ( int )` |
| [`image\tiff\LogLuv24fromXYZ`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L632) | `extern uint32_t LogLuv24fromXYZ ( float * , int )` |
| [`image\tiff\LogLuv24toXYZ`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L620) | `extern void LogLuv24toXYZ ( uint32_t , float * )` |
| [`image\tiff\LogLuv32fromXYZ`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L633) | `extern uint32_t LogLuv32fromXYZ ( float * , int )` |
| [`image\tiff\LogLuv32toXYZ`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L621) | `extern void LogLuv32toXYZ ( uint32_t , float * )` |
| [`image\tiff\TIFFAccessTagMethods`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L380) | `extern TIFFTagMethods * TIFFAccessTagMethods ( TIFF * )` |
| [`image\tiff\TIFFCIELabToRGBInit`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L637) | `extern int TIFFCIELabToRGBInit ( TIFFCIELabToRGB * , const TIFFDisplay * , float * )` |
| [`image\tiff\TIFFCIELabToXYZ`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L639) | `extern void TIFFCIELabToXYZ ( TIFFCIELabToRGB * , uint32_t , int32_t , int32_t , float * , float * , float * )` |
| [`image\tiff\TIFFCheckTile`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L559) | `extern int TIFFCheckTile ( TIFF * tif , uint32_t x , uint32_t y , uint32_t z , uint16_t s )` |
| [`image\tiff\TIFFCheckpointDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L458) | `extern int TIFFCheckpointDirectory ( TIFF * )` |
| [`image\tiff\TIFFCleanup`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L384) | `extern void TIFFCleanup ( TIFF * tif )` |
| [`image\tiff\TIFFClientOpen`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L547) | `extern TIFF * TIFFClientOpen ( const char * , const char * , thandle_t , TIFFReadWriteProc , TIFFReadWriteProc , TIFFSeekProc , TIFFCloseProc , TIFFSizeProc , TIFFMapFileProc , TIFFUnmapFileProc )` |
| [`image\tiff\TIFFClientOpenExt`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L551) | `extern TIFF * TIFFClientOpenExt ( const char * , const char * , thandle_t , TIFFReadWriteProc , TIFFReadWriteProc , TIFFSeekProc , TIFFCloseProc , TIFFSizeProc , TIFFMapFileProc , TIFFUnmapFileProc , TIFFOpenOptions * opts )` |
| [`image\tiff\TIFFClientdata`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L417) | `extern thandle_t TIFFClientdata ( TIFF * )` |
| [`image\tiff\TIFFClose`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L385) | `extern void TIFFClose ( TIFF * tif )` |
| [`image\tiff\TIFFComputeStrip`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L566) | `extern uint32_t TIFFComputeStrip ( TIFF * , uint32_t , uint16_t )` |
| [`image\tiff\TIFFComputeTile`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L557) | `extern uint32_t TIFFComputeTile ( TIFF * tif , uint32_t x , uint32_t y , uint32_t z , uint16_t s )` |
| [`image\tiff\TIFFCreateCustomDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L446) | `extern int TIFFCreateCustomDirectory ( TIFF * , const TIFFFieldArray * )` |
| [`image\tiff\TIFFCreateDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L445) | `extern int TIFFCreateDirectory ( TIFF * )` |
| [`image\tiff\TIFFCreateEXIFDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L447) | `extern int TIFFCreateEXIFDirectory ( TIFF * )` |
| [`image\tiff\TIFFCreateGPSDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L448) | `extern int TIFFCreateGPSDirectory ( TIFF * )` |
| [`image\tiff\TIFFCurrentDirOffset`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L437) | `extern uint64_t TIFFCurrentDirOffset ( TIFF * )` |
| [`image\tiff\TIFFCurrentDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L435) | `extern tdir_t TIFFCurrentDirectory ( TIFF * )` |
| [`image\tiff\TIFFCurrentRow`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L434) | `extern uint32_t TIFFCurrentRow ( TIFF * )` |
| [`image\tiff\TIFFCurrentStrip`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L438) | `extern uint32_t TIFFCurrentStrip ( TIFF * )` |
| [`image\tiff\TIFFCurrentTile`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L439) | `extern uint32_t TIFFCurrentTile ( TIFF * tif )` |
| [`image\tiff\TIFFDataWidth`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L588) | `extern int TIFFDataWidth ( TIFFDataType )` |
| [`image\tiff\TIFFDefaultStripSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L413) | `extern uint32_t TIFFDefaultStripSize ( TIFF * tif , uint32_t request )` |
| [`image\tiff\TIFFDefaultTileSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L414) | `extern void TIFFDefaultTileSize ( TIFF * , uint32_t * , uint32_t * )` |
| [`image\tiff\TIFFDeferStrileArrayWriting`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L460) | `extern int TIFFDeferStrileArrayWriting ( TIFF * )` |
| [`image\tiff\TIFFError`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L498) | `extern void TIFFError ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )` |
| [`image\tiff\TIFFErrorExt`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L500) | `extern void TIFFErrorExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )` |
| [`image\tiff\TIFFErrorExtR`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L513) | `extern void TIFFErrorExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )` |
| [`image\tiff\TIFFFdOpen`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L544) | `extern TIFF * TIFFFdOpen ( int , const char * , const char * )` |
| [`image\tiff\TIFFFdOpenExt`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L545) | `extern TIFF * TIFFFdOpenExt ( int , const char * , const char * , TIFFOpenOptions * opts )` |
| [`image\tiff\TIFFFieldDataType`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L357) | `extern TIFFDataType TIFFFieldDataType ( const TIFFField * )` |
| [`image\tiff\TIFFFieldIsAnonymous`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L367) | `extern int TIFFFieldIsAnonymous ( const TIFFField * )` |
| [`image\tiff\TIFFFieldName`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L356) | `extern const char * TIFFFieldName ( const TIFFField * )` |
| [`image\tiff\TIFFFieldPassCount`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L358) | `extern int TIFFFieldPassCount ( const TIFFField * )` |
| [`image\tiff\TIFFFieldReadCount`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L359) | `extern int TIFFFieldReadCount ( const TIFFField * )` |
| [`image\tiff\TIFFFieldSetGetCountSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L364) | `extern int TIFFFieldSetGetCountSize ( const TIFFField * )` |
| [`image\tiff\TIFFFieldSetGetSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L362) | `extern int TIFFFieldSetGetSize ( const TIFFField * )` |
| [`image\tiff\TIFFFieldTag`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L355) | `extern uint32_t TIFFFieldTag ( const TIFFField * )` |
| [`image\tiff\TIFFFieldWithName`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L353) | `extern const TIFFField * TIFFFieldWithName ( TIFF * , const char * )` |
| [`image\tiff\TIFFFieldWithTag`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L352) | `extern const TIFFField * TIFFFieldWithTag ( TIFF * , uint32_t )` |
| [`image\tiff\TIFFFieldWriteCount`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L360) | `extern int TIFFFieldWriteCount ( const TIFFField * )` |
| [`image\tiff\TIFFFileName`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L496) | `extern const char * TIFFFileName ( TIFF * )` |
| [`image\tiff\TIFFFileno`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L415) | `extern int TIFFFileno ( TIFF * )` |
| [`image\tiff\TIFFFindCODEC`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L316) | `extern const TIFFCodec * TIFFFindCODEC ( uint16_t )` |
| [`image\tiff\TIFFFindField`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L351) | `extern const TIFFField * TIFFFindField ( TIFF * , uint32_t , TIFFDataType )` |
| [`image\tiff\TIFFFlush`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L386) | `extern int TIFFFlush ( TIFF * tif )` |
| [`image\tiff\TIFFFlushData`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L387) | `extern int TIFFFlushData ( TIFF * tif )` |
| [`image\tiff\TIFFForceStrileArrayWriting`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L461) | `extern int TIFFForceStrileArrayWriting ( TIFF * )` |
| [`image\tiff\TIFFFreeDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L444) | `extern void TIFFFreeDirectory ( TIFF * )` |
| [`image\tiff\TIFFGetBitRevTable`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L603) | `extern const unsigned char * TIFFGetBitRevTable ( int )` |
| [`image\tiff\TIFFGetClientInfo`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L381) | `extern void * TIFFGetClientInfo ( TIFF * , const char * )` |
| [`image\tiff\TIFFGetCloseProc`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L430) | `extern TIFFCloseProc TIFFGetCloseProc ( TIFF * )` |
| [`image\tiff\TIFFGetConfiguredCODECs`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L320) | `extern TIFFCodec * TIFFGetConfiguredCODECs ( void )` |
| [`image\tiff\TIFFGetField`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L388) | `extern int TIFFGetField ( TIFF * tif , uint32_t tag , ... )` |
| [`image\tiff\TIFFGetFieldDefaulted`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L390) | `extern int TIFFGetFieldDefaulted ( TIFF * tif , uint32_t tag , ... )` |
| [`image\tiff\TIFFGetMapFileProc`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L432) | `extern TIFFMapFileProc TIFFGetMapFileProc ( TIFF * )` |
| [`image\tiff\TIFFGetMaxCompressionRatio`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L587) | `extern uint64_t TIFFGetMaxCompressionRatio ( TIFF * tif )` |
| [`image\tiff\TIFFGetMode`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L419) | `extern int TIFFGetMode ( TIFF * )` |
| [`image\tiff\TIFFGetReadProc`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L427) | `extern TIFFReadWriteProc TIFFGetReadProc ( TIFF * )` |
| [`image\tiff\TIFFGetSeekProc`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L429) | `extern TIFFSeekProc TIFFGetSeekProc ( TIFF * )` |
| [`image\tiff\TIFFGetSizeProc`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L431) | `extern TIFFSizeProc TIFFGetSizeProc ( TIFF * )` |
| [`image\tiff\TIFFGetStrileByteCount`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L606) | `extern uint64_t TIFFGetStrileByteCount ( TIFF * tif , uint32_t strile )` |
| [`image\tiff\TIFFGetStrileByteCountWithErr`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L609) | `extern uint64_t TIFFGetStrileByteCountWithErr ( TIFF * tif , uint32_t strile , int * pbErr )` |
| [`image\tiff\TIFFGetStrileOffset`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L605) | `extern uint64_t TIFFGetStrileOffset ( TIFF * tif , uint32_t strile )` |
| [`image\tiff\TIFFGetStrileOffsetWithErr`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L607) | `extern uint64_t TIFFGetStrileOffsetWithErr ( TIFF * tif , uint32_t strile , int * pbErr )` |
| [`image\tiff\TIFFGetTagListCount`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L338) | `extern int TIFFGetTagListCount ( TIFF * )` |
| [`image\tiff\TIFFGetTagListEntry`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L339) | `extern uint32_t TIFFGetTagListEntry ( TIFF * , int tag_index )` |
| [`image\tiff\TIFFGetUnmapFileProc`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L433) | `extern TIFFUnmapFileProc TIFFGetUnmapFileProc ( TIFF * )` |
| [`image\tiff\TIFFGetVersion`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L314) | `extern const char * TIFFGetVersion ( void )` |
| [`image\tiff\TIFFGetWriteProc`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L428) | `extern TIFFReadWriteProc TIFFGetWriteProc ( TIFF * )` |
| [`image\tiff\TIFFIsBigEndian`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L425) | `extern int TIFFIsBigEndian ( TIFF * )` |
| [`image\tiff\TIFFIsBigTIFF`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L426) | `extern int TIFFIsBigTIFF ( TIFF * )` |
| [`image\tiff\TIFFIsByteSwapped`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L422) | `extern int TIFFIsByteSwapped ( TIFF * )` |
| [`image\tiff\TIFFIsCODECConfigured`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L319) | `extern int TIFFIsCODECConfigured ( uint16_t )` |
| [`image\tiff\TIFFIsMSB2LSB`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L424) | `extern int TIFFIsMSB2LSB ( TIFF * )` |
| [`image\tiff\TIFFIsTiled`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L421) | `extern int TIFFIsTiled ( TIFF * )` |
| [`image\tiff\TIFFIsUpSampled`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L423) | `extern int TIFFIsUpSampled ( TIFF * )` |
| [`image\tiff\TIFFLastDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L449) | `extern int TIFFLastDirectory ( TIFF * )` |
| [`image\tiff\TIFFMergeFieldInfo`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L666) | `extern int TIFFMergeFieldInfo ( TIFF * , const TIFFFieldInfo [ ] , uint32_t )` |
| [`image\tiff\TIFFNumberOfDirectories`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L436) | `extern tdir_t TIFFNumberOfDirectories ( TIFF * )` |
| [`image\tiff\TIFFNumberOfStrips`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L567) | `extern uint32_t TIFFNumberOfStrips ( TIFF * )` |
| [`image\tiff\TIFFNumberOfTiles`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L561) | `extern uint32_t TIFFNumberOfTiles ( TIFF * )` |
| [`image\tiff\TIFFOpen`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L537) | `extern TIFF * TIFFOpen ( const char * , const char * )` |
| [`image\tiff\TIFFOpenExt`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L538) | `extern TIFF * TIFFOpenExt ( const char * , const char * , TIFFOpenOptions * opts )` |
| [`image\tiff\TIFFOpenOptionsAlloc`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L517) | `extern TIFFOpenOptions * TIFFOpenOptionsAlloc ( void )` |
| [`image\tiff\TIFFOpenOptionsFree`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L518) | `extern void TIFFOpenOptionsFree ( TIFFOpenOptions * )` |
| [`image\tiff\TIFFOpenOptionsSetErrorHandlerExtR`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L529) | `extern void TIFFOpenOptionsSetErrorHandlerExtR ( TIFFOpenOptions * opts , TIFFErrorHandlerExtR handler , void * errorhandler_user_data )` |
| [`image\tiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L523) | `extern void TIFFOpenOptionsSetMaxCumulatedMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_cumulated_mem_alloc )` |
| [`image\tiff\TIFFOpenOptionsSetMaxSingleMemAlloc`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L520) | `extern void TIFFOpenOptionsSetMaxSingleMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_single_mem_alloc )` |
| [`image\tiff\TIFFOpenOptionsSetWarnAboutUnknownTags`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L526) | `extern void TIFFOpenOptionsSetWarnAboutUnknownTags ( TIFFOpenOptions * opts , int warn_about_unknown_tags )` |
| [`image\tiff\TIFFOpenOptionsSetWarningHandlerExtR`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L533) | `extern void TIFFOpenOptionsSetWarningHandlerExtR ( TIFFOpenOptions * opts , TIFFErrorHandlerExtR handler , void * warnhandler_user_data )` |
| [`image\tiff\TIFFOpenW`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L540) | `extern TIFF * TIFFOpenW ( const wchar_t * , const char * )` |
| [`image\tiff\TIFFOpenWExt`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L541) | `extern TIFF * TIFFOpenWExt ( const wchar_t * , const char * , TIFFOpenOptions * opts )` |
| [`image\tiff\TIFFPrintDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L474) | `extern void TIFFPrintDirectory ( TIFF * , FILE * , long )` |
| [`image\tiff\TIFFRGBAImageBegin`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L491) | `extern int TIFFRGBAImageBegin ( TIFFRGBAImage * , TIFF * , int , char [ 1024 ] )` |
| [`image\tiff\TIFFRGBAImageEnd`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L494) | `extern void TIFFRGBAImageEnd ( TIFFRGBAImage * )` |
| [`image\tiff\TIFFRGBAImageGet`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L492) | `extern int TIFFRGBAImageGet ( TIFFRGBAImage * , uint32_t * , uint32_t , uint32_t )` |
| [`image\tiff\TIFFRGBAImageOK`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L490) | `extern int TIFFRGBAImageOK ( TIFF * , char [ 1024 ] )` |
| [`image\tiff\TIFFRasterScanlineSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L400) | `extern tmsize_t TIFFRasterScanlineSize ( TIFF * tif )` |
| [`image\tiff\TIFFRasterScanlineSize64`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L399) | `extern uint64_t TIFFRasterScanlineSize64 ( TIFF * tif )` |
| [`image\tiff\TIFFRawStripSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L404) | `extern tmsize_t TIFFRawStripSize ( TIFF * tif , uint32_t strip )` |
| [`image\tiff\TIFFRawStripSize64`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L403) | `extern uint64_t TIFFRawStripSize64 ( TIFF * tif , uint32_t strip )` |
| [`image\tiff\TIFFReadBufferSetup`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L440) | `extern int TIFFReadBufferSetup ( TIFF * tif , void * bp , tmsize_t size )` |
| [`image\tiff\TIFFReadCustomDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L393) | `extern int TIFFReadCustomDirectory ( TIFF * tif , toff_t diroff , const TIFFFieldArray * infoarray )` |
| [`image\tiff\TIFFReadDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L392) | `extern int TIFFReadDirectory ( TIFF * tif )` |
| [`image\tiff\TIFFReadEXIFDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L395) | `extern int TIFFReadEXIFDirectory ( TIFF * tif , toff_t diroff )` |
| [`image\tiff\TIFFReadEncodedStrip`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L568) | `extern tmsize_t TIFFReadEncodedStrip ( TIFF * tif , uint32_t strip , void * buf , tmsize_t size )` |
| [`image\tiff\TIFFReadEncodedTile`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L572) | `extern tmsize_t TIFFReadEncodedTile ( TIFF * tif , uint32_t tile , void * buf , tmsize_t size )` |
| [`image\tiff\TIFFReadFromUserBuffer`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L576) | `extern int TIFFReadFromUserBuffer ( TIFF * tif , uint32_t strile , void * inbuf , tmsize_t insize , void * outbuf , tmsize_t outsize )` |
| [`image\tiff\TIFFReadGPSDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L396) | `extern int TIFFReadGPSDirectory ( TIFF * tif , toff_t diroff )` |
| [`image\tiff\TIFFReadRGBAImage`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L479) | `extern int TIFFReadRGBAImage ( TIFF * , uint32_t , uint32_t , uint32_t * , int )` |
| [`image\tiff\TIFFReadRGBAImageOriented`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L480) | `extern int TIFFReadRGBAImageOriented ( TIFF * , uint32_t , uint32_t , uint32_t * , int , int )` |
| [`image\tiff\TIFFReadRGBAStrip`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L484) | `extern int TIFFReadRGBAStrip ( TIFF * , uint32_t , uint32_t * )` |
| [`image\tiff\TIFFReadRGBAStripExt`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L486) | `extern int TIFFReadRGBAStripExt ( TIFF * , uint32_t , uint32_t * , int stop_on_error )` |
| [`image\tiff\TIFFReadRGBATile`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L485) | `extern int TIFFReadRGBATile ( TIFF * , uint32_t , uint32_t , uint32_t * )` |
| [`image\tiff\TIFFReadRGBATileExt`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L488) | `extern int TIFFReadRGBATileExt ( TIFF * , uint32_t , uint32_t , uint32_t * , int stop_on_error )` |
| [`image\tiff\TIFFReadRawStrip`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L570) | `extern tmsize_t TIFFReadRawStrip ( TIFF * tif , uint32_t strip , void * buf , tmsize_t size )` |
| [`image\tiff\TIFFReadRawTile`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L574) | `extern tmsize_t TIFFReadRawTile ( TIFF * tif , uint32_t tile , void * buf , tmsize_t size )` |
| [`image\tiff\TIFFReadScanline`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L475) | `extern int TIFFReadScanline ( TIFF * tif , void * buf , uint32_t row , uint16_t sample )` |
| [`image\tiff\TIFFReadTile`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L562) | `extern tmsize_t TIFFReadTile ( TIFF * tif , void * buf , uint32_t x , uint32_t y , uint32_t z , uint16_t s )` |
| [`image\tiff\TIFFRegisterCODEC`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L317) | `extern TIFFCodec * TIFFRegisterCODEC ( uint16_t , const char * , TIFFInitMethod )` |
| [`image\tiff\TIFFReverseBits`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L602) | `extern void TIFFReverseBits ( uint8_t * cp , tmsize_t n )` |
| [`image\tiff\TIFFRewriteDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L459) | `extern int TIFFRewriteDirectory ( TIFF * )` |
| [`image\tiff\TIFFScanlineSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L398) | `extern tmsize_t TIFFScanlineSize ( TIFF * tif )` |
| [`image\tiff\TIFFScanlineSize64`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L397) | `extern uint64_t TIFFScanlineSize64 ( TIFF * tif )` |
| [`image\tiff\TIFFSetClientInfo`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L382) | `extern void TIFFSetClientInfo ( TIFF * , void * , const char * )` |
| [`image\tiff\TIFFSetClientdata`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L418) | `extern thandle_t TIFFSetClientdata ( TIFF * , thandle_t )` |
| [`image\tiff\TIFFSetDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L450) | `extern int TIFFSetDirectory ( TIFF * , tdir_t )` |
| [`image\tiff\TIFFSetErrorHandler`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L506) | `extern TIFFErrorHandler TIFFSetErrorHandler ( TIFFErrorHandler )` |
| [`image\tiff\TIFFSetErrorHandlerExt`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L507) | `extern TIFFErrorHandlerExt TIFFSetErrorHandlerExt ( TIFFErrorHandlerExt )` |
| [`image\tiff\TIFFSetField`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L453) | `extern int TIFFSetField ( TIFF * , uint32_t , ... )` |
| [`image\tiff\TIFFSetFileName`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L497) | `extern const char * TIFFSetFileName ( TIFF * , const char * )` |
| [`image\tiff\TIFFSetFileno`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L416) | `extern int TIFFSetFileno ( TIFF * , int )` |
| [`image\tiff\TIFFSetMode`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L420) | `extern int TIFFSetMode ( TIFF * , int )` |
| [`image\tiff\TIFFSetSubDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L451) | `extern int TIFFSetSubDirectory ( TIFF * , uint64_t )` |
| [`image\tiff\TIFFSetTagExtender`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L556) | `extern TIFFExtendProc TIFFSetTagExtender ( TIFFExtendProc )` |
| [`image\tiff\TIFFSetWarningHandler`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L508) | `extern TIFFErrorHandler TIFFSetWarningHandler ( TIFFErrorHandler )` |
| [`image\tiff\TIFFSetWarningHandlerExt`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L509) | `extern TIFFErrorHandlerExt TIFFSetWarningHandlerExt ( TIFFErrorHandlerExt )` |
| [`image\tiff\TIFFSetWriteOffset`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L590) | `extern void TIFFSetWriteOffset ( TIFF * tif , toff_t off )` |
| [`image\tiff\TIFFSetupStrips`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L442) | `extern int TIFFSetupStrips ( TIFF * )` |
| [`image\tiff\TIFFStripSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L402) | `extern tmsize_t TIFFStripSize ( TIFF * tif )` |
| [`image\tiff\TIFFStripSize64`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L401) | `extern uint64_t TIFFStripSize64 ( TIFF * tif )` |
| [`image\tiff\TIFFSwabArrayOfDouble`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L601) | `extern void TIFFSwabArrayOfDouble ( double * dp , tmsize_t n )` |
| [`image\tiff\TIFFSwabArrayOfFloat`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L600) | `extern void TIFFSwabArrayOfFloat ( float * fp , tmsize_t n )` |
| [`image\tiff\TIFFSwabArrayOfLong`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L598) | `extern void TIFFSwabArrayOfLong ( uint32_t * lp , tmsize_t n )` |
| [`image\tiff\TIFFSwabArrayOfLong8`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L599) | `extern void TIFFSwabArrayOfLong8 ( uint64_t * lp , tmsize_t n )` |
| [`image\tiff\TIFFSwabArrayOfShort`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L596) | `extern void TIFFSwabArrayOfShort ( uint16_t * wp , tmsize_t n )` |
| [`image\tiff\TIFFSwabArrayOfTriples`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L597) | `extern void TIFFSwabArrayOfTriples ( uint8_t * tp , tmsize_t n )` |
| [`image\tiff\TIFFSwabDouble`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L595) | `extern void TIFFSwabDouble ( double * )` |
| [`image\tiff\TIFFSwabFloat`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L594) | `extern void TIFFSwabFloat ( float * )` |
| [`image\tiff\TIFFSwabLong`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L592) | `extern void TIFFSwabLong ( uint32_t * )` |
| [`image\tiff\TIFFSwabLong8`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L593) | `extern void TIFFSwabLong8 ( uint64_t * )` |
| [`image\tiff\TIFFSwabShort`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L591) | `extern void TIFFSwabShort ( uint16_t * )` |
| [`image\tiff\TIFFTileRowSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L408) | `extern tmsize_t TIFFTileRowSize ( TIFF * tif )` |
| [`image\tiff\TIFFTileRowSize64`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L407) | `extern uint64_t TIFFTileRowSize64 ( TIFF * tif )` |
| [`image\tiff\TIFFTileSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L410) | `extern tmsize_t TIFFTileSize ( TIFF * tif )` |
| [`image\tiff\TIFFTileSize64`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L409) | `extern uint64_t TIFFTileSize64 ( TIFF * tif )` |
| [`image\tiff\TIFFUnRegisterCODEC`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L318) | `extern void TIFFUnRegisterCODEC ( TIFFCodec * )` |
| [`image\tiff\TIFFUnlinkDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L452) | `extern int TIFFUnlinkDirectory ( TIFF * , tdir_t )` |
| [`image\tiff\TIFFUnsetField`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L455) | `extern int TIFFUnsetField ( TIFF * , uint32_t )` |
| [`image\tiff\TIFFVGetField`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L389) | `extern int TIFFVGetField ( TIFF * tif , uint32_t tag , va_list ap )` |
| [`image\tiff\TIFFVGetFieldDefaulted`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L391) | `extern int TIFFVGetFieldDefaulted ( TIFF * tif , uint32_t tag , va_list ap )` |
| [`image\tiff\TIFFVSetField`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L454) | `extern int TIFFVSetField ( TIFF * , uint32_t , va_list )` |
| [`image\tiff\TIFFVStripSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L406) | `extern tmsize_t TIFFVStripSize ( TIFF * tif , uint32_t nrows )` |
| [`image\tiff\TIFFVStripSize64`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L405) | `extern uint64_t TIFFVStripSize64 ( TIFF * tif , uint32_t nrows )` |
| [`image\tiff\TIFFVTileSize`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L412) | `extern tmsize_t TIFFVTileSize ( TIFF * tif , uint32_t nrows )` |
| [`image\tiff\TIFFVTileSize64`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L411) | `extern uint64_t TIFFVTileSize64 ( TIFF * tif , uint32_t nrows )` |
| [`image\tiff\TIFFWarning`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L502) | `extern void TIFFWarning ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )` |
| [`image\tiff\TIFFWarningExt`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L504) | `extern void TIFFWarningExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )` |
| [`image\tiff\TIFFWarningExtR`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L511) | `extern void TIFFWarningExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )` |
| [`image\tiff\TIFFWriteBufferSetup`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L441) | `extern int TIFFWriteBufferSetup ( TIFF * tif , void * bp , tmsize_t size )` |
| [`image\tiff\TIFFWriteCheck`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L443) | `extern int TIFFWriteCheck ( TIFF * , int , const char * )` |
| [`image\tiff\TIFFWriteCustomDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L457) | `extern int TIFFWriteCustomDirectory ( TIFF * , uint64_t * )` |
| [`image\tiff\TIFFWriteDirectory`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L456) | `extern int TIFFWriteDirectory ( TIFF * )` |
| [`image\tiff\TIFFWriteEncodedStrip`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L579) | `extern tmsize_t TIFFWriteEncodedStrip ( TIFF * tif , uint32_t strip , void * data , tmsize_t cc )` |
| [`image\tiff\TIFFWriteEncodedTile`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L583) | `extern tmsize_t TIFFWriteEncodedTile ( TIFF * tif , uint32_t tile , void * data , tmsize_t cc )` |
| [`image\tiff\TIFFWriteRawStrip`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L581) | `extern tmsize_t TIFFWriteRawStrip ( TIFF * tif , uint32_t strip , void * data , tmsize_t cc )` |
| [`image\tiff\TIFFWriteRawTile`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L585) | `extern tmsize_t TIFFWriteRawTile ( TIFF * tif , uint32_t tile , void * data , tmsize_t cc )` |
| [`image\tiff\TIFFWriteScanline`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L477) | `extern int TIFFWriteScanline ( TIFF * tif , void * buf , uint32_t row , uint16_t sample )` |
| [`image\tiff\TIFFWriteTile`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L564) | `extern tmsize_t TIFFWriteTile ( TIFF * tif , void * buf , uint32_t x , uint32_t y , uint32_t z , uint16_t s )` |
| [`image\tiff\TIFFXYZToRGB`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L641) | `extern void TIFFXYZToRGB ( TIFFCIELabToRGB * , float , float , float , uint32_t * , uint32_t * , uint32_t * )` |
| [`image\tiff\TIFFYCbCrToRGBInit`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L644) | `extern int TIFFYCbCrToRGBInit ( TIFFYCbCrToRGB * , float * , float * )` |
| [`image\tiff\TIFFYCbCrtoRGB`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L645) | `extern void TIFFYCbCrtoRGB ( TIFFYCbCrToRGB * , uint32_t , int32_t , int32_t , uint32_t * , uint32_t * , uint32_t * )` |
| [`image\tiff\XYZtoRGB24`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L618) | `extern void XYZtoRGB24 ( float * , uint8_t * )` |
| [`image\tiff\uv_decode`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L619) | `extern int uv_decode ( double * , double * , int )` |
| [`image\tiff\uv_encode`](../../third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L631) | `extern int uv_encode ( double , double , int )` |

[Все группы операторов](../operators.ru.md)
