# TIFF images

TIFF images — the LibTIFF library.

[All operator groups](../operators.en.md)

Group: `image\tiff`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibTIFF | [Help](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx) | [Adapters](../../docs/core_catalog/bindings/knowledge_extra_libtiff.lm3) | Read and write TIFF data and use its color-space conversion helpers. |

## Contents

- [Image reading](#purpose-read)
- [Image writing](#purpose-write)
- [Directories, tags and metadata](#purpose-directories)
- [Tiles, strips and sizes](#purpose-tiles)
- [Colors and conversions](#purpose-colors)
- [Files, memory and diagnostics](#purpose-resources)

<a id="purpose-read"></a>
## Image reading

Read TIFF by scanlines, strips or tiles according to the file layout. Choose the matching reader and supply a suitably sized buffer; RGBA helpers additionally convert the representation.

<a id="family-read-whole"></a>
### Obtaining an RGBA image

- `image\tiff\TIFFReadRGBAImage`
- `image\tiff\TIFFReadRGBAImageOriented`
- `image\tiff\TIFFReadRGBAStrip`
- `image\tiff\TIFFReadRGBAStripExt`
- `image\tiff\TIFFReadRGBATile`
- `image\tiff\TIFFReadRGBATileExt`

<a id="family-read-tiles"></a>
### Reading tiles

- `image\tiff\TIFFIsTiled`
- `image\tiff\TIFFReadEncodedTile`
- `image\tiff\TIFFReadRawTile`
- `image\tiff\TIFFReadTile`

<a id="family-read-strips"></a>
### Reading strips

- `image\tiff\TIFFReadEncodedStrip`
- `image\tiff\TIFFReadRawStrip`

<a id="family-read-lines"></a>
### Scanlines and input buffers

- `image\tiff\TIFFGetReadProc`
- `image\tiff\TIFFRasterScanlineSize`
- `image\tiff\TIFFRasterScanlineSize64`
- `image\tiff\TIFFReadBufferSetup`
- `image\tiff\TIFFReadFromUserBuffer`
- `image\tiff\TIFFReadScanline`

<a id="family-read-directory"></a>
### Selecting a directory to read

- `image\tiff\TIFFReadCustomDirectory`
- `image\tiff\TIFFReadDirectory`
- `image\tiff\TIFFReadEXIFDirectory`
- `image\tiff\TIFFReadGPSDirectory`

<a id="family-read-chromaticity"></a>
### Chromaticity decoding

- `image\tiff\uv_decode`

<a id="purpose-write"></a>
## Image writing

Before writing, set dimensions, sample types and data organization through tags. Then write scanlines, strips or tiles in that representation and finish the image directory.

<a id="family-write-tiles"></a>
### Writing tiles

- `image\tiff\TIFFWriteEncodedTile`
- `image\tiff\TIFFWriteRawTile`
- `image\tiff\TIFFWriteTile`

<a id="family-write-strips"></a>
### Writing strips

- `image\tiff\TIFFWriteEncodedStrip`
- `image\tiff\TIFFWriteRawStrip`

<a id="family-write-lines"></a>
### Scanlines and output buffers

- `image\tiff\TIFFGetWriteProc`
- `image\tiff\TIFFWriteBufferSetup`
- `image\tiff\TIFFWriteScanline`

<a id="family-write-directory"></a>
### Writing an image directory

- `image\tiff\TIFFRewriteDirectory`
- `image\tiff\TIFFWriteCustomDirectory`
- `image\tiff\TIFFWriteDirectory`

<a id="family-write-finish"></a>
### Write checks and flushing

- `image\tiff\TIFFFlush`
- `image\tiff\TIFFFlushData`
- `image\tiff\TIFFSetWriteOffset`
- `image\tiff\TIFFWriteCheck`

<a id="family-write-chromaticity"></a>
### Chromaticity encoding

- `image\tiff\uv_encode`

<a id="purpose-directories"></a>
## Directories, tags and metadata

A TIFF directory holds one image’s tags and references to its data. Switching directories selects another image; tag operations read and change dimensions, format and additional properties.

<a id="family-directories-tags"></a>
### Reading and changing tags

- `image\tiff\TIFFAccessTagMethods`
- `image\tiff\TIFFFieldDataType`
- `image\tiff\TIFFFieldIsAnonymous`
- `image\tiff\TIFFFieldName`
- `image\tiff\TIFFFieldPassCount`
- `image\tiff\TIFFFieldSetGetCountSize`
- `image\tiff\TIFFFieldSetGetSize`
- `image\tiff\TIFFFieldTag`
- `image\tiff\TIFFFieldWithName`
- `image\tiff\TIFFFieldWithTag`
- `image\tiff\TIFFFindField`
- `image\tiff\TIFFGetField`
- `image\tiff\TIFFGetFieldDefaulted`
- `image\tiff\TIFFGetTagListCount`
- `image\tiff\TIFFGetTagListEntry`
- `image\tiff\TIFFMergeFieldInfo`
- `image\tiff\TIFFOpenOptionsSetWarnAboutUnknownTags`
- `image\tiff\TIFFSetField`
- `image\tiff\TIFFSetTagExtender`
- `image\tiff\TIFFUnsetField`
- `image\tiff\TIFFVGetField`
- `image\tiff\TIFFVGetFieldDefaulted`
- `image\tiff\TIFFVSetField`
- `image\tiff\TIFFFieldReadCount`
- `image\tiff\TIFFFieldWriteCount`

<a id="family-directories-directories"></a>
### Directory navigation and layout

- `image\tiff\TIFFCheckpointDirectory`
- `image\tiff\TIFFCreateCustomDirectory`
- `image\tiff\TIFFCreateDirectory`
- `image\tiff\TIFFCreateEXIFDirectory`
- `image\tiff\TIFFCreateGPSDirectory`
- `image\tiff\TIFFCurrentDirOffset`
- `image\tiff\TIFFCurrentDirectory`
- `image\tiff\TIFFFreeDirectory`
- `image\tiff\TIFFGetStrileOffset`
- `image\tiff\TIFFGetStrileOffsetWithErr`
- `image\tiff\TIFFLastDirectory`
- `image\tiff\TIFFPrintDirectory`
- `image\tiff\TIFFSetDirectory`
- `image\tiff\TIFFSetSubDirectory`
- `image\tiff\TIFFUnlinkDirectory`

<a id="family-directories-striles"></a>
### Strip and tile tables

- `image\tiff\TIFFDeferStrileArrayWriting`
- `image\tiff\TIFFForceStrileArrayWriting`
- `image\tiff\TIFFGetStrileByteCount`
- `image\tiff\TIFFGetStrileByteCountWithErr`

<a id="purpose-tiles"></a>
## Tiles, strips and sizes

A strip covers successive rows; a tile covers a rectangular region. Derive buffer sizes and part indices from the current image tags; size functions suffixed 64 return a 64-bit quantity.

- `image\tiff\TIFFCheckTile`
- `image\tiff\TIFFComputeStrip`
- `image\tiff\TIFFComputeTile`
- `image\tiff\TIFFCurrentRow`
- `image\tiff\TIFFCurrentStrip`
- `image\tiff\TIFFCurrentTile`
- `image\tiff\TIFFDefaultStripSize`
- `image\tiff\TIFFDefaultTileSize`
- `image\tiff\TIFFGetSizeProc`
- `image\tiff\TIFFNumberOfDirectories`
- `image\tiff\TIFFNumberOfStrips`
- `image\tiff\TIFFNumberOfTiles`
- `image\tiff\TIFFRawStripSize`
- `image\tiff\TIFFRawStripSize64`
- `image\tiff\TIFFScanlineSize`
- `image\tiff\TIFFScanlineSize64`
- `image\tiff\TIFFSetupStrips`
- `image\tiff\TIFFStripSize`
- `image\tiff\TIFFStripSize64`
- `image\tiff\TIFFTileRowSize`
- `image\tiff\TIFFTileRowSize64`
- `image\tiff\TIFFTileSize`
- `image\tiff\TIFFTileSize64`
- `image\tiff\TIFFVStripSize`
- `image\tiff\TIFFVStripSize64`
- `image\tiff\TIFFVTileSize`
- `image\tiff\TIFFVTileSize64`

<a id="purpose-colors"></a>
## Colors and conversions

Color helpers convert TIFF samples among RGB, YCbCr, CIELab and LogL/LogLuv representations. Conversion settings must match the tags and source sample type.

- `image\tiff\TIFFCIELabToRGBInit`
- `image\tiff\TIFFCIELabToXYZ`
- `image\tiff\TIFFRGBAImageBegin`
- `image\tiff\TIFFRGBAImageEnd`
- `image\tiff\TIFFRGBAImageGet`
- `image\tiff\TIFFRGBAImageOK`
- `image\tiff\TIFFReverseBits`
- `image\tiff\TIFFSwabArrayOfDouble`
- `image\tiff\TIFFSwabArrayOfFloat`
- `image\tiff\TIFFSwabArrayOfLong`
- `image\tiff\TIFFSwabArrayOfLong8`
- `image\tiff\TIFFSwabArrayOfShort`
- `image\tiff\TIFFSwabArrayOfTriples`
- `image\tiff\TIFFSwabDouble`
- `image\tiff\TIFFSwabFloat`
- `image\tiff\TIFFSwabLong`
- `image\tiff\TIFFSwabLong8`
- `image\tiff\TIFFSwabShort`
- `image\tiff\TIFFXYZToRGB`
- `image\tiff\TIFFYCbCrToRGBInit`
- `image\tiff\TIFFYCbCrtoRGB`
- `image\tiff\XYZtoRGB24`
- `image\tiff\LogL10fromY`
- `image\tiff\LogL10toY`
- `image\tiff\LogL16fromY`
- `image\tiff\LogL16toY`
- `image\tiff\LogLuv24fromXYZ`
- `image\tiff\LogLuv24toXYZ`
- `image\tiff\LogLuv32fromXYZ`
- `image\tiff\LogLuv32toXYZ`

<a id="example-capi_a5bc24f63861b7ce"></a>
### Example: `image\tiff\LogL10toY`

The reserved zero LogL10 sample converts to zero luminance.

```lmx
Examples:
    usage:
        int: arg1 0
        return: double
        run:
            return: C99Direct_capi_a5bc24f63861b7ce\invoke(arg1 := arg1)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | `0` — Encoded ten-bit luminance sample. |

Conditions of this example:

- Admit a build with the public LogLuv helper exported; a static internal-only configuration cannot satisfy this binding.

The example check expects: `0.0`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx#L57)

<a id="purpose-resources"></a>
## Files, memory and diagnostics

Open a TIFF file by path or through supplied I/O methods. Its context holds processing and diagnostic settings; close it after all image operations are complete.

<a id="family-resources-open"></a>
### Opening, closing and configuring files

- `image\tiff\TIFFCleanup`
- `image\tiff\TIFFClientOpen`
- `image\tiff\TIFFClientOpenExt`
- `image\tiff\TIFFClientdata`
- `image\tiff\TIFFClose`
- `image\tiff\TIFFFdOpen`
- `image\tiff\TIFFFdOpenExt`
- `image\tiff\TIFFFileName`
- `image\tiff\TIFFFileno`
- `image\tiff\TIFFGetClientInfo`
- `image\tiff\TIFFGetCloseProc`
- `image\tiff\TIFFGetMode`
- `image\tiff\TIFFOpen`
- `image\tiff\TIFFOpenExt`
- `image\tiff\TIFFOpenOptionsAlloc`
- `image\tiff\TIFFOpenOptionsFree`
- `image\tiff\TIFFOpenOptionsSetErrorHandlerExtR`
- `image\tiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc`
- `image\tiff\TIFFOpenOptionsSetMaxSingleMemAlloc`
- `image\tiff\TIFFOpenOptionsSetWarningHandlerExtR`
- `image\tiff\TIFFOpenW`
- `image\tiff\TIFFOpenWExt`
- `image\tiff\TIFFSetClientInfo`
- `image\tiff\TIFFSetClientdata`
- `image\tiff\TIFFSetFileName`
- `image\tiff\TIFFSetFileno`
- `image\tiff\TIFFSetMode`

<a id="family-resources-diagnostics"></a>
### Diagnostics and library information

- `image\tiff\TIFFError`
- `image\tiff\TIFFErrorExt`
- `image\tiff\TIFFErrorExtR`
- `image\tiff\TIFFFindCODEC`
- `image\tiff\TIFFGetConfiguredCODECs`
- `image\tiff\TIFFGetVersion`
- `image\tiff\TIFFIsCODECConfigured`
- `image\tiff\TIFFRegisterCODEC`
- `image\tiff\TIFFSetErrorHandler`
- `image\tiff\TIFFSetErrorHandlerExt`
- `image\tiff\TIFFSetWarningHandler`
- `image\tiff\TIFFSetWarningHandlerExt`
- `image\tiff\TIFFUnRegisterCODEC`
- `image\tiff\TIFFWarning`
- `image\tiff\TIFFWarningExt`
- `image\tiff\TIFFWarningExtR`

<a id="family-resources-format"></a>
### Sample representation and byte order

- `image\tiff\TIFFDataWidth`
- `image\tiff\TIFFGetBitRevTable`
- `image\tiff\TIFFGetMaxCompressionRatio`
- `image\tiff\TIFFIsBigEndian`
- `image\tiff\TIFFIsBigTIFF`
- `image\tiff\TIFFIsByteSwapped`
- `image\tiff\TIFFIsMSB2LSB`
- `image\tiff\TIFFIsUpSampled`

<a id="family-resources-file-access"></a>
### File-access callbacks

- `image\tiff\TIFFGetMapFileProc`
- `image\tiff\TIFFGetSeekProc`
- `image\tiff\TIFFGetUnmapFileProc`

[All operator groups](../operators.en.md)
