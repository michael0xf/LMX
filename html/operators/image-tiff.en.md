# TIFF images

TIFF images — the LibTIFF library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\tiff`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibTIFF | [Help](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L87113) | Read and write TIFF data and use its color-space conversion helpers. |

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

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1` | Open TIFF file. |
| `TIFFReadRGBAImage*`: `arg2`, `arg3`, `arg4` | Width, height and output array of width × height RGBA pixels, one uint32_t per pixel. |
| `TIFFReadRGBAImage`: `arg5`; `TIFFReadRGBAImageOriented`: `arg5`, `arg6` | In the basic variant arg5 stops reading on an error. In Oriented, arg5 selects output orientation and arg6 enables stopping on an error. |
| `TIFFReadRGBAStrip*`: `arg2`, `arg3` | Strip starting row and RGBA output array. |
| `TIFFReadRGBATile*`: `arg2`, `arg3`, `arg4` | Tile starting column, row and RGBA output array. |
| `stop_on_error` | In Ext variants, stops decoding at the first error. |

- [`image\tiff\TIFFReadRGBAImage`](../../docs/core_catalog/bindings/image.lm2#L87955)
- [`image\tiff\TIFFReadRGBAImageOriented`](../../docs/core_catalog/bindings/image.lm2#L87985)
- [`image\tiff\TIFFReadRGBAStrip`](../../docs/core_catalog/bindings/image.lm2#L87763)
- [`image\tiff\TIFFReadRGBAStripExt`](../../docs/core_catalog/bindings/image.lm2#L87794)
- [`image\tiff\TIFFReadRGBATile`](../../docs/core_catalog/bindings/image.lm2#L87940)
- [`image\tiff\TIFFReadRGBATileExt`](../../docs/core_catalog/bindings/image.lm2#L87969)

<a id="family-read-tiles"></a>
### Reading tiles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `tile`; `x`, `y`, `z`, `s` | Tile index, or its origin and sample-plane index for planar channel storage. |
| `buf`, `size` | Output storage and byte limit. ReadEncodedTile decodes the tile; ReadRawTile reads its stored bytes. |

- [`image\tiff\TIFFIsTiled`](../../docs/core_catalog/bindings/image.lm2#L88345)
- [`image\tiff\TIFFReadEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L87860)
- [`image\tiff\TIFFReadRawTile`](../../docs/core_catalog/bindings/image.lm2#L87865)
- [`image\tiff\TIFFReadTile`](../../docs/core_catalog/bindings/image.lm2#L87584)

<a id="family-read-strips"></a>
### Reading strips

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `strip` | Image strip index. |
| `buf`, `size` | Output buffer and byte limit. Encoded decodes a strip; Raw returns stored bytes. |

- [`image\tiff\TIFFReadEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L87824)
- [`image\tiff\TIFFReadRawStrip`](../../docs/core_catalog/bindings/image.lm2#L87829)

<a id="family-read-lines"></a>
### Scanlines and input buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `buf`, `row`, `sample` | One decoded scanline buffer, row index and sample plane. TIFFScanlineSize gives the required row capacity. |
| `bp`, `size` | TIFF input work buffer and byte capacity. |
| `strile`, `inbuf`, `insize`, `outbuf`, `outsize` | Strip/tile index, encoded input and decoding output buffer; both sizes are bytes. |

- [`image\tiff\TIFFGetReadProc`](../../docs/core_catalog/bindings/image.lm2#L88295)
- [`image\tiff\TIFFRasterScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L88555)
- [`image\tiff\TIFFRasterScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L88560)
- [`image\tiff\TIFFReadBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L87470)
- [`image\tiff\TIFFReadFromUserBuffer`](../../docs/core_catalog/bindings/image.lm2#L87810)
- [`image\tiff\TIFFReadScanline`](../../docs/core_catalog/bindings/image.lm2#L87549)

<a id="family-read-directory"></a>
### Selecting a directory to read

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `diroff` | Directory byte offset in the file. TIFFReadDirectory advances to the next directory. |
| `infoarray` | Allowed-tag description for a custom directory. |

- [`image\tiff\TIFFReadCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L88057)
- [`image\tiff\TIFFReadDirectory`](../../docs/core_catalog/bindings/image.lm2#L88565)
- [`image\tiff\TIFFReadEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L88028)
- [`image\tiff\TIFFReadGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L88033)

<a id="family-read-chromaticity"></a>
### Chromaticity decoding

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | Output chromaticity coordinates u′ and v′. |
| `arg3` | Packed chromaticity index to decode. |

- [`image\tiff\uv_decode`](../../docs/core_catalog/bindings/image.lm2#L87430)

<a id="purpose-write"></a>
## Image writing

Before writing, set dimensions, sample types and data organization through tags. Then write scanlines, strips or tiles in that representation and finish the image directory.

<a id="family-write-tiles"></a>
### Writing tiles

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `tile`; `x`, `y`, `z`, `s` | Tile index, or coordinates and sample-plane index. |
| `data`, `cc`; `buf` | Input storage and byte count. WriteEncodedTile compresses samples; WriteRawTile writes already encoded bytes; WriteTile takes a full tile of samples. |

- [`image\tiff\TIFFWriteEncodedTile`](../../docs/core_catalog/bindings/image.lm2#L87878)
- [`image\tiff\TIFFWriteRawTile`](../../docs/core_catalog/bindings/image.lm2#L87883)
- [`image\tiff\TIFFWriteTile`](../../docs/core_catalog/bindings/image.lm2#L87589)

<a id="family-write-strips"></a>
### Writing strips

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `strip` | Strip index to write. |
| `data`, `cc` | Input storage and byte count. Encoded compresses samples; Raw writes already encoded data. |

- [`image\tiff\TIFFWriteEncodedStrip`](../../docs/core_catalog/bindings/image.lm2#L87842)
- [`image\tiff\TIFFWriteRawStrip`](../../docs/core_catalog/bindings/image.lm2#L87847)

<a id="family-write-lines"></a>
### Scanlines and output buffers

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `buf`, `row`, `sample` | Input scanline samples, row index and sample-plane index. |
| `bp`, `size` | TIFF output work buffer and byte capacity. |

- [`image\tiff\TIFFGetWriteProc`](../../docs/core_catalog/bindings/image.lm2#L88320)
- [`image\tiff\TIFFWriteBufferSetup`](../../docs/core_catalog/bindings/image.lm2#L87475)
- [`image\tiff\TIFFWriteScanline`](../../docs/core_catalog/bindings/image.lm2#L87554)

<a id="family-write-directory"></a>
### Writing an image directory

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1` | Open TIFF file with a prepared current directory. |
| `TIFFWriteCustomDirectory`: `arg2` | Output storage for the written directory’s file offset. |

- [`image\tiff\TIFFRewriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L88385)
- [`image\tiff\TIFFWriteCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L88466)
- [`image\tiff\TIFFWriteDirectory`](../../docs/core_catalog/bindings/image.lm2#L88425)

<a id="family-write-finish"></a>
### Write checks and flushing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `off` | New write offset in file bytes. |
| `TIFFWriteCheck`: `arg1`, `arg2`, `arg3` | TIFF file, tiled-writing flag and module name for diagnostics. |

- [`image\tiff\TIFFFlush`](../../docs/core_catalog/bindings/image.lm2#L88540)
- [`image\tiff\TIFFFlushData`](../../docs/core_catalog/bindings/image.lm2#L88545)
- [`image\tiff\TIFFSetWriteOffset`](../../docs/core_catalog/bindings/image.lm2#L88044)
- [`image\tiff\TIFFWriteCheck`](../../docs/core_catalog/bindings/image.lm2#L87244)

<a id="family-write-chromaticity"></a>
### Chromaticity encoding

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | Input chromaticity coordinates u′ and v′. |
| `arg3` | Quantization mode: SGILOGENCODE_NODITHER or a dithering mode. The method returns a packed chromaticity index. |

- [`image\tiff\uv_encode`](../../docs/core_catalog/bindings/image.lm2#L88642)

<a id="purpose-directories"></a>
## Directories, tags and metadata

A TIFF directory holds one image’s tags and references to its data. Switching directories selects another image; tag operations read and change dimensions, format and additional properties.

<a id="family-directories-tags"></a>
### Reading and changing tags

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `TIFFField*`: `arg1` | One TIFF field description; TIFFFieldWithName/WithTag instead takes an open TIFF file. |
| `TIFFFieldWithName`: `arg2`; `TIFFFieldWithTag`: `arg2` | Requested tag name or numeric code. |
| `TIFFFindField`: `arg1`, `arg2`, `arg3` | TIFF file, tag code and data type. |
| `tif`, `tag`; `TIFFSetField`/`TIFFUnsetField`/`TIFFVSetField`: `arg1`, `arg2` | TIFF file and code of the tag to read, write or remove. |
| `varargs`, `ap`; `TIFFVSetField`: `arg3` | Additional tag values or argument list. Get takes output addresses; Set takes values. The tag determines count and types. |
| `TIFFMergeFieldInfo`: `arg1`, `arg2`, `arg3` | TIFF file, custom-tag description array and description count. |
| `TIFFSetTagExtender`: `arg1` | Callback adding tag definitions when TIFF is opened. |
| `TIFFAccessTagMethods`/`TIFFGetTagList*`: `arg1`; `tag_index` | TIFF file; tag_index selects an entry in the extra-tag list. |
| `opts`, `warn_about_unknown_tags` | Open options and whether unknown tags generate warnings. |

- [`image\tiff\TIFFAccessTagMethods`](../../docs/core_catalog/bindings/image.lm2#L88160)
- [`image\tiff\TIFFFieldDataType`](../../docs/core_catalog/bindings/image.lm2#L88215)
- [`image\tiff\TIFFFieldIsAnonymous`](../../docs/core_catalog/bindings/image.lm2#L88220)
- [`image\tiff\TIFFFieldName`](../../docs/core_catalog/bindings/image.lm2#L88225)
- [`image\tiff\TIFFFieldPassCount`](../../docs/core_catalog/bindings/image.lm2#L88230)
- [`image\tiff\TIFFFieldSetGetCountSize`](../../docs/core_catalog/bindings/image.lm2#L88240)
- [`image\tiff\TIFFFieldSetGetSize`](../../docs/core_catalog/bindings/image.lm2#L88245)
- [`image\tiff\TIFFFieldTag`](../../docs/core_catalog/bindings/image.lm2#L88250)
- [`image\tiff\TIFFFieldWithName`](../../docs/core_catalog/bindings/image.lm2#L88441)
- [`image\tiff\TIFFFieldWithTag`](../../docs/core_catalog/bindings/image.lm2#L87601)
- [`image\tiff\TIFFFindField`](../../docs/core_catalog/bindings/image.lm2#L87750)
- [`image\tiff\TIFFGetField`](../../docs/core_catalog/bindings/image.lm2#L87710)
- [`image\tiff\TIFFGetFieldDefaulted`](../../docs/core_catalog/bindings/image.lm2#L87715)
- [`image\tiff\TIFFGetTagListCount`](../../docs/core_catalog/bindings/image.lm2#L88310)
- [`image\tiff\TIFFGetTagListEntry`](../../docs/core_catalog/bindings/image.lm2#L87220)
- [`image\tiff\TIFFMergeFieldInfo`](../../docs/core_catalog/bindings/image.lm2#L87294)
- [`image\tiff\TIFFOpenOptionsSetWarnAboutUnknownTags`](../../docs/core_catalog/bindings/image.lm2#L87231)
- [`image\tiff\TIFFSetField`](../../docs/core_catalog/bindings/image.lm2#L87698)
- [`image\tiff\TIFFSetTagExtender`](../../docs/core_catalog/bindings/image.lm2#L88128)
- [`image\tiff\TIFFUnsetField`](../../docs/core_catalog/bindings/image.lm2#L87616)
- [`image\tiff\TIFFVGetField`](../../docs/core_catalog/bindings/image.lm2#L87908)
- [`image\tiff\TIFFVGetFieldDefaulted`](../../docs/core_catalog/bindings/image.lm2#L87913)
- [`image\tiff\TIFFVSetField`](../../docs/core_catalog/bindings/image.lm2#L87896)
- [`image\tiff\TIFFFieldReadCount`](../../docs/core_catalog/bindings/image.lm2#L88235)
- [`image\tiff\TIFFFieldWriteCount`](../../docs/core_catalog/bindings/image.lm2#L88255)

<a id="family-directories-directories"></a>
### Directory navigation and layout

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `TIFFSetDirectory`/`TIFFUnlinkDirectory`: `arg2` | Directory number to select/unlink. |
| `TIFFSetSubDirectory`: `arg2` | Byte offset of the directory to select. |
| `TIFFCreateCustomDirectory`: `arg2` | Tag description for a new custom directory. |
| `TIFFPrintDirectory`: `arg2`, `arg3` | Output stream and flags selecting information to print. |
| `strile`, `pbErr` | Strip/tile index for an offset query and output error flag. |

- [`image\tiff\TIFFCheckpointDirectory`](../../docs/core_catalog/bindings/image.lm2#L88165)
- [`image\tiff\TIFFCreateCustomDirectory`](../../docs/core_catalog/bindings/image.lm2#L88436)
- [`image\tiff\TIFFCreateDirectory`](../../docs/core_catalog/bindings/image.lm2#L88175)
- [`image\tiff\TIFFCreateEXIFDirectory`](../../docs/core_catalog/bindings/image.lm2#L88180)
- [`image\tiff\TIFFCreateGPSDirectory`](../../docs/core_catalog/bindings/image.lm2#L88185)
- [`image\tiff\TIFFCurrentDirOffset`](../../docs/core_catalog/bindings/image.lm2#L88190)
- [`image\tiff\TIFFCurrentDirectory`](../../docs/core_catalog/bindings/image.lm2#L88195)
- [`image\tiff\TIFFFreeDirectory`](../../docs/core_catalog/bindings/image.lm2#L88275)
- [`image\tiff\TIFFGetStrileOffset`](../../docs/core_catalog/bindings/image.lm2#L87669)
- [`image\tiff\TIFFGetStrileOffsetWithErr`](../../docs/core_catalog/bindings/image.lm2#L87780)
- [`image\tiff\TIFFLastDirectory`](../../docs/core_catalog/bindings/image.lm2#L88355)
- [`image\tiff\TIFFPrintDirectory`](../../docs/core_catalog/bindings/image.lm2#L87457)
- [`image\tiff\TIFFSetDirectory`](../../docs/core_catalog/bindings/image.lm2#L87606)
- [`image\tiff\TIFFSetSubDirectory`](../../docs/core_catalog/bindings/image.lm2#L88017)
- [`image\tiff\TIFFUnlinkDirectory`](../../docs/core_catalog/bindings/image.lm2#L87611)

<a id="family-directories-striles"></a>
### Strip and tile tables

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `strile`, `pbErr` | Strip/tile index and output error flag when reading its size. Defer/Force controls when this TIFF’s tables are written. |

- [`image\tiff\TIFFDeferStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L88210)
- [`image\tiff\TIFFForceStrileArrayWriting`](../../docs/core_catalog/bindings/image.lm2#L88270)
- [`image\tiff\TIFFGetStrileByteCount`](../../docs/core_catalog/bindings/image.lm2#L87664)
- [`image\tiff\TIFFGetStrileByteCountWithErr`](../../docs/core_catalog/bindings/image.lm2#L87775)

<a id="purpose-tiles"></a>
## Tiles, strips and sizes

A strip covers successive rows; a tile covers a rectangular region. Derive buffer sizes and part indices from the current image tags; size functions suffixed 64 return a 64-bit quantity.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `x`, `y`, `z`, `s` | Tile coordinates and sample-plane index. |
| `TIFFComputeStrip`: `arg2`, `arg3` | Row and sample-plane index used to calculate a strip index. |
| `TIFFDefaultTileSize`: `arg2`, `arg3` | Mutable tile width and height: the method adjusts proposed dimensions to suitable values. |
| `request`, `nrows`, `strip` | Requested rows per strip, row count for a size calculation, or an existing strip index. Size methods return the required byte count. |

- [`image\tiff\TIFFCheckTile`](../../docs/core_catalog/bindings/image.lm2#L88000)
- [`image\tiff\TIFFComputeStrip`](../../docs/core_catalog/bindings/image.lm2#L87926)
- [`image\tiff\TIFFComputeTile`](../../docs/core_catalog/bindings/image.lm2#L88005)
- [`image\tiff\TIFFCurrentRow`](../../docs/core_catalog/bindings/image.lm2#L88200)
- [`image\tiff\TIFFCurrentStrip`](../../docs/core_catalog/bindings/image.lm2#L88205)
- [`image\tiff\TIFFCurrentTile`](../../docs/core_catalog/bindings/image.lm2#L88535)
- [`image\tiff\TIFFDefaultStripSize`](../../docs/core_catalog/bindings/image.lm2#L87653)
- [`image\tiff\TIFFDefaultTileSize`](../../docs/core_catalog/bindings/image.lm2#L88488)
- [`image\tiff\TIFFGetSizeProc`](../../docs/core_catalog/bindings/image.lm2#L88305)
- [`image\tiff\TIFFNumberOfDirectories`](../../docs/core_catalog/bindings/image.lm2#L88360)
- [`image\tiff\TIFFNumberOfStrips`](../../docs/core_catalog/bindings/image.lm2#L88365)
- [`image\tiff\TIFFNumberOfTiles`](../../docs/core_catalog/bindings/image.lm2#L88370)
- [`image\tiff\TIFFRawStripSize`](../../docs/core_catalog/bindings/image.lm2#L87680)
- [`image\tiff\TIFFRawStripSize64`](../../docs/core_catalog/bindings/image.lm2#L87685)
- [`image\tiff\TIFFScanlineSize`](../../docs/core_catalog/bindings/image.lm2#L88570)
- [`image\tiff\TIFFScanlineSize64`](../../docs/core_catalog/bindings/image.lm2#L88575)
- [`image\tiff\TIFFSetupStrips`](../../docs/core_catalog/bindings/image.lm2#L88390)
- [`image\tiff\TIFFStripSize`](../../docs/core_catalog/bindings/image.lm2#L88580)
- [`image\tiff\TIFFStripSize64`](../../docs/core_catalog/bindings/image.lm2#L88585)
- [`image\tiff\TIFFTileRowSize`](../../docs/core_catalog/bindings/image.lm2#L88590)
- [`image\tiff\TIFFTileRowSize64`](../../docs/core_catalog/bindings/image.lm2#L88595)
- [`image\tiff\TIFFTileSize`](../../docs/core_catalog/bindings/image.lm2#L88600)
- [`image\tiff\TIFFTileSize64`](../../docs/core_catalog/bindings/image.lm2#L88605)
- [`image\tiff\TIFFVStripSize`](../../docs/core_catalog/bindings/image.lm2#L87627)
- [`image\tiff\TIFFVStripSize64`](../../docs/core_catalog/bindings/image.lm2#L87632)
- [`image\tiff\TIFFVTileSize`](../../docs/core_catalog/bindings/image.lm2#L87637)
- [`image\tiff\TIFFVTileSize64`](../../docs/core_catalog/bindings/image.lm2#L87642)

<a id="purpose-colors"></a>
## Colors and conversions

Color helpers convert TIFF samples among RGB, YCbCr, CIELab and LogL/LogLuv representations. Conversion settings must match the tags and source sample type.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `TIFFCIELabToRGBInit`: `arg1`, `arg2`, `arg3` | CIELab context to initialize, display description and reference-white XYZ. |
| `TIFFCIELabToXYZ`: `arg1`…`arg7` | Context; input L, a, b; output X, Y, Z. |
| `TIFFXYZToRGB`: `arg1`…`arg7` | Context; input X, Y, Z; output r, g, b. |
| `TIFFYCbCrToRGBInit`: `arg1`, `arg2`, `arg3` | YCbCr context, luma coefficients and reference black/white levels. |
| `TIFFYCbCrtoRGB`: `arg1`…`arg7` | Context; input Y, Cb, Cr; output r, g, b. |
| `XYZtoRGB24`: `arg1`, `arg2` | Input XYZ array and three-byte RGB output. |
| `TIFFRGBAImageBegin`: `arg1`…`arg4`; `TIFFRGBAImageOK`: `arg1`, `arg2` | Begin takes an RGBA context, TIFF file, stop-on-error flag and 1024-byte message buffer. OK takes a TIFF file and the same kind of message buffer. |
| `TIFFRGBAImageGet`: `arg1`…`arg4`; `TIFFRGBAImageEnd`: `arg1` | Get takes the context, output pixel array, width and height. End releases the context. |
| `cp`, `dp`, `fp`, `lp`, `wp`, `tp`, `n`; `TIFFSwab*`: `arg1` | Mutable storage and element count: ReverseBits reverses each byte’s bits; Swab reverses bytes within elements, including three-byte elements for Triples. A scalar Swab takes one value’s address. |
| `LogL10fromY`/`LogL16fromY`: `arg1`, `arg2`; `LogL*toY`: `arg1` | FromY takes luminance Y and quantization/dithering mode; ToY takes a packed LogL value and returns luminance. |
| `LogLuv*fromXYZ`: `arg1`, `arg2`; `LogLuv*toXYZ`: `arg1`, `arg2` | FromXYZ takes an XYZ array and quantization/dithering mode and returns packed color. ToXYZ takes packed color and writes an XYZ output array. |

- [`image\tiff\TIFFCIELabToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L88483)
- [`image\tiff\TIFFCIELabToXYZ`](../../docs/core_catalog/bindings/image.lm2#L87732)
- [`image\tiff\TIFFRGBAImageBegin`](../../docs/core_catalog/bindings/image.lm2#L87444)
- [`image\tiff\TIFFRGBAImageEnd`](../../docs/core_catalog/bindings/image.lm2#L88380)
- [`image\tiff\TIFFRGBAImageGet`](../../docs/core_catalog/bindings/image.lm2#L87568)
- [`image\tiff\TIFFRGBAImageOK`](../../docs/core_catalog/bindings/image.lm2#L87281)
- [`image\tiff\TIFFReverseBits`](../../docs/core_catalog/bindings/image.lm2#L87317)
- [`image\tiff\TIFFSwabArrayOfDouble`](../../docs/core_catalog/bindings/image.lm2#L87328)
- [`image\tiff\TIFFSwabArrayOfFloat`](../../docs/core_catalog/bindings/image.lm2#L87339)
- [`image\tiff\TIFFSwabArrayOfLong`](../../docs/core_catalog/bindings/image.lm2#L87350)
- [`image\tiff\TIFFSwabArrayOfLong8`](../../docs/core_catalog/bindings/image.lm2#L87355)
- [`image\tiff\TIFFSwabArrayOfShort`](../../docs/core_catalog/bindings/image.lm2#L87399)
- [`image\tiff\TIFFSwabArrayOfTriples`](../../docs/core_catalog/bindings/image.lm2#L87388)
- [`image\tiff\TIFFSwabDouble`](../../docs/core_catalog/bindings/image.lm2#L88395)
- [`image\tiff\TIFFSwabFloat`](../../docs/core_catalog/bindings/image.lm2#L88400)
- [`image\tiff\TIFFSwabLong`](../../docs/core_catalog/bindings/image.lm2#L88405)
- [`image\tiff\TIFFSwabLong8`](../../docs/core_catalog/bindings/image.lm2#L88410)
- [`image\tiff\TIFFSwabShort`](../../docs/core_catalog/bindings/image.lm2#L88415)
- [`image\tiff\TIFFXYZToRGB`](../../docs/core_catalog/bindings/image.lm2#L87182)
- [`image\tiff\TIFFYCbCrToRGBInit`](../../docs/core_catalog/bindings/image.lm2#L88498)
- [`image\tiff\TIFFYCbCrtoRGB`](../../docs/core_catalog/bindings/image.lm2#L87737)
- [`image\tiff\XYZtoRGB24`](../../docs/core_catalog/bindings/image.lm2#L88471)
- [`image\tiff\LogL10fromY`](../../docs/core_catalog/bindings/image.lm2#L88650)
- [`image\tiff\LogL10toY`](../../docs/core_catalog/bindings/image.lm2#L88631)
- [`image\tiff\LogL16fromY`](../../docs/core_catalog/bindings/image.lm2#L88652)
- [`image\tiff\LogL16toY`](../../docs/core_catalog/bindings/image.lm2#L88633)
- [`image\tiff\LogLuv24fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L87194)
- [`image\tiff\LogLuv24toXYZ`](../../docs/core_catalog/bindings/image.lm2#L88082)
- [`image\tiff\LogLuv32fromXYZ`](../../docs/core_catalog/bindings/image.lm2#L87199)
- [`image\tiff\LogLuv32toXYZ`](../../docs/core_catalog/bindings/image.lm2#L88087)

<a id="example-capi_a5bc24f63861b7ce"></a>
### Example: `image\tiff\LogL10toY`

The reserved zero LogL10 sample converts to zero luminance.

```lmx
Examples:
    usage:
        int: arg1 0
        return: double
        run:
            return: image\tiff\LogL10toY(arg1 := arg1)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | `0` — Encoded ten-bit luminance sample. |

Conditions of this example:

- Admit a build with the public LogLuv helper exported; a static internal-only configuration cannot satisfy this binding.

The example check expects: `0.0`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_libtiff.help.lmx#L59)

<a id="purpose-resources"></a>
## Files, memory and diagnostics

Open a TIFF file by path or through supplied I/O methods. Its context holds processing and diagnostic settings; close it after all image operations are complete.

<a id="family-resources-open"></a>
### Opening, closing and configuring files

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `TIFFOpen*`: `arg1`, `arg2`; `TIFFFdOpen*`: `arg1`, `arg2`, `arg3` | Open takes a filename and mode such as r or w. FdOpen additionally takes an open file descriptor first. W variants use a wchar_t filename. |
| `TIFFClientOpen*`: `arg1`…`arg10` | Name, mode and client data; then read, write, seek, close, size, map and unmap callbacks. Client data is passed to these callbacks. |
| `tif`; `TIFFFileName`/`TIFFFileno`/`TIFFGetMode`/`TIFFClientdata`/`TIFFGetCloseProc`: `arg1` | Open TIFF file to close or query. |
| `TIFFSetFileName`/`TIFFSetFileno`/`TIFFSetMode`/`TIFFSetClientdata`: `arg1`, `arg2` | TIFF file and its new filename, descriptor, mode or client-data value respectively. |
| `TIFFGetClientInfo`: `arg1`, `arg2`; `TIFFSetClientInfo`: `arg1`, `arg2`, `arg3` | Get takes a TIFF file and client-data key. Set takes a TIFF file, data to store and its key. |
| `opts`; `TIFFOpenOptionsFree`: `arg1` | Open options used by Ext variants. Free releases the options object. |
| `handler`, `errorhandler_user_data`, `warnhandler_user_data` | Error/warning callback and data passed to it. |
| `max_single_mem_alloc`, `max_cumulated_mem_alloc` | Single-allocation and cumulative-allocation limits in bytes. |

- [`image\tiff\TIFFCleanup`](../../docs/core_catalog/bindings/image.lm2#L88525)
- [`image\tiff\TIFFClientOpen`](../../docs/core_catalog/bindings/image.lm2#L87495)
- [`image\tiff\TIFFClientOpenExt`](../../docs/core_catalog/bindings/image.lm2#L87516)
- [`image\tiff\TIFFClientdata`](../../docs/core_catalog/bindings/image.lm2#L88170)
- [`image\tiff\TIFFClose`](../../docs/core_catalog/bindings/image.lm2#L88530)
- [`image\tiff\TIFFFdOpen`](../../docs/core_catalog/bindings/image.lm2#L87132)
- [`image\tiff\TIFFFdOpenExt`](../../docs/core_catalog/bindings/image.lm2#L87146)
- [`image\tiff\TIFFFileName`](../../docs/core_catalog/bindings/image.lm2#L88260)
- [`image\tiff\TIFFFileno`](../../docs/core_catalog/bindings/image.lm2#L88265)
- [`image\tiff\TIFFGetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L88446)
- [`image\tiff\TIFFGetCloseProc`](../../docs/core_catalog/bindings/image.lm2#L88280)
- [`image\tiff\TIFFGetMode`](../../docs/core_catalog/bindings/image.lm2#L88290)
- [`image\tiff\TIFFOpen`](../../docs/core_catalog/bindings/image.lm2#L88451)
- [`image\tiff\TIFFOpenExt`](../../docs/core_catalog/bindings/image.lm2#L88510)
- [`image\tiff\TIFFOpenOptionsAlloc`](../../docs/core_catalog/bindings/image.lm2#L88107)
- [`image\tiff\TIFFOpenOptionsFree`](../../docs/core_catalog/bindings/image.lm2#L88375)
- [`image\tiff\TIFFOpenOptionsSetErrorHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L87257)
- [`image\tiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L87366)
- [`image\tiff\TIFFOpenOptionsSetMaxSingleMemAlloc`](../../docs/core_catalog/bindings/image.lm2#L87377)
- [`image\tiff\TIFFOpenOptionsSetWarningHandlerExtR`](../../docs/core_catalog/bindings/image.lm2#L87269)
- [`image\tiff\TIFFOpenW`](../../docs/core_catalog/bindings/image.lm2#L88456)
- [`image\tiff\TIFFOpenWExt`](../../docs/core_catalog/bindings/image.lm2#L88515)
- [`image\tiff\TIFFSetClientInfo`](../../docs/core_catalog/bindings/image.lm2#L88493)
- [`image\tiff\TIFFSetClientdata`](../../docs/core_catalog/bindings/image.lm2#L87306)
- [`image\tiff\TIFFSetFileName`](../../docs/core_catalog/bindings/image.lm2#L88461)
- [`image\tiff\TIFFSetFileno`](../../docs/core_catalog/bindings/image.lm2#L87204)
- [`image\tiff\TIFFSetMode`](../../docs/core_catalog/bindings/image.lm2#L87209)

<a id="family-resources-diagnostics"></a>
### Diagnostics and library information

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `TIFFError`/`TIFFWarning`: `arg1`, `arg2`, `varargs` | Module name, format string and message arguments. |
| `TIFFErrorExt*`/`TIFFWarningExt*`: `arg1`, `arg2`, `arg3`, `varargs` | Ext takes client data, ExtR takes a TIFF file; these are followed by module name, format and message arguments. |
| `TIFFSetErrorHandler*`/`TIFFSetWarningHandler*`: `arg1` | New diagnostic callback. The method returns the previous callback. |
| `TIFFFindCODEC`/`TIFFIsCODECConfigured`: `arg1`; `TIFFRegisterCODEC`: `arg1`, `arg2`, `arg3` | Numeric compression-scheme code; registration additionally takes a name and codec initializer. |
| `TIFFUnRegisterCODEC`: `arg1` | Previously registered codec description. Version and codec-list queries take no arguments. |

- [`image\tiff\TIFFError`](../../docs/core_catalog/bindings/image.lm2#L87412)
- [`image\tiff\TIFFErrorExt`](../../docs/core_catalog/bindings/image.lm2#L87160)
- [`image\tiff\TIFFErrorExtR`](../../docs/core_catalog/bindings/image.lm2#L87530)
- [`image\tiff\TIFFFindCODEC`](../../docs/core_catalog/bindings/image.lm2#L88616)
- [`image\tiff\TIFFGetConfiguredCODECs`](../../docs/core_catalog/bindings/image.lm2#L88097)
- [`image\tiff\TIFFGetVersion`](../../docs/core_catalog/bindings/image.lm2#L88102)
- [`image\tiff\TIFFIsCODECConfigured`](../../docs/core_catalog/bindings/image.lm2#L88621)
- [`image\tiff\TIFFRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L88070)
- [`image\tiff\TIFFSetErrorHandler`](../../docs/core_catalog/bindings/image.lm2#L88118)
- [`image\tiff\TIFFSetErrorHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L88123)
- [`image\tiff\TIFFSetWarningHandler`](../../docs/core_catalog/bindings/image.lm2#L88133)
- [`image\tiff\TIFFSetWarningHandlerExt`](../../docs/core_catalog/bindings/image.lm2#L88138)
- [`image\tiff\TIFFUnRegisterCODEC`](../../docs/core_catalog/bindings/image.lm2#L88420)
- [`image\tiff\TIFFWarning`](../../docs/core_catalog/bindings/image.lm2#L87417)
- [`image\tiff\TIFFWarningExt`](../../docs/core_catalog/bindings/image.lm2#L87165)
- [`image\tiff\TIFFWarningExtR`](../../docs/core_catalog/bindings/image.lm2#L87535)

<a id="family-resources-format"></a>
### Sample representation and byte order

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `tif`; `arg1` in single-argument TIFF methods | Open TIFF file and its current image directory. |
| `TIFFDataWidth`: `arg1` | TIFF data type whose width in bytes is requested. |
| `TIFFGetBitRevTable`: `arg1` | Selects a bit-reversal table or an identity byte table. |

- [`image\tiff\TIFFDataWidth`](../../docs/core_catalog/bindings/image.lm2#L88149)
- [`image\tiff\TIFFGetBitRevTable`](../../docs/core_catalog/bindings/image.lm2#L87119)
- [`image\tiff\TIFFGetMaxCompressionRatio`](../../docs/core_catalog/bindings/image.lm2#L88550)
- [`image\tiff\TIFFIsBigEndian`](../../docs/core_catalog/bindings/image.lm2#L88325)
- [`image\tiff\TIFFIsBigTIFF`](../../docs/core_catalog/bindings/image.lm2#L88330)
- [`image\tiff\TIFFIsByteSwapped`](../../docs/core_catalog/bindings/image.lm2#L88335)
- [`image\tiff\TIFFIsMSB2LSB`](../../docs/core_catalog/bindings/image.lm2#L88340)
- [`image\tiff\TIFFIsUpSampled`](../../docs/core_catalog/bindings/image.lm2#L88350)

<a id="family-resources-file-access"></a>
### File-access callbacks

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `arg1` | Open TIFF file whose seek, map or unmap callback is queried. |

- [`image\tiff\TIFFGetMapFileProc`](../../docs/core_catalog/bindings/image.lm2#L88285)
- [`image\tiff\TIFFGetSeekProc`](../../docs/core_catalog/bindings/image.lm2#L88300)
- [`image\tiff\TIFFGetUnmapFileProc`](../../docs/core_catalog/bindings/image.lm2#L88315)

[All operator groups](../operators.en.md)
