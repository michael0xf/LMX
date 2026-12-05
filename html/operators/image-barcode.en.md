# Barcodes

Barcodes — the libdmtx library.

[All operator groups](../operators.en.md)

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

- `image\barcode\dmtxDecodeCreate`
- `image\barcode\dmtxDecodeCreateDiagnostic`
- `image\barcode\dmtxDecodeSetProp`
- `image\barcode\dmtxEncodeCreate`
- `image\barcode\dmtxEncodeDataMatrix`
- `image\barcode\dmtxEncodeDataMosaic`
- `image\barcode\dmtxEncodeDestroy`
- `image\barcode\dmtxEncodeGetProp`
- `image\barcode\dmtxEncodeSetProp`
- `image\barcode\dmtxImageCreate`
- `image\barcode\dmtxImageGetByteOffset`
- `image\barcode\dmtxImageSetChannel`
- `image\barcode\dmtxImageSetPixelValue`
- `image\barcode\dmtxImageSetProp`
- `image\barcode\dmtxMessageCreate`
- `image\barcode\dmtxRegionCreate`

<a id="purpose-decoding"></a>
## Code recognition

Recognition locates a code region in the image, determines its geometry and decodes the payload. Keep the image alive while the decoder and detected regions use it.

- `image\barcode\dmtxDecodeDestroy`
- `image\barcode\dmtxDecodeGetCache`
- `image\barcode\dmtxDecodeGetPixelValue`
- `image\barcode\dmtxDecodeGetProp`
- `image\barcode\dmtxDecodeMatrixRegion`
- `image\barcode\dmtxDecodeMosaicRegion`
- `image\barcode\dmtxDecodePopulatedArray`
- `image\barcode\dmtxRegionScanPixel`

<a id="purpose-results"></a>
## Data and recognition results

A message holds decoded bytes; a region describes the detected symbol’s position and geometry. Read each result before releasing its owning object.

- `image\barcode\dmtxGetBlockDataSize`
- `image\barcode\dmtxGetSymbolAttribute`
- `image\barcode\dmtxSymbolModuleStatus`
- `image\barcode\getSizeIdxFromSymbolDimension`

<a id="purpose-configuration"></a>
## Images, options and resources

An image is described by pixel storage, dimensions and channel layout. Geometry helpers operate on vectors, rays and matrices used to locate and transform the code region.

<a id="family-configuration-vectors"></a>
### Vectors and distances

- `image\barcode\dmtxVector2Add`
- `image\barcode\dmtxVector2AddTo`
- `image\barcode\dmtxVector2Cross`
- `image\barcode\dmtxVector2Dot`
- `image\barcode\dmtxVector2Mag`
- `image\barcode\dmtxVector2Norm`
- `image\barcode\dmtxVector2Scale`
- `image\barcode\dmtxVector2ScaleBy`
- `image\barcode\dmtxVector2Sub`
- `image\barcode\dmtxVector2SubFrom`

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

- `image\barcode\dmtxMatrix3Copy`
- `image\barcode\dmtxMatrix3Identity`
- `image\barcode\dmtxMatrix3LineSkewSide`
- `image\barcode\dmtxMatrix3LineSkewSideInv`
- `image\barcode\dmtxMatrix3LineSkewTop`
- `image\barcode\dmtxMatrix3LineSkewTopInv`
- `image\barcode\dmtxMatrix3Multiply`
- `image\barcode\dmtxMatrix3MultiplyBy`
- `image\barcode\dmtxMatrix3Print`
- `image\barcode\dmtxMatrix3Rotate`
- `image\barcode\dmtxMatrix3Scale`
- `image\barcode\dmtxMatrix3Shear`
- `image\barcode\dmtxMatrix3Translate`
- `image\barcode\dmtxMatrix3VMultiply`
- `image\barcode\dmtxMatrix3VMultiplyBy`

<a id="family-configuration-time"></a>
### Search time limits

- `image\barcode\dmtxTimeAdd`
- `image\barcode\dmtxTimeExceeded`
- `image\barcode\dmtxTimeNow`

<a id="family-configuration-image"></a>
### Pixels and image properties

- `image\barcode\dmtxImageContainsFloat`
- `image\barcode\dmtxImageContainsInt`
- `image\barcode\dmtxImageDestroy`
- `image\barcode\dmtxImageGetPixelValue`
- `image\barcode\dmtxImageGetProp`

<a id="family-configuration-bytes"></a>
### Byte sequences

- `image\barcode\dmtxByteListBuild`
- `image\barcode\dmtxByteListClear`
- `image\barcode\dmtxByteListCopy`
- `image\barcode\dmtxByteListHasCapacity`
- `image\barcode\dmtxByteListInit`
- `image\barcode\dmtxByteListPop`
- `image\barcode\dmtxByteListPrint`
- `image\barcode\dmtxByteListPush`

<a id="family-configuration-rays"></a>
### Rays and distances

- `image\barcode\dmtxDistanceAlongRay2`
- `image\barcode\dmtxDistanceFromRay2`
- `image\barcode\dmtxPointAlongRay2`
- `image\barcode\dmtxRay2Intersect`

<a id="family-configuration-regions"></a>
### Code-region search and geometry

- `image\barcode\dmtxRegionDestroy`
- `image\barcode\dmtxRegionFindNext`
- `image\barcode\dmtxRegionFindNextDeterministic`
- `image\barcode\dmtxRegionUpdateCorners`
- `image\barcode\dmtxRegionUpdateXfrms`

<a id="family-configuration-message"></a>
### Message storage and decoder properties

- `image\barcode\dmtxHasReaderProgramming`
- `image\barcode\dmtxMessageDestroy`
- `image\barcode\dmtxVersion`

[All operator groups](../operators.en.md)
