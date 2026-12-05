# Barcodes

Barcodes — the libdmtx library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\barcode`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libdmtx | [Help](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L16) | Encode and decode Data Matrix symbols and use the supporting two-dimensional geometry routines. |

## Contents

- [Code creation](#purpose-encoding)
- [Code recognition](#purpose-decoding)
- [Data and recognition results](#purpose-results)
- [Images, options and resources](#purpose-configuration)

<a id="purpose-encoding"></a>
## Code creation

Data Matrix encoding starts with an encoder context and input bytes. Options control symbol shape and size; the resulting image belongs to the encoder context.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `enc`, `dec`, `img`, `reg` | Data Matrix encoder, decoder, image, detected region and message. Prepare the image before searching for regions. |
| `pxl`, `width`, `height`, `pack`, `bitsPerChannel`, `channelStart`, `totalBytes` | Pixel storage, dimensions and channel layout; totalBytes bounds the available array. |
| `s`, `n` | Message input bytes and count for encoding. |
| `x`, `y`, `channel` | Pixel coordinates and selected color channel. |
| `prop`, `value`, `scale`, `sizeIdx`, `symbolFormat`, `bReaderProgramming`, `headerBytes`, `style` | Selected property/value, code margins/scale, symbol format and decoding options. sizeIdx selects a symbol size from the library table. |

- [`image\barcode\dmtxDecodeCreate`](../../docs/core_catalog/bindings/image.lm2#L196)
- [`image\barcode\dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/image.lm2#L492)
- [`image\barcode\dmtxDecodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L220)
- [`image\barcode\dmtxEncodeCreate`](../../docs/core_catalog/bindings/image.lm2#L531)
- [`image\barcode\dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/image.lm2#L396)
- [`image\barcode\dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/image.lm2#L382)
- [`image\barcode\dmtxEncodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L666)
- [`image\barcode\dmtxEncodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L174)
- [`image\barcode\dmtxEncodeSetProp`](../../docs/core_catalog/bindings/image.lm2#L249)
- [`image\barcode\dmtxImageCreate`](../../docs/core_catalog/bindings/image.lm2#L325)
- [`image\barcode\dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/image.lm2#L285)
- [`image\barcode\dmtxImageSetChannel`](../../docs/core_catalog/bindings/image.lm2#L261)
- [`image\barcode\dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L340)
- [`image\barcode\dmtxImageSetProp`](../../docs/core_catalog/bindings/image.lm2#L273)
- [`image\barcode\dmtxMessageCreate`](../../docs/core_catalog/bindings/image.lm2#L23)
- [`image\barcode\dmtxRegionCreate`](../../docs/core_catalog/bindings/image.lm2#L761)

<a id="purpose-decoding"></a>
## Code recognition

Recognition locates a code region in the image, determines its geometry and decodes the payload. Keep the image alive while the decoder and detected regions use it.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `dec`, `reg`, `msg` | Data Matrix encoder, decoder, image, detected region and message. Prepare the image before searching for regions. |
| `x`, `y`, `channel` | Pixel coordinates and selected color channel. |
| `prop`, `value`, `sizeIdx`, `fix` | Selected property/value, code margins/scale, symbol format and decoding options. sizeIdx selects a symbol size from the library table. |

- [`image\barcode\dmtxDecodeDestroy`](../../docs/core_catalog/bindings/image.lm2#L611)
- [`image\barcode\dmtxDecodeGetCache`](../../docs/core_catalog/bindings/image.lm2#L232)
- [`image\barcode\dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L355)
- [`image\barcode\dmtxDecodeGetProp`](../../docs/core_catalog/bindings/image.lm2#L163)
- [`image\barcode\dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/image.lm2#L460)
- [`image\barcode\dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/image.lm2#L465)
- [`image\barcode\dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/image.lm2#L36)
- [`image\barcode\dmtxRegionScanPixel`](../../docs/core_catalog/bindings/image.lm2#L237)

<a id="purpose-results"></a>
## Data and recognition results

A message holds decoded bytes; a region describes the detected symbol’s position and geometry. Read each result before releasing its owning object.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `sizeIdx`, `attribute`, `blockIdx` | Symbol-size index, requested attribute and data-block index. |
| `mapping`, `row`, `col`, `rows`, `cols` | Symbol-module map, module coordinates and map dimensions. |

- [`image\barcode\dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/image.lm2#L849)
- [`image\barcode\dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/image.lm2#L835)
- [`image\barcode\dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/image.lm2#L312)
- [`image\barcode\getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/image.lm2#L842)

<a id="purpose-configuration"></a>
## Images, options and resources

An image is described by pixel storage, dimensions and channel layout. Geometry helpers operate on vectors, rays and matrices used to locate and transform the code region.

<a id="family-configuration-vectors"></a>
### Vectors and distances

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `v`, `v1`, `v2` | One vector or a pair of input vectors. Normalization modifies its vector. |
| `vOut` | Destination vector for an arithmetic result. |
| `s` | Scalar vector multiplier. |

- [`image\barcode\dmtxVector2Add`](../../docs/core_catalog/bindings/image.lm2#L819)
- [`image\barcode\dmtxVector2AddTo`](../../docs/core_catalog/bindings/image.lm2#L792)
- [`image\barcode\dmtxVector2Cross`](../../docs/core_catalog/bindings/image.lm2#L797)
- [`image\barcode\dmtxVector2Dot`](../../docs/core_catalog/bindings/image.lm2#L802)
- [`image\barcode\dmtxVector2Mag`](../../docs/core_catalog/bindings/image.lm2#L776)
- [`image\barcode\dmtxVector2Norm`](../../docs/core_catalog/bindings/image.lm2#L781)
- [`image\barcode\dmtxVector2Scale`](../../docs/core_catalog/bindings/image.lm2#L447)
- [`image\barcode\dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/image.lm2#L138)
- [`image\barcode\dmtxVector2Sub`](../../docs/core_catalog/bindings/image.lm2#L824)
- [`image\barcode\dmtxVector2SubFrom`](../../docs/core_catalog/bindings/image.lm2#L807)

<a id="example-capi_8ce0865f63ab68ef"></a>
#### Example: `image\barcode\dmtxVector2Mag`

The magnitude of vector (3,4) is 5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: image\barcode\libdmtx\prepared\dmtxVector2Mag(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `v` | Readable DmtxVector2 with X=3.0 and Y=4.0. |

The example check expects: `5.0`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx#L61)

<a id="family-configuration-matrices"></a>
### Matrices and transforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `m`, `m0`, `m1`, `mOut` | Transform matrices; mOut receives a product, while m is filled by a matrix constructor. |
| `v`, `vIn`, `vOut` | Input and output transform vectors. |
| `angle` | Rotation angle in radians. |
| `tx`, `ty`, `sx`, `sy`, `shx`, `shy`, `b0`, `b1`, `sz` | Translation, scale, shear and perspective-transform coefficients. |

- [`image\barcode\dmtxMatrix3Copy`](../../docs/core_catalog/bindings/image.lm2#L573)
- [`image\barcode\dmtxMatrix3Identity`](../../docs/core_catalog/bindings/image.lm2#L557)
- [`image\barcode\dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/image.lm2#L99)
- [`image\barcode\dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/image.lm2#L104)
- [`image\barcode\dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/image.lm2#L109)
- [`image\barcode\dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/image.lm2#L114)
- [`image\barcode\dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/image.lm2#L590)
- [`image\barcode\dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L578)
- [`image\barcode\dmtxMatrix3Print`](../../docs/core_catalog/bindings/image.lm2#L562)
- [`image\barcode\dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/image.lm2#L48)
- [`image\barcode\dmtxMatrix3Scale`](../../docs/core_catalog/bindings/image.lm2#L73)
- [`image\barcode\dmtxMatrix3Shear`](../../docs/core_catalog/bindings/image.lm2#L61)
- [`image\barcode\dmtxMatrix3Translate`](../../docs/core_catalog/bindings/image.lm2#L85)
- [`image\barcode\dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/image.lm2#L478)
- [`image\barcode\dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/image.lm2#L422)

<a id="family-configuration-time"></a>
### Search time limits

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `t`, `msec` | Base time and milliseconds to add. |
| `timeout` | Search deadline. |

- [`image\barcode\dmtxTimeAdd`](../../docs/core_catalog/bindings/image.lm2#L126)
- [`image\barcode\dmtxTimeExceeded`](../../docs/core_catalog/bindings/image.lm2#L600)
- [`image\barcode\dmtxTimeNow`](../../docs/core_catalog/bindings/image.lm2#L541)

<a id="family-configuration-image"></a>
### Pixels and image properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `img` | Data Matrix encoder, decoder, image, detected region and message. Prepare the image before searching for regions. |
| `x`, `y`, `channel` | Pixel coordinates and selected color channel. |
| `prop`, `value`, `margin` | Selected property/value, code margins/scale, symbol format and decoding options. sizeIdx selects a symbol size from the library table. |

- [`image\barcode\dmtxImageContainsFloat`](../../docs/core_catalog/bindings/image.lm2#L151)
- [`image\barcode\dmtxImageContainsInt`](../../docs/core_catalog/bindings/image.lm2#L299)
- [`image\barcode\dmtxImageDestroy`](../../docs/core_catalog/bindings/image.lm2#L676)
- [`image\barcode\dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/image.lm2#L369)
- [`image\barcode\dmtxImageGetProp`](../../docs/core_catalog/bindings/image.lm2#L185)

<a id="family-configuration-bytes"></a>
### Byte sequences

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `list`, `src`, `dst`, `storage`, `capacity` | Byte list, source/destination lists, storage and capacity. |
| `length`, `value` | Used byte count and byte to append. |
| `passFail`, `prefix` | Success-status output and diagnostic-print prefix. |

- [`image\barcode\dmtxByteListBuild`](../../docs/core_catalog/bindings/image.lm2#L207)
- [`image\barcode\dmtxByteListClear`](../../docs/core_catalog/bindings/image.lm2#L686)
- [`image\barcode\dmtxByteListCopy`](../../docs/core_catalog/bindings/image.lm2#L656)
- [`image\barcode\dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/image.lm2#L691)
- [`image\barcode\dmtxByteListInit`](../../docs/core_catalog/bindings/image.lm2#L410)
- [`image\barcode\dmtxByteListPop`](../../docs/core_catalog/bindings/image.lm2#L702)
- [`image\barcode\dmtxByteListPrint`](../../docs/core_catalog/bindings/image.lm2#L713)
- [`image\barcode\dmtxByteListPush`](../../docs/core_catalog/bindings/image.lm2#L521)

<a id="family-configuration-rays"></a>
### Rays and distances

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `r`, `p0`, `p1` | Ray, or two rays whose intersection is sought. |
| `q`, `point` | Point used for distance measurement, or output point on the ray. |
| `t` | Position parameter along the ray. |

- [`image\barcode\dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L746)
- [`image\barcode\dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/image.lm2#L751)
- [`image\barcode\dmtxPointAlongRay2`](../../docs/core_catalog/bindings/image.lm2#L435)
- [`image\barcode\dmtxRay2Intersect`](../../docs/core_catalog/bindings/image.lm2#L735)

<a id="family-configuration-regions"></a>
### Code-region search and geometry

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `dec`, `reg` | Decoder and detected region. |
| `p00`, `p01`, `p10`, `p11` | Region corners used to update its geometry. |
| `timeout`, `constraint` | Time limit or deterministic search-work limit. |

- [`image\barcode\dmtxRegionDestroy`](../../docs/core_catalog/bindings/image.lm2#L766)
- [`image\barcode\dmtxRegionFindNext`](../../docs/core_catalog/bindings/image.lm2#L644)
- [`image\barcode\dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/image.lm2#L622)
- [`image\barcode\dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/image.lm2#L508)
- [`image\barcode\dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/image.lm2#L633)

<a id="family-configuration-message"></a>
### Message storage and decoder properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `msg` | Data Matrix message to release or inspect for reader-programming data. The version query takes no arguments. |

- [`image\barcode\dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/image.lm2#L536)
- [`image\barcode\dmtxMessageDestroy`](../../docs/core_catalog/bindings/image.lm2#L723)
- [`image\barcode\dmtxVersion`](../../docs/core_catalog/bindings/image.lm2#L546)

[All operator groups](../operators.en.md)
