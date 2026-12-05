# Barcodes

[All operator groups](../operators.en.md)

Group: `image\barcode`.

<a id="library-knowledge-extra-libdmtx"></a>
## libdmtx

Encode and decode Data Matrix symbols and use the supporting two-dimensional geometry routines.

[Library help](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3) · [Operation catalog](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx)

### Example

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

[Example, result check and source references](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\barcode\dmtxByteListBuild`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L648) | `extern DmtxByteList dmtxByteListBuild ( DmtxByte * storage , int capacity )` |
| [`image\barcode\dmtxByteListClear`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L650) | `extern void dmtxByteListClear ( DmtxByteList * list )` |
| [`image\barcode\dmtxByteListCopy`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L652) | `extern void dmtxByteListCopy ( DmtxByteList * dst , const DmtxByteList * src , DmtxPassFail * passFail )` |
| [`image\barcode\dmtxByteListHasCapacity`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L651) | `extern DmtxBoolean dmtxByteListHasCapacity ( DmtxByteList * list )` |
| [`image\barcode\dmtxByteListInit`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L649) | `extern void dmtxByteListInit ( DmtxByteList * list , int length , DmtxByte value , DmtxPassFail * passFail )` |
| [`image\barcode\dmtxByteListPop`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L654) | `extern DmtxByte dmtxByteListPop ( DmtxByteList * list , DmtxPassFail * passFail )` |
| [`image\barcode\dmtxByteListPrint`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L655) | `extern void dmtxByteListPrint ( DmtxByteList * list , char * prefix )` |
| [`image\barcode\dmtxByteListPush`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L653) | `extern void dmtxByteListPush ( DmtxByteList * list , DmtxByte value , DmtxPassFail * passFail )` |
| [`image\barcode\dmtxDecodeCreate`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L571) | `extern DmtxDecode * dmtxDecodeCreate ( DmtxImage * img , int scale )` |
| [`image\barcode\dmtxDecodeCreateDiagnostic`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L580) | `extern unsigned char * dmtxDecodeCreateDiagnostic ( DmtxDecode * dec , int * totalBytes , int * headerBytes , int style )` |
| [`image\barcode\dmtxDecodeDestroy`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L572) | `extern DmtxPassFail dmtxDecodeDestroy ( DmtxDecode * * dec )` |
| [`image\barcode\dmtxDecodeGetCache`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L575) | `extern unsigned char * dmtxDecodeGetCache ( DmtxDecode * dec , int x , int y )` |
| [`image\barcode\dmtxDecodeGetPixelValue`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L576) | `extern DmtxPassFail dmtxDecodeGetPixelValue ( DmtxDecode * dec , int x , int y , int channel , int * value )` |
| [`image\barcode\dmtxDecodeGetProp`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L574) | `extern int dmtxDecodeGetProp ( DmtxDecode * dec , int prop )` |
| [`image\barcode\dmtxDecodeMatrixRegion`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L577) | `extern DmtxMessage * dmtxDecodeMatrixRegion ( DmtxDecode * dec , DmtxRegion * reg , int fix )` |
| [`image\barcode\dmtxDecodeMosaicRegion`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L579) | `extern DmtxMessage * dmtxDecodeMosaicRegion ( DmtxDecode * dec , DmtxRegion * reg , int fix )` |
| [`image\barcode\dmtxDecodePopulatedArray`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L578) | `extern DmtxMessage * dmtxDecodePopulatedArray ( int sizeIdx , DmtxMessage * msg , int fix )` |
| [`image\barcode\dmtxDecodeSetProp`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L573) | `extern DmtxPassFail dmtxDecodeSetProp ( DmtxDecode * dec , int prop , int value )` |
| [`image\barcode\dmtxDistanceAlongRay2`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L620) | `extern double dmtxDistanceAlongRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )` |
| [`image\barcode\dmtxDistanceFromRay2`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L619) | `extern double dmtxDistanceFromRay2 ( const DmtxRay2 * r , const DmtxVector2 * q )` |
| [`image\barcode\dmtxEncodeCreate`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L559) | `extern DmtxEncode * dmtxEncodeCreate ( void )` |
| [`image\barcode\dmtxEncodeDataMatrix`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L564) | `extern DmtxPassFail dmtxEncodeDataMatrix ( DmtxEncode * enc , int n , unsigned char * s , DmtxBoolean bReaderProgramming )` |
| [`image\barcode\dmtxEncodeDataMosaic`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L568) | `extern DmtxPassFail dmtxEncodeDataMosaic ( DmtxEncode * enc , int n , unsigned char * s )` |
| [`image\barcode\dmtxEncodeDestroy`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L560) | `extern DmtxPassFail dmtxEncodeDestroy ( DmtxEncode * * enc )` |
| [`image\barcode\dmtxEncodeGetProp`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L562) | `extern int dmtxEncodeGetProp ( DmtxEncode * enc , int prop )` |
| [`image\barcode\dmtxEncodeSetProp`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L561) | `extern DmtxPassFail dmtxEncodeSetProp ( DmtxEncode * enc , int prop , int value )` |
| [`image\barcode\dmtxGetBlockDataSize`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L644) | `extern int dmtxGetBlockDataSize ( int sizeIdx , int blockIdx )` |
| [`image\barcode\dmtxGetSymbolAttribute`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L643) | `extern int dmtxGetSymbolAttribute ( int attribute , int sizeIdx )` |
| [`image\barcode\dmtxHasReaderProgramming`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L658) | `extern DmtxBoolean dmtxHasReaderProgramming ( void )` |
| [`image\barcode\dmtxImageContainsFloat`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L606) | `extern DmtxBoolean dmtxImageContainsFloat ( DmtxImage * img , double x , double y )` |
| [`image\barcode\dmtxImageContainsInt`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L605) | `extern DmtxBoolean dmtxImageContainsInt ( DmtxImage * img , int margin , int x , int y )` |
| [`image\barcode\dmtxImageCreate`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L597) | `extern DmtxImage * dmtxImageCreate ( unsigned char * pxl , int width , int height , int pack )` |
| [`image\barcode\dmtxImageDestroy`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L598) | `extern DmtxPassFail dmtxImageDestroy ( DmtxImage * * img )` |
| [`image\barcode\dmtxImageGetByteOffset`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L602) | `extern int dmtxImageGetByteOffset ( DmtxImage * img , int x , int y )` |
| [`image\barcode\dmtxImageGetPixelValue`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L603) | `extern DmtxPassFail dmtxImageGetPixelValue ( DmtxImage * img , int x , int y , int channel , int * value )` |
| [`image\barcode\dmtxImageGetProp`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L601) | `extern int dmtxImageGetProp ( DmtxImage * img , int prop )` |
| [`image\barcode\dmtxImageSetChannel`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L599) | `extern DmtxPassFail dmtxImageSetChannel ( DmtxImage * img , int channelStart , int bitsPerChannel )` |
| [`image\barcode\dmtxImageSetPixelValue`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L604) | `extern DmtxPassFail dmtxImageSetPixelValue ( DmtxImage * img , int x , int y , int channel , int value )` |
| [`image\barcode\dmtxImageSetProp`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L600) | `extern DmtxPassFail dmtxImageSetProp ( DmtxImage * img , int prop , int value )` |
| [`image\barcode\dmtxMatrix3Copy`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L625) | `extern void dmtxMatrix3Copy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )` |
| [`image\barcode\dmtxMatrix3Identity`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L626) | `extern void dmtxMatrix3Identity ( DmtxMatrix3 m )` |
| [`image\barcode\dmtxMatrix3LineSkewSide`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L633) | `extern void dmtxMatrix3LineSkewSide ( DmtxMatrix3 m , double b0 , double b1 , double sz )` |
| [`image\barcode\dmtxMatrix3LineSkewSideInv`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L634) | `extern void dmtxMatrix3LineSkewSideInv ( DmtxMatrix3 m , double b0 , double b1 , double sz )` |
| [`image\barcode\dmtxMatrix3LineSkewTop`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L631) | `extern void dmtxMatrix3LineSkewTop ( DmtxMatrix3 m , double b0 , double b1 , double sz )` |
| [`image\barcode\dmtxMatrix3LineSkewTopInv`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L632) | `extern void dmtxMatrix3LineSkewTopInv ( DmtxMatrix3 m , double b0 , double b1 , double sz )` |
| [`image\barcode\dmtxMatrix3Multiply`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L635) | `extern void dmtxMatrix3Multiply ( DmtxMatrix3 mOut , DmtxMatrix3 m0 , DmtxMatrix3 m1 )` |
| [`image\barcode\dmtxMatrix3MultiplyBy`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L636) | `extern void dmtxMatrix3MultiplyBy ( DmtxMatrix3 m0 , DmtxMatrix3 m1 )` |
| [`image\barcode\dmtxMatrix3Print`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L639) | `extern void dmtxMatrix3Print ( DmtxMatrix3 m )` |
| [`image\barcode\dmtxMatrix3Rotate`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L628) | `extern void dmtxMatrix3Rotate ( DmtxMatrix3 m , double angle )` |
| [`image\barcode\dmtxMatrix3Scale`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L629) | `extern void dmtxMatrix3Scale ( DmtxMatrix3 m , double sx , double sy )` |
| [`image\barcode\dmtxMatrix3Shear`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L630) | `extern void dmtxMatrix3Shear ( DmtxMatrix3 m , double shx , double shy )` |
| [`image\barcode\dmtxMatrix3Translate`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L627) | `extern void dmtxMatrix3Translate ( DmtxMatrix3 m , double tx , double ty )` |
| [`image\barcode\dmtxMatrix3VMultiply`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L637) | `extern int dmtxMatrix3VMultiply ( DmtxVector2 * vOut , DmtxVector2 * vIn , DmtxMatrix3 m )` |
| [`image\barcode\dmtxMatrix3VMultiplyBy`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L638) | `extern int dmtxMatrix3VMultiplyBy ( DmtxVector2 * v , DmtxMatrix3 m )` |
| [`image\barcode\dmtxMessageCreate`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L593) | `extern DmtxMessage * dmtxMessageCreate ( int sizeIdx , int symbolFormat )` |
| [`image\barcode\dmtxMessageDestroy`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L594) | `extern DmtxPassFail dmtxMessageDestroy ( DmtxMessage * * msg )` |
| [`image\barcode\dmtxPointAlongRay2`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L622) | `extern DmtxPassFail dmtxPointAlongRay2 ( DmtxVector2 * point , const DmtxRay2 * r , double t )` |
| [`image\barcode\dmtxRay2Intersect`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L621) | `extern DmtxPassFail dmtxRay2Intersect ( DmtxVector2 * point , const DmtxRay2 * p0 , const DmtxRay2 * p1 )` |
| [`image\barcode\dmtxRegionCreate`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L583) | `extern DmtxRegion * dmtxRegionCreate ( DmtxRegion * reg )` |
| [`image\barcode\dmtxRegionDestroy`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L584) | `extern DmtxPassFail dmtxRegionDestroy ( DmtxRegion * * reg )` |
| [`image\barcode\dmtxRegionFindNext`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L585) | `extern DmtxRegion * dmtxRegionFindNext ( DmtxDecode * dec , DmtxTime * timeout )` |
| [`image\barcode\dmtxRegionFindNextDeterministic`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L586) | `extern DmtxRegion * dmtxRegionFindNextDeterministic ( DmtxDecode * dec , DmtxScanConstraint * constraint )` |
| [`image\barcode\dmtxRegionScanPixel`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L587) | `extern DmtxRegion * dmtxRegionScanPixel ( DmtxDecode * dec , int x , int y )` |
| [`image\barcode\dmtxRegionUpdateCorners`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L588) | `extern DmtxPassFail dmtxRegionUpdateCorners ( DmtxDecode * dec , DmtxRegion * reg , DmtxVector2 p00 , DmtxVector2 p10 , DmtxVector2 p11 , DmtxVector2 p01 )` |
| [`image\barcode\dmtxRegionUpdateXfrms`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L590) | `extern DmtxPassFail dmtxRegionUpdateXfrms ( DmtxDecode * dec , DmtxRegion * reg )` |
| [`image\barcode\dmtxSymbolModuleStatus`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L642) | `extern int dmtxSymbolModuleStatus ( DmtxMessage * mapping , int sizeIdx , int row , int col )` |
| [`image\barcode\dmtxTimeAdd`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L555) | `extern DmtxTime dmtxTimeAdd ( DmtxTime t , long msec )` |
| [`image\barcode\dmtxTimeExceeded`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L556) | `extern int dmtxTimeExceeded ( DmtxTime timeout )` |
| [`image\barcode\dmtxTimeNow`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L554) | `extern DmtxTime dmtxTimeNow ( void )` |
| [`image\barcode\dmtxVector2Add`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L610) | `extern DmtxVector2 * dmtxVector2Add ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )` |
| [`image\barcode\dmtxVector2AddTo`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L609) | `extern DmtxVector2 * dmtxVector2AddTo ( DmtxVector2 * v1 , const DmtxVector2 * v2 )` |
| [`image\barcode\dmtxVector2Cross`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L615) | `extern double dmtxVector2Cross ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )` |
| [`image\barcode\dmtxVector2Dot`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L617) | `extern double dmtxVector2Dot ( const DmtxVector2 * v1 , const DmtxVector2 * v2 )` |
| [`image\barcode\dmtxVector2Mag`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L618) | `extern double dmtxVector2Mag ( const DmtxVector2 * v )` |
| [`image\barcode\dmtxVector2Norm`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L616) | `extern double dmtxVector2Norm ( DmtxVector2 * v )` |
| [`image\barcode\dmtxVector2Scale`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L614) | `extern DmtxVector2 * dmtxVector2Scale ( DmtxVector2 * vOut , const DmtxVector2 * v , double s )` |
| [`image\barcode\dmtxVector2ScaleBy`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L613) | `extern DmtxVector2 * dmtxVector2ScaleBy ( DmtxVector2 * v , double s )` |
| [`image\barcode\dmtxVector2Sub`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L612) | `extern DmtxVector2 * dmtxVector2Sub ( DmtxVector2 * vOut , const DmtxVector2 * v1 , const DmtxVector2 * v2 )` |
| [`image\barcode\dmtxVector2SubFrom`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L611) | `extern DmtxVector2 * dmtxVector2SubFrom ( DmtxVector2 * v1 , const DmtxVector2 * v2 )` |
| [`image\barcode\dmtxVersion`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L657) | `extern char * dmtxVersion ( void )` |
| [`image\barcode\getSizeIdxFromSymbolDimension`](../../third_party/lmx_c99_compact/vendor/libdmtx/dmtx.h#L645) | `extern int getSizeIdxFromSymbolDimension ( int rows , int cols )` |

[All operator groups](../operators.en.md)
