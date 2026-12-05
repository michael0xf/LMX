# Barcodes

Barcodes — the libdmtx library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\barcode`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libdmtx | [Help](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx) | [Adapters](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3) | Encode and decode Data Matrix symbols and use the supporting two-dimensional geometry routines. |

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

- [`image\barcode\dmtxDecodeCreate`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L847)
- [`image\barcode\dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L860)
- [`image\barcode\dmtxDecodeSetProp`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L972)
- [`image\barcode\dmtxEncodeCreate`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1012)
- [`image\barcode\dmtxEncodeDataMatrix`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1023)
- [`image\barcode\dmtxEncodeDataMosaic`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1038)
- [`image\barcode\dmtxEncodeDestroy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1052)
- [`image\barcode\dmtxEncodeGetProp`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1064)
- [`image\barcode\dmtxEncodeSetProp`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1077)
- [`image\barcode\dmtxImageCreate`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1131)
- [`image\barcode\dmtxImageGetByteOffset`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1158)
- [`image\barcode\dmtxImageSetChannel`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1201)
- [`image\barcode\dmtxImageSetPixelValue`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1215)
- [`image\barcode\dmtxImageSetProp`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1231)
- [`image\barcode\dmtxMessageCreate`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1451)
- [`image\barcode\dmtxRegionCreate`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1504)

<a id="purpose-decoding"></a>
## Code recognition

Recognition locates a code region in the image, determines its geometry and decodes the payload. Keep the image alive while the decoder and detected regions use it.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `dec`, `reg`, `msg` | Data Matrix encoder, decoder, image, detected region and message. Prepare the image before searching for regions. |
| `x`, `y`, `channel` | Pixel coordinates and selected color channel. |
| `prop`, `value`, `sizeIdx`, `fix` | Selected property/value, code margins/scale, symbol format and decoding options. sizeIdx selects a symbol size from the library table. |

- [`image\barcode\dmtxDecodeDestroy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L875)
- [`image\barcode\dmtxDecodeGetCache`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L887)
- [`image\barcode\dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L901)
- [`image\barcode\dmtxDecodeGetProp`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L917)
- [`image\barcode\dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L930)
- [`image\barcode\dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L944)
- [`image\barcode\dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L958)
- [`image\barcode\dmtxRegionScanPixel`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1554)

<a id="purpose-results"></a>
## Data and recognition results

A message holds decoded bytes; a region describes the detected symbol’s position and geometry. Read each result before releasing its owning object.

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `sizeIdx`, `attribute`, `blockIdx` | Symbol-size index, requested attribute and data-block index. |
| `mapping`, `row`, `col`, `rows`, `cols` | Symbol-module map, module coordinates and map dimensions. |

- [`image\barcode\dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L712)
- [`image\barcode\dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L721)
- [`image\barcode\dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1598)
- [`image\barcode\getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L730)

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

- [`image\barcode\dmtxVector2Add`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1649)
- [`image\barcode\dmtxVector2AddTo`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1663)
- [`image\barcode\dmtxVector2Cross`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1676)
- [`image\barcode\dmtxVector2Dot`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1689)
- [`image\barcode\dmtxVector2Mag`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1702)
- [`image\barcode\dmtxVector2Norm`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1714)
- [`image\barcode\dmtxVector2Scale`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1726)
- [`image\barcode\dmtxVector2ScaleBy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1740)
- [`image\barcode\dmtxVector2Sub`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1753)
- [`image\barcode\dmtxVector2SubFrom`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1767)

<a id="example-capi_8ce0865f63ab68ef"></a>
#### Example: `image\barcode\dmtxVector2Mag`

The magnitude of vector (3,4) is 5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_knowledge_extra_libdmtx\capi_8ce0865f63ab68ef(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `v` | Readable DmtxVector2 with X=3.0 and Y=4.0. |

The example check expects: `5.0`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx#L60)

<a id="family-configuration-matrices"></a>
### Matrices and transforms

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `m`, `m0`, `m1`, `mOut` | Transform matrices; mOut receives a product, while m is filled by a matrix constructor. |
| `v`, `vIn`, `vOut` | Input and output transform vectors. |
| `angle` | Rotation angle in radians. |
| `tx`, `ty`, `sx`, `sy`, `shx`, `shy`, `b0`, `b1`, `sz` | Translation, scale, shear and perspective-transform coefficients. |

- [`image\barcode\dmtxMatrix3Copy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1245)
- [`image\barcode\dmtxMatrix3Identity`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1258)
- [`image\barcode\dmtxMatrix3LineSkewSide`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1270)
- [`image\barcode\dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1285)
- [`image\barcode\dmtxMatrix3LineSkewTop`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1300)
- [`image\barcode\dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1315)
- [`image\barcode\dmtxMatrix3Multiply`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1330)
- [`image\barcode\dmtxMatrix3MultiplyBy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1344)
- [`image\barcode\dmtxMatrix3Print`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1357)
- [`image\barcode\dmtxMatrix3Rotate`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1369)
- [`image\barcode\dmtxMatrix3Scale`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1382)
- [`image\barcode\dmtxMatrix3Shear`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1396)
- [`image\barcode\dmtxMatrix3Translate`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1410)
- [`image\barcode\dmtxMatrix3VMultiply`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1424)
- [`image\barcode\dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1438)

<a id="family-configuration-time"></a>
### Search time limits

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `t`, `msec` | Base time and milliseconds to add. |
| `timeout` | Search deadline. |

- [`image\barcode\dmtxTimeAdd`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1613)
- [`image\barcode\dmtxTimeExceeded`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1626)
- [`image\barcode\dmtxTimeNow`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1638)

<a id="family-configuration-image"></a>
### Pixels and image properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `img` | Data Matrix encoder, decoder, image, detected region and message. Prepare the image before searching for regions. |
| `x`, `y`, `channel` | Pixel coordinates and selected color channel. |
| `prop`, `value`, `margin` | Selected property/value, code margins/scale, symbol format and decoding options. sizeIdx selects a symbol size from the library table. |

- [`image\barcode\dmtxImageContainsFloat`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1102)
- [`image\barcode\dmtxImageContainsInt`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1116)
- [`image\barcode\dmtxImageDestroy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1146)
- [`image\barcode\dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1172)
- [`image\barcode\dmtxImageGetProp`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1188)

<a id="family-configuration-bytes"></a>
### Byte sequences

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `list`, `src`, `dst`, `storage`, `capacity` | Byte list, source/destination lists, storage and capacity. |
| `length`, `value` | Used byte count and byte to append. |
| `passFail`, `prefix` | Success-status output and diagnostic-print prefix. |

- [`image\barcode\dmtxByteListBuild`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L741)
- [`image\barcode\dmtxByteListClear`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L754)
- [`image\barcode\dmtxByteListCopy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L766)
- [`image\barcode\dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L780)
- [`image\barcode\dmtxByteListInit`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L792)
- [`image\barcode\dmtxByteListPop`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L807)
- [`image\barcode\dmtxByteListPrint`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L820)
- [`image\barcode\dmtxByteListPush`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L833)

<a id="family-configuration-rays"></a>
### Rays and distances

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `r`, `p0`, `p1` | Ray, or two rays whose intersection is sought. |
| `q`, `point` | Point used for distance measurement, or output point on the ray. |
| `t` | Position parameter along the ray. |

- [`image\barcode\dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L986)
- [`image\barcode\dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L999)
- [`image\barcode\dmtxPointAlongRay2`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1476)
- [`image\barcode\dmtxRay2Intersect`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1490)

<a id="family-configuration-regions"></a>
### Code-region search and geometry

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `dec`, `reg` | Decoder and detected region. |
| `p00`, `p01`, `p10`, `p11` | Region corners used to update its geometry. |
| `timeout`, `constraint` | Time limit or deterministic search-work limit. |

- [`image\barcode\dmtxRegionDestroy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1516)
- [`image\barcode\dmtxRegionFindNext`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1528)
- [`image\barcode\dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1541)
- [`image\barcode\dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1568)
- [`image\barcode\dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1585)

<a id="family-configuration-message"></a>
### Message storage and decoder properties

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `msg` | Data Matrix message to release or inspect for reader-programming data. The version query takes no arguments. |

- [`image\barcode\dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1091)
- [`image\barcode\dmtxMessageDestroy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1464)
- [`image\barcode\dmtxVersion`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1780)

[All operator groups](../operators.en.md)
