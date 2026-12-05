# Изображения TIFF

Изображения TIFF — библиотека LibTIFF.

[Все группы операторов](../operators.ru.md)

Группа: `image\tiff`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| LibTIFF | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3) | [Каталог](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx) |

## Содержание

- [Чтение изображений](#purpose-read)
- [Запись изображений](#purpose-write)
- [Каталоги, теги и метаданные](#purpose-directories)
- [Плитки, полосы и размеры](#purpose-tiles)
- [Цвета и преобразования](#purpose-colors)
- [Файлы, память и диагностика](#purpose-resources)

<a id="purpose-read"></a>
## Чтение изображений

- [`image\tiff\TIFFFieldReadCount`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L102)
- [`image\tiff\TIFFGetReadProc`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L130)
- [`image\tiff\TIFFIsTiled`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L148)
- [`image\tiff\TIFFRasterScanlineSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L173)
- [`image\tiff\TIFFRasterScanlineSize64`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L174)
- [`image\tiff\TIFFReadBufferSetup`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L177)
- [`image\tiff\TIFFReadCustomDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L178)
- [`image\tiff\TIFFReadDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L179)
- [`image\tiff\TIFFReadEXIFDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L180)
- [`image\tiff\TIFFReadEncodedStrip`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L181)
- [`image\tiff\TIFFReadEncodedTile`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L182)
- [`image\tiff\TIFFReadFromUserBuffer`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L183)
- [`image\tiff\TIFFReadGPSDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L184)
- [`image\tiff\TIFFReadRGBAImage`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L185)
- [`image\tiff\TIFFReadRGBAImageOriented`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L186)
- [`image\tiff\TIFFReadRGBAStrip`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L187)
- [`image\tiff\TIFFReadRGBAStripExt`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L188)
- [`image\tiff\TIFFReadRGBATile`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L189)
- [`image\tiff\TIFFReadRGBATileExt`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L190)
- [`image\tiff\TIFFReadRawStrip`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L191)
- [`image\tiff\TIFFReadRawTile`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L192)
- [`image\tiff\TIFFReadScanline`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L193)
- [`image\tiff\TIFFReadTile`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L194)
- [`image\tiff\uv_decode`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L277)

<a id="purpose-write"></a>
## Запись изображений

- [`image\tiff\TIFFFieldWriteCount`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L108)
- [`image\tiff\TIFFFlush`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L113)
- [`image\tiff\TIFFFlushData`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L114)
- [`image\tiff\TIFFGetWriteProc`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L141)
- [`image\tiff\TIFFRewriteDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L198)
- [`image\tiff\TIFFSetWriteOffset`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L215)
- [`image\tiff\TIFFWriteBufferSetup`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L251)
- [`image\tiff\TIFFWriteCheck`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L252)
- [`image\tiff\TIFFWriteCustomDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L253)
- [`image\tiff\TIFFWriteDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L254)
- [`image\tiff\TIFFWriteEncodedStrip`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L255)
- [`image\tiff\TIFFWriteEncodedTile`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L256)
- [`image\tiff\TIFFWriteRawStrip`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L257)
- [`image\tiff\TIFFWriteRawTile`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L258)
- [`image\tiff\TIFFWriteScanline`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L259)
- [`image\tiff\TIFFWriteTile`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L260)
- [`image\tiff\uv_encode`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L278)

<a id="purpose-directories"></a>
## Каталоги, теги и метаданные

- [`image\tiff\TIFFAccessTagMethods`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L63)
- [`image\tiff\TIFFCheckpointDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L67)
- [`image\tiff\TIFFCreateCustomDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L76)
- [`image\tiff\TIFFCreateDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L77)
- [`image\tiff\TIFFCreateEXIFDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L78)
- [`image\tiff\TIFFCreateGPSDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L79)
- [`image\tiff\TIFFCurrentDirOffset`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L80)
- [`image\tiff\TIFFCurrentDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L81)
- [`image\tiff\TIFFDeferStrileArrayWriting`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L88)
- [`image\tiff\TIFFFieldDataType`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L98)
- [`image\tiff\TIFFFieldIsAnonymous`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L99)
- [`image\tiff\TIFFFieldName`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L100)
- [`image\tiff\TIFFFieldPassCount`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L101)
- [`image\tiff\TIFFFieldSetGetCountSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L103)
- [`image\tiff\TIFFFieldSetGetSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L104)
- [`image\tiff\TIFFFieldTag`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L105)
- [`image\tiff\TIFFFieldWithName`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L106)
- [`image\tiff\TIFFFieldWithTag`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L107)
- [`image\tiff\TIFFFindField`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L112)
- [`image\tiff\TIFFForceStrileArrayWriting`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L115)
- [`image\tiff\TIFFFreeDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L116)
- [`image\tiff\TIFFGetField`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L123)
- [`image\tiff\TIFFGetFieldDefaulted`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L124)
- [`image\tiff\TIFFGetStrileByteCount`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L133)
- [`image\tiff\TIFFGetStrileByteCountWithErr`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L134)
- [`image\tiff\TIFFGetStrileOffset`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L135)
- [`image\tiff\TIFFGetStrileOffsetWithErr`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L136)
- [`image\tiff\TIFFGetTagListCount`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L137)
- [`image\tiff\TIFFGetTagListEntry`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L138)
- [`image\tiff\TIFFLastDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L150)
- [`image\tiff\TIFFMergeFieldInfo`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L152)
- [`image\tiff\TIFFOpenOptionsSetWarnAboutUnknownTags`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L163)
- [`image\tiff\TIFFPrintDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L167)
- [`image\tiff\TIFFSetDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L204)
- [`image\tiff\TIFFSetField`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L207)
- [`image\tiff\TIFFSetSubDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L211)
- [`image\tiff\TIFFSetTagExtender`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L212)
- [`image\tiff\TIFFUnlinkDirectory`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L236)
- [`image\tiff\TIFFUnsetField`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L238)
- [`image\tiff\TIFFVGetField`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L239)
- [`image\tiff\TIFFVGetFieldDefaulted`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L240)
- [`image\tiff\TIFFVSetField`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L242)

<a id="purpose-tiles"></a>
## Плитки, полосы и размеры

- [`image\tiff\TIFFCheckTile`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L66)
- [`image\tiff\TIFFComputeStrip`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L74)
- [`image\tiff\TIFFComputeTile`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L75)
- [`image\tiff\TIFFCurrentRow`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L82)
- [`image\tiff\TIFFCurrentStrip`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L83)
- [`image\tiff\TIFFCurrentTile`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L84)
- [`image\tiff\TIFFDefaultStripSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L86)
- [`image\tiff\TIFFDefaultTileSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L87)
- [`image\tiff\TIFFGetSizeProc`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L132)
- [`image\tiff\TIFFNumberOfDirectories`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L153)
- [`image\tiff\TIFFNumberOfStrips`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L154)
- [`image\tiff\TIFFNumberOfTiles`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L155)
- [`image\tiff\TIFFRawStripSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L175)
- [`image\tiff\TIFFRawStripSize64`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L176)
- [`image\tiff\TIFFScanlineSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L199)
- [`image\tiff\TIFFScanlineSize64`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L200)
- [`image\tiff\TIFFSetupStrips`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L216)
- [`image\tiff\TIFFStripSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L218)
- [`image\tiff\TIFFStripSize64`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L219)
- [`image\tiff\TIFFTileRowSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L231)
- [`image\tiff\TIFFTileRowSize64`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L232)
- [`image\tiff\TIFFTileSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L233)
- [`image\tiff\TIFFTileSize64`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L234)
- [`image\tiff\TIFFVStripSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L244)
- [`image\tiff\TIFFVStripSize64`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L245)
- [`image\tiff\TIFFVTileSize`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L246)
- [`image\tiff\TIFFVTileSize64`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L247)

<a id="purpose-colors"></a>
## Цвета и преобразования

- [`image\tiff\TIFFCIELabToRGBInit`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L64)
- [`image\tiff\TIFFCIELabToXYZ`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L65)
- [`image\tiff\TIFFRGBAImageBegin`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L169)
- [`image\tiff\TIFFRGBAImageEnd`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L170)
- [`image\tiff\TIFFRGBAImageGet`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L171)
- [`image\tiff\TIFFRGBAImageOK`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L172)
- [`image\tiff\TIFFReverseBits`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L197)
- [`image\tiff\TIFFSwabArrayOfDouble`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L220)
- [`image\tiff\TIFFSwabArrayOfFloat`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L221)
- [`image\tiff\TIFFSwabArrayOfLong`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L222)
- [`image\tiff\TIFFSwabArrayOfLong8`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L223)
- [`image\tiff\TIFFSwabArrayOfShort`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L224)
- [`image\tiff\TIFFSwabArrayOfTriples`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L225)
- [`image\tiff\TIFFSwabDouble`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L226)
- [`image\tiff\TIFFSwabFloat`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L227)
- [`image\tiff\TIFFSwabLong`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L228)
- [`image\tiff\TIFFSwabLong8`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L229)
- [`image\tiff\TIFFSwabShort`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L230)
- [`image\tiff\TIFFXYZToRGB`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L261)
- [`image\tiff\TIFFYCbCrToRGBInit`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L262)
- [`image\tiff\TIFFYCbCrtoRGB`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L263)
- [`image\tiff\XYZtoRGB24`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L265)

<a id="purpose-resources"></a>
## Файлы, память и диагностика

- [`image\tiff\LogL10fromY`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L55)
- [`image\tiff\LogL10toY`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L56)
- [`image\tiff\LogL16fromY`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L57)
- [`image\tiff\LogL16toY`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L58)
- [`image\tiff\LogLuv24fromXYZ`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L59)
- [`image\tiff\LogLuv24toXYZ`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L60)
- [`image\tiff\LogLuv32fromXYZ`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L61)
- [`image\tiff\LogLuv32toXYZ`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L62)
- [`image\tiff\TIFFCleanup`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L68)
- [`image\tiff\TIFFClientOpen`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L69)
- [`image\tiff\TIFFClientOpenExt`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L70)
- [`image\tiff\TIFFClientdata`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L71)
- [`image\tiff\TIFFClose`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L72)
- [`image\tiff\TIFFDataWidth`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L85)
- [`image\tiff\TIFFError`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L89)
- [`image\tiff\TIFFErrorExt`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L90)
- [`image\tiff\TIFFErrorExtR`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L91)
- [`image\tiff\TIFFFdOpen`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L96)
- [`image\tiff\TIFFFdOpenExt`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L97)
- [`image\tiff\TIFFFileName`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L109)
- [`image\tiff\TIFFFileno`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L110)
- [`image\tiff\TIFFFindCODEC`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L111)
- [`image\tiff\TIFFGetBitRevTable`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L119)
- [`image\tiff\TIFFGetClientInfo`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L120)
- [`image\tiff\TIFFGetCloseProc`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L121)
- [`image\tiff\TIFFGetConfiguredCODECs`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L122)
- [`image\tiff\TIFFGetMapFileProc`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L126)
- [`image\tiff\TIFFGetMaxCompressionRatio`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L127)
- [`image\tiff\TIFFGetMode`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L128)
- [`image\tiff\TIFFGetSeekProc`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L131)
- [`image\tiff\TIFFGetUnmapFileProc`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L139)
- [`image\tiff\TIFFGetVersion`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L140)
- [`image\tiff\TIFFIsBigEndian`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L143)
- [`image\tiff\TIFFIsBigTIFF`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L144)
- [`image\tiff\TIFFIsByteSwapped`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L145)
- [`image\tiff\TIFFIsCODECConfigured`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L146)
- [`image\tiff\TIFFIsMSB2LSB`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L147)
- [`image\tiff\TIFFIsUpSampled`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L149)
- [`image\tiff\TIFFOpen`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L156)
- [`image\tiff\TIFFOpenExt`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L157)
- [`image\tiff\TIFFOpenOptionsAlloc`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L158)
- [`image\tiff\TIFFOpenOptionsFree`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L159)
- [`image\tiff\TIFFOpenOptionsSetErrorHandlerExtR`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L160)
- [`image\tiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L161)
- [`image\tiff\TIFFOpenOptionsSetMaxSingleMemAlloc`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L162)
- [`image\tiff\TIFFOpenOptionsSetWarningHandlerExtR`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L164)
- [`image\tiff\TIFFOpenW`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L165)
- [`image\tiff\TIFFOpenWExt`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L166)
- [`image\tiff\TIFFRegisterCODEC`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L196)
- [`image\tiff\TIFFSetClientInfo`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L202)
- [`image\tiff\TIFFSetClientdata`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L203)
- [`image\tiff\TIFFSetErrorHandler`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L205)
- [`image\tiff\TIFFSetErrorHandlerExt`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L206)
- [`image\tiff\TIFFSetFileName`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L208)
- [`image\tiff\TIFFSetFileno`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L209)
- [`image\tiff\TIFFSetMode`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L210)
- [`image\tiff\TIFFSetWarningHandler`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L213)
- [`image\tiff\TIFFSetWarningHandlerExt`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L214)
- [`image\tiff\TIFFUnRegisterCODEC`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L235)
- [`image\tiff\TIFFWarning`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L248)
- [`image\tiff\TIFFWarningExt`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L249)
- [`image\tiff\TIFFWarningExtR`](../../docs/core_catalog/catalog/knowledge_extra_libtiff.lmx#L250)

<a id="example-capi_a5bc24f63861b7ce"></a>
### Пример: `image\tiff\LogL10toY`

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
| `arg1` | `0` — Закодированный десятибитный отсчёт яркости. |

Условия примера:

- Требуется сборка с экспортом публичной вспомогательной функции LogLuv; конфигурация с доступом только к внутренней статической функции для этой привязки не подходит.

В проверке примера ожидается: `0.0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx)

[Все группы операторов](../operators.ru.md)
