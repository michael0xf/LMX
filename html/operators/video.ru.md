# Видео

[Все группы операторов](../operators.ru.md)

Группа: `video`.

## Библиотеки

- [h264bsd](#library-media-h264bsd)
- [jo_mpeg](#library-media-jo-mpeg)
- [minih264](#library-media-minih264)
- [nestegg](#library-media-nestegg)
- [pl_mpeg](#library-media-pl-mpeg)

<a id="library-media-h264bsd"></a>
## h264bsd

Декодирование H.264 и скалярные операции кодовых слов в профиле без NEON.

[Справка библиотеки](../../docs/core_catalog/bindings/media_h264bsd.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_h264bsd.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_h264bsd.lmx)

### Пример

Восьмибитное кодовое слово 00000001, выровненное вправо, содержит семь ведущих нулей.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_h264bsd\capi_d95083c99fbd0633(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `value` | `1` — Right-aligned code word. |
| `length` | `8` — Number of meaningful bits. |

Условия примера:

- Select the non-H264DEC\_NEON signature with both value and length; the NEON configuration has a different declaration.

В проверке примера ожидается: `7`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_h264bsd.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `h264bsd/src/h264bsd_byte_stream.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdExtractNalUnit`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_byte_stream.h#L51) | `u32 h264bsdExtractNalUnit ( u8 * pByteStream , u32 len , strmData_t * pStrmData , u32 * readBytes )` |

#### `h264bsd/src/h264bsd_cavlc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdDecodeResidualBlockCavlc`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_cavlc.h#L52) | `u32 h264bsdDecodeResidualBlockCavlc ( strmData_t * pStrmData , i32 * coeffLevel , i32 nc , u32 maxNumCoeff )` |

#### `h264bsd/src/h264bsd_conceal.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdConceal`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_conceal.h#L52) | `u32 h264bsdConceal ( storage_t * pStorage , image_t * currImage , u32 sliceType )` |

#### `h264bsd/src/h264bsd_deblocking.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdFilterPicture`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_deblocking.h#L52) | `void h264bsdFilterPicture ( image_t * image , mbStorage_t * mb )` |

#### `h264bsd/src/h264bsd_decoder.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdAlloc`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L88) | `storage_t * h264bsdAlloc ( )` |
| [`video\h264bsdCheckValidParamSets`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L82) | `u32 h264bsdCheckValidParamSets ( storage_t * pStorage )` |
| [`video\h264bsdConvertToBGRA`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L92) | `void h264bsdConvertToBGRA ( u32 width , u32 height , u8 * data , u32 * pOutput )` |
| [`video\h264bsdConvertToRGBA`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L91) | `void h264bsdConvertToRGBA ( u32 width , u32 height , u8 * data , u32 * pOutput )` |
| [`video\h264bsdConvertToYCbCrA`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L93) | `void h264bsdConvertToYCbCrA ( u32 width , u32 height , u8 * data , u32 * pOutput )` |
| [`video\h264bsdCroppingParams`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L78) | `void h264bsdCroppingParams ( storage_t * pStorage , u32 * croppingFlag , u32 * left , u32 * width , u32 * top , u32 * height )` |
| [`video\h264bsdDecode`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L65) | `u32 h264bsdDecode ( storage_t * pStorage , u8 * byteStrm , u32 len , u32 picId , u32 * readBytes )` |
| [`video\h264bsdFlushBuffer`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L84) | `void h264bsdFlushBuffer ( storage_t * pStorage )` |
| [`video\h264bsdFree`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L89) | `void h264bsdFree ( storage_t * pStorage )` |
| [`video\h264bsdInit`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L64) | `u32 h264bsdInit ( storage_t * pStorage , u32 noOutputReordering )` |
| [`video\h264bsdMatrixCoefficients`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L77) | `u32 h264bsdMatrixCoefficients ( storage_t * pStorage )` |
| [`video\h264bsdNextOutputPicture`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L69) | `u8 * h264bsdNextOutputPicture ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )` |
| [`video\h264bsdNextOutputPictureBGRA`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L71) | `u32 * h264bsdNextOutputPictureBGRA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )` |
| [`video\h264bsdNextOutputPictureRGBA`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L70) | `u32 * h264bsdNextOutputPictureRGBA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )` |
| [`video\h264bsdNextOutputPictureYCbCrA`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L72) | `u32 * h264bsdNextOutputPictureYCbCrA ( storage_t * pStorage , u32 * picId , u32 * isIdrPic , u32 * numErrMbs )` |
| [`video\h264bsdPicHeight`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L75) | `u32 h264bsdPicHeight ( storage_t * pStorage )` |
| [`video\h264bsdPicWidth`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L74) | `u32 h264bsdPicWidth ( storage_t * pStorage )` |
| [`video\h264bsdProfile`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L86) | `u32 h264bsdProfile ( storage_t * pStorage )` |
| [`video\h264bsdSampleAspectRatio`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L80) | `void h264bsdSampleAspectRatio ( storage_t * pStorage , u32 * sarWidth , u32 * sarHeight )` |
| [`video\h264bsdShutdown`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L67) | `void h264bsdShutdown ( storage_t * pStorage )` |
| [`video\h264bsdVideoRange`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_decoder.h#L76) | `u32 h264bsdVideoRange ( storage_t * pStorage )` |

#### `h264bsd/src/h264bsd_dpb.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdAllocateDpbImage`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L120) | `u8 * h264bsdAllocateDpbImage ( dpbStorage_t * dpb )` |
| [`video\h264bsdCheckGapsInFrameNum`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L140) | `u32 h264bsdCheckGapsInFrameNum ( dpbStorage_t * dpb , u32 frameNum , u32 isRefPic , u32 gapsAllowed )` |
| [`video\h264bsdDpbOutputPicture`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L143) | `dpbOutPicture_t * h264bsdDpbOutputPicture ( dpbStorage_t * dpb )` |
| [`video\h264bsdFlushDpb`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L145) | `void h264bsdFlushDpb ( dpbStorage_t * dpb )` |
| [`video\h264bsdFreeDpb`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L147) | `void h264bsdFreeDpb ( dpbStorage_t * dpb )` |
| [`video\h264bsdGetRefPicData`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L122) | `u8 * h264bsdGetRefPicData ( dpbStorage_t * dpb , u32 index )` |
| [`video\h264bsdInitDpb`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L102) | `u32 h264bsdInitDpb ( dpbStorage_t * dpb , u32 picSizeInMbs , u32 dpbSize , u32 numRefFrames , u32 maxFrameNum , u32 noReordering )` |
| [`video\h264bsdInitRefPicList`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L118) | `void h264bsdInitRefPicList ( dpbStorage_t * dpb )` |
| [`video\h264bsdMarkDecRefPic`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L130) | `u32 h264bsdMarkDecRefPic ( dpbStorage_t * dpb , decRefPicMarking_t * mark , image_t * image , u32 frameNum , i32 picOrderCnt , u32 isIdr , u32 picId , u32 numErrMbs )` |
| [`video\h264bsdReorderRefPicList`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L124) | `u32 h264bsdReorderRefPicList ( dpbStorage_t * dpb , refPicListReordering_t * order , u32 currFrameNum , u32 numRefIdxActive )` |
| [`video\h264bsdResetDpb`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_dpb.h#L110) | `u32 h264bsdResetDpb ( dpbStorage_t * dpb , u32 picSizeInMbs , u32 dpbSize , u32 numRefFrames , u32 maxFrameNum , u32 noReordering )` |

#### `h264bsd/src/h264bsd_image.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdWriteMacroblock`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_image.h#L61) | `void h264bsdWriteMacroblock ( image_t * image , u8 * data )` |
| [`video\h264bsdWriteOutputBlocks`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_image.h#L64) | `void h264bsdWriteOutputBlocks ( image_t * image , u32 mbNum , u8 * data , i32 residual [ ] [ 16 ] )` |

#### `h264bsd/src/h264bsd_inter_prediction.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdInterPrediction`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_inter_prediction.h#L53) | `u32 h264bsdInterPrediction ( mbStorage_t * pMb , macroblockLayer_t * pMbLayer , dpbStorage_t * dpb , u32 mbNum , image_t * image , u8 * data )` |

#### `h264bsd/src/h264bsd_intra_prediction.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdGetNeighbourPels`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_intra_prediction.h#L64) | `void h264bsdGetNeighbourPels ( image_t * image , u8 * above , u8 * left , u32 mbNum )` |
| [`video\h264bsdIntra16x16Prediction`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_intra_prediction.h#L58) | `u32 h264bsdIntra16x16Prediction ( mbStorage_t * pMb , u8 * data , i32 residual [ ] [ 16 ] , u8 * above , u8 * left , u32 constrainedIntraPred )` |
| [`video\h264bsdIntra4x4Prediction`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_intra_prediction.h#L55) | `u32 h264bsdIntra4x4Prediction ( mbStorage_t * pMb , u8 * data , macroblockLayer_t * mbLayer , u8 * above , u8 * left , u32 constrainedIntraPred )` |
| [`video\h264bsdIntraChromaPrediction`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_intra_prediction.h#L61) | `u32 h264bsdIntraChromaPrediction ( mbStorage_t * pMb , u8 * data , i32 residual [ ] [ 16 ] , u8 * above , u8 * left , u32 predMode , u32 constrainedIntraPred )` |
| [`video\h264bsdIntraPrediction`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_intra_prediction.h#L52) | `u32 h264bsdIntraPrediction ( mbStorage_t * pMb , macroblockLayer_t * mbLayer , image_t * image , u32 mbNum , u32 constrainedIntraPred , u8 * data )` |

#### `h264bsd/src/h264bsd_macroblock_layer.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdClearMbLayer`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_macroblock_layer.h#L208) | `u32 h264bsdClearMbLayer ( macroblockLayer_t * pMbLayer , u32 size )` |
| [`video\h264bsdDecodeMacroblock`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_macroblock_layer.h#L200) | `u32 h264bsdDecodeMacroblock ( mbStorage_t * pMb , macroblockLayer_t * pMbLayer , image_t * currImage , dpbStorage_t * dpb , i32 * qpY , u32 mbNum , u32 constrainedIntraPredFlag , u8 * data )` |
| [`video\h264bsdDecodeMacroblockLayer`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_macroblock_layer.h#L191) | `u32 h264bsdDecodeMacroblockLayer ( strmData_t * pStrmData , macroblockLayer_t * pMbLayer , mbStorage_t * pMb , u32 sliceType , u32 numRefIdxActive )` |
| [`video\h264bsdMbPartPredMode`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_macroblock_layer.h#L206) | `mbPartPredMode_e h264bsdMbPartPredMode ( mbType_e mbType )` |
| [`video\h264bsdNumMbPart`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_macroblock_layer.h#L195) | `u32 h264bsdNumMbPart ( mbType_e mbType )` |
| [`video\h264bsdNumSubMbPart`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_macroblock_layer.h#L196) | `u32 h264bsdNumSubMbPart ( subMbType_e subMbType )` |
| [`video\h264bsdPredModeIntra16x16`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_macroblock_layer.h#L204) | `u32 h264bsdPredModeIntra16x16 ( mbType_e mbType )` |
| [`video\h264bsdSubMbPartMode`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_macroblock_layer.h#L198) | `subMbPartMode_e h264bsdSubMbPartMode ( subMbType_e subMbType )` |

#### `h264bsd/src/h264bsd_nal_unit.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdDecodeNalUnit`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_nal_unit.h#L74) | `u32 h264bsdDecodeNalUnit ( strmData_t * pStrmData , nalUnit_t * pNalUnit )` |

#### `h264bsd/src/h264bsd_neighbour.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdGetNeighbourMb`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_neighbour.h#L69) | `mbStorage_t * h264bsdGetNeighbourMb ( mbStorage_t * pMb , neighbourMb_e neighbour )` |
| [`video\h264bsdInitMbNeighbours`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_neighbour.h#L66) | `void h264bsdInitMbNeighbours ( mbStorage_t * pMbStorage , u32 picWidth , u32 picSizeInMbs )` |
| [`video\h264bsdIsNeighbourAvailable`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_neighbour.h#L71) | `u32 h264bsdIsNeighbourAvailable ( mbStorage_t * pMb , mbStorage_t * pNeighbour )` |
| [`video\h264bsdNeighbour4x4BlockA`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_neighbour.h#L73) | `const neighbour_t * h264bsdNeighbour4x4BlockA ( u32 blockIndex )` |
| [`video\h264bsdNeighbour4x4BlockB`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_neighbour.h#L74) | `const neighbour_t * h264bsdNeighbour4x4BlockB ( u32 blockIndex )` |
| [`video\h264bsdNeighbour4x4BlockC`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_neighbour.h#L75) | `const neighbour_t * h264bsdNeighbour4x4BlockC ( u32 blockIndex )` |
| [`video\h264bsdNeighbour4x4BlockD`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_neighbour.h#L76) | `const neighbour_t * h264bsdNeighbour4x4BlockD ( u32 blockIndex )` |

#### `h264bsd/src/h264bsd_pic_order_cnt.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdDecodePicOrderCnt`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_pic_order_cnt.h#L65) | `i32 h264bsdDecodePicOrderCnt ( pocStorage_t * poc , seqParamSet_t * sps , sliceHeader_t * sliceHeader , nalUnit_t * pNalUnit )` |

#### `h264bsd/src/h264bsd_pic_param_set.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdDecodePicParamSet`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_pic_param_set.h#L74) | `u32 h264bsdDecodePicParamSet ( strmData_t * pStrmData , picParamSet_t * pPicParamSet )` |

#### `h264bsd/src/h264bsd_reconstruct.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdFillBlock`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L72) | `void h264bsdFillBlock ( u8 * ref , u8 * fill , i32 x0 , i32 y0 , u32 width , u32 height , u32 blockWidth , u32 blockHeight , u32 fillScanLength )` |
| [`video\h264bsdFillRow7`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L203) | `void h264bsdFillRow7 ( u8 * ref , u8 * fill , i32 left , i32 center , i32 right )` |
| [`video\h264bsdInterpolateChromaHor`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L83) | `void h264bsdInterpolateChromaHor ( u8 * pRef , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 xFrac , u32 chromaPartWidth , u32 chromaPartHeight )` |
| [`video\h264bsdInterpolateChromaHorVer`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L105) | `void h264bsdInterpolateChromaHorVer ( u8 * ref , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 xFrac , u32 yFrac , u32 chromaPartWidth , u32 chromaPartHeight )` |
| [`video\h264bsdInterpolateChromaVer`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L94) | `void h264bsdInterpolateChromaVer ( u8 * pRef , u8 * predPartChroma , i32 x0 , i32 y0 , u32 width , u32 height , u32 yFrac , u32 chromaPartWidth , u32 chromaPartHeight )` |
| [`video\h264bsdInterpolateHorHalf`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L138) | `void h264bsdInterpolateHorHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )` |
| [`video\h264bsdInterpolateHorQuarter`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L148) | `void h264bsdInterpolateHorQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horOffset )` |
| [`video\h264bsdInterpolateHorVerQuarter`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L159) | `void h264bsdInterpolateHorVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horVerOffset )` |
| [`video\h264bsdInterpolateMidHalf`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L170) | `void h264bsdInterpolateMidHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )` |
| [`video\h264bsdInterpolateMidHorQuarter`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L191) | `void h264bsdInterpolateMidHorQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 horOffset )` |
| [`video\h264bsdInterpolateMidVerQuarter`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L180) | `void h264bsdInterpolateMidVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 verOffset )` |
| [`video\h264bsdInterpolateVerHalf`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L117) | `void h264bsdInterpolateVerHalf ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight )` |
| [`video\h264bsdInterpolateVerQuarter`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L127) | `void h264bsdInterpolateVerQuarter ( u8 * ref , u8 * mb , i32 x0 , i32 y0 , u32 width , u32 height , u32 partWidth , u32 partHeight , u32 verOffset )` |
| [`video\h264bsdPredictSamples`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_reconstruct.h#L52) | `void h264bsdPredictSamples ( u8 * data , mv_t * mv , image_t * refPic , u32 xA , u32 yA , u32 partX , u32 partY , u32 partWidth , u32 partHeight )` |

#### `h264bsd/src/h264bsd_sei.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdDecodeSeiMessage`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_sei.h#L246) | `u32 h264bsdDecodeSeiMessage ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , seiMessage_t * pSeiMessage , u32 numSliceGroups )` |

#### `h264bsd/src/h264bsd_seq_param_set.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdCompareSeqParamSets`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_seq_param_set.h#L84) | `u32 h264bsdCompareSeqParamSets ( seqParamSet_t * pSps1 , seqParamSet_t * pSps2 )` |
| [`video\h264bsdDecodeSeqParamSet`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_seq_param_set.h#L81) | `u32 h264bsdDecodeSeqParamSet ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet )` |

#### `h264bsd/src/h264bsd_slice_data.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdDecodeSliceData`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_data.h#L54) | `u32 h264bsdDecodeSliceData ( strmData_t * pStrmData , storage_t * pStorage , image_t * currImage , sliceHeader_t * pSliceHeader )` |
| [`video\h264bsdMarkSliceCorrupted`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_data.h#L57) | `void h264bsdMarkSliceCorrupted ( storage_t * pStorage , u32 firstMbInSlice )` |

#### `h264bsd/src/h264bsd_slice_group_map.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdDecodeSliceGroupMap`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_group_map.h#L53) | `void h264bsdDecodeSliceGroupMap ( u32 * map , picParamSet_t * pps , u32 sliceGroupChangeCycle , u32 picWidth , u32 picHeight )` |

#### `h264bsd/src/h264bsd_slice_header.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdCheckDeltaPicOrderCnt`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_header.h#L166) | `u32 h264bsdCheckDeltaPicOrderCnt ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , u32 picOrderPresentFlag , i32 * deltaPicOrderCnt )` |
| [`video\h264bsdCheckDeltaPicOrderCntBottom`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_header.h#L160) | `u32 h264bsdCheckDeltaPicOrderCntBottom ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , i32 * deltaPicOrderCntBottom )` |
| [`video\h264bsdCheckFrameNum`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_header.h#L143) | `u32 h264bsdCheckFrameNum ( strmData_t * pStrmData , u32 maxFrameNum , u32 * frameNum )` |
| [`video\h264bsdCheckIdrPicId`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_header.h#L148) | `u32 h264bsdCheckIdrPicId ( strmData_t * pStrmData , u32 maxFrameNum , nalUnitType_e nalUnitType , u32 * idrPicId )` |
| [`video\h264bsdCheckPicOrderCntLsb`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_header.h#L154) | `u32 h264bsdCheckPicOrderCntLsb ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , nalUnitType_e nalUnitType , u32 * picOrderCntLsb )` |
| [`video\h264bsdCheckPpsId`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_header.h#L141) | `u32 h264bsdCheckPpsId ( strmData_t * pStrmData , u32 * ppsId )` |
| [`video\h264bsdCheckPriorPicsFlag`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_header.h#L180) | `u32 h264bsdCheckPriorPicsFlag ( u32 * noOutputOfPriorPicsFlag , const strmData_t * pStrmData , const seqParamSet_t * pSeqParamSet , const picParamSet_t * pPicParamSet , nalUnitType_e nalUnitType )` |
| [`video\h264bsdCheckRedundantPicCnt`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_header.h#L173) | `u32 h264bsdCheckRedundantPicCnt ( strmData_t * pStrmData , seqParamSet_t * pSeqParamSet , picParamSet_t * pPicParamSet , nalUnitType_e nalUnitType , u32 * redundantPicCnt )` |
| [`video\h264bsdDecodeSliceHeader`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_slice_header.h#L135) | `u32 h264bsdDecodeSliceHeader ( strmData_t * pStrmData , sliceHeader_t * pSliceHeader , seqParamSet_t * pSeqParamSet , picParamSet_t * pPicParamSet , nalUnit_t * pNalUnit )` |

#### `h264bsd/src/h264bsd_storage.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdActivateParamSets`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_storage.h#L164) | `u32 h264bsdActivateParamSets ( storage_t * pStorage , u32 ppsId , u32 isIdr )` |
| [`video\h264bsdCheckAccessUnitBoundary`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_storage.h#L168) | `u32 h264bsdCheckAccessUnitBoundary ( strmData_t * strm , nalUnit_t * nuNext , storage_t * storage , u32 * accessUnitBoundaryFlag )` |
| [`video\h264bsdComputeSliceGroupMap`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_storage.h#L165) | `void h264bsdComputeSliceGroupMap ( storage_t * pStorage , u32 sliceGroupChangeCycle )` |
| [`video\h264bsdInitStorage`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_storage.h#L158) | `void h264bsdInitStorage ( storage_t * pStorage )` |
| [`video\h264bsdIsEndOfPicture`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_storage.h#L161) | `u32 h264bsdIsEndOfPicture ( storage_t * pStorage )` |
| [`video\h264bsdIsStartOfPicture`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_storage.h#L160) | `u32 h264bsdIsStartOfPicture ( storage_t * pStorage )` |
| [`video\h264bsdResetStorage`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_storage.h#L159) | `void h264bsdResetStorage ( storage_t * pStorage )` |
| [`video\h264bsdStorePicParamSet`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_storage.h#L163) | `u32 h264bsdStorePicParamSet ( storage_t * pStorage , picParamSet_t * pPicParamSet )` |
| [`video\h264bsdStoreSeqParamSet`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_storage.h#L162) | `u32 h264bsdStoreSeqParamSet ( storage_t * pStorage , seqParamSet_t * pSeqParamSet )` |
| [`video\h264bsdValidParamSets`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_storage.h#L174) | `u32 h264bsdValidParamSets ( storage_t * pStorage )` |

#### `h264bsd/src/h264bsd_stream.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdFlushBits`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_stream.h#L63) | `u32 h264bsdFlushBits ( strmData_t * pStrmData , u32 numBits )` |
| [`video\h264bsdGetBits`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_stream.h#L59) | `u32 h264bsdGetBits ( strmData_t * pStrmData , u32 numBits )` |
| [`video\h264bsdIsByteAligned`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_stream.h#L65) | `u32 h264bsdIsByteAligned ( strmData_t * )` |
| [`video\h264bsdShowBits32`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_stream.h#L61) | `u32 h264bsdShowBits32 ( strmData_t * pStrmData )` |

#### `h264bsd/src/h264bsd_transform.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdProcessBlock`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_transform.h#L50) | `u32 h264bsdProcessBlock ( i32 * data , u32 qp , u32 skip , u32 coeffMap )` |
| [`video\h264bsdProcessChromaDc`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_transform.h#L52) | `void h264bsdProcessChromaDc ( i32 * data , u32 qp )` |
| [`video\h264bsdProcessLumaDc`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_transform.h#L51) | `void h264bsdProcessLumaDc ( i32 * data , u32 qp )` |

#### `h264bsd/src/h264bsd_util.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\abs`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_util.h#L178) | `i32 abs ( i32 a )` |
| [`video\clip`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_util.h#L179) | `i32 clip ( i32 x , i32 y , i32 z )` |
| [`video\h264bsdCountLeadingZeros`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_util.h#L166) | `u32 h264bsdCountLeadingZeros ( u32 value , u32 length )` |
| [`video\h264bsdMoreRbspData`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_util.h#L172) | `u32 h264bsdMoreRbspData ( strmData_t * strmData )` |
| [`video\h264bsdNextMbAddress`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_util.h#L174) | `u32 h264bsdNextMbAddress ( u32 * pSliceGroupMap , u32 picSizeInMbs , u32 currMbAddr )` |
| [`video\h264bsdRbspTrailingBits`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_util.h#L170) | `u32 h264bsdRbspTrailingBits ( strmData_t * strmData )` |
| [`video\h264bsdSetCurrImageMbPointers`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_util.h#L176) | `void h264bsdSetCurrImageMbPointers ( image_t * image , u32 mbNum )` |

#### `h264bsd/src/h264bsd_vlc.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdDecodeExpGolombMapped`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_vlc.h#L57) | `u32 h264bsdDecodeExpGolombMapped ( strmData_t * pStrmData , u32 * value , u32 isIntra )` |
| [`video\h264bsdDecodeExpGolombSigned`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_vlc.h#L55) | `u32 h264bsdDecodeExpGolombSigned ( strmData_t * pStrmData , i32 * value )` |
| [`video\h264bsdDecodeExpGolombTruncated`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_vlc.h#L60) | `u32 h264bsdDecodeExpGolombTruncated ( strmData_t * pStrmData , u32 * value , u32 greaterThanOne )` |
| [`video\h264bsdDecodeExpGolombUnsigned`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_vlc.h#L53) | `u32 h264bsdDecodeExpGolombUnsigned ( strmData_t * pStrmData , u32 * value )` |

#### `h264bsd/src/h264bsd_vui.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\h264bsdDecodeVuiParameters`](../../third_party/lmx_c99_compact/vendor/h264bsd/src/h264bsd_vui.h#L127) | `u32 h264bsdDecodeVuiParameters ( strmData_t * pStrmData , vuiParameters_t * pVuiParameters )` |

<a id="library-media-jo-mpeg"></a>
## jo_mpeg

Запись кадров MPEG в FILE вызывающего через C99-интерфейс. Кодер имеет тип результата void.

[Справка библиотеки](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_jo_mpeg.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_jo_mpeg.lmx)

### Пример

Кодирование чёрного кадра RGBX 16 × 16 при 30 fps и проверка заголовка последовательности MPEG.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_jo_mpeg\capi_4b1df25f0240a045(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `fp` | Writable seekable binary FILE opened for an isolated temporary output; ownership remains with the fixture. |
| `rgbx` | Exactly 16\*16\*4 readable RGBX bytes initialized to zero. |
| `width` | `16` — Frame width. |
| `height` | `16` — Frame height. |
| `fps` | `30` — Requested frame rate. |

Условия примера:

- After the call the fixture flushes and rewinds or closes/reopens its own output before observing bytes; it checks I/O failures independently.
- There is no scalar return value to dereference; inspect the actual encoded output.
- Close the stream and remove only the isolated fixture file after verification.

В проверке примера ожидается: `435`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_jo_mpeg.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\jo_write_mpeg`](../../third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L44) | `extern void jo_write_mpeg ( FILE * fp , const unsigned char * rgbx , int width , int height , int fps )` |

<a id="library-media-minih264"></a>
## minih264

Кодирование H.264 с постоянной и временной памятью вызывающего после проверки параметров кадра.

[Справка библиотеки](../../docs/core_catalog/bindings/media_minih264.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_minih264.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_minih264.lmx)

### Пример

Отклонение нечётной ширины 15 с H264E_STATUS_SIZE_NOT_MULTIPLE_2 до расчёта размеров памяти.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_minih264\capi_456860c95259f83f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `param` | Complete zero-initialized H264E\_create\_param\_t with width=15,height=16,const\_input\_flag=1 and num\_layers=1 when SVC is configured; other flags and counts remain zero. |
| `sizeof_persist` | Writable native int initialized to sentinel 77. |
| `sizeof_scratch` | Writable native int initialized to sentinel 88. |

В проверке примера ожидается: `5`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_minih264.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\H264E_encode`](../../third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L291) | Encode single video frame `int H264E_encode ( H264E_persist_t * enc , H264E_scratch_t * scratch , const H264E_run_param_t * run_param , H264E_io_yuv_t * frame , unsigned char * * coded_data , int * sizeof_coded_data )` |
| [`video\H264E_init`](../../third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L277) | `int H264E_init ( H264E_persist_t * enc , const H264E_create_param_t * param )` |
| [`video\H264E_set_vbv_state`](../../third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L308) | This is a "hack" function to set internal rate-control state Note that encoder allows application to completely override rate-control, so this function should be used only by lazy coders, who just want to change VBV size, without implementing custom rate-control. `void H264E_set_vbv_state ( H264E_persist_t * enc , int vbv_size_bytes , int vbv_fullness_bytes )` |
| [`video\H264E_sizeof`](../../third_party/lmx_c99_compact/vendor/minih264/minih264e.h#L264) | `int H264E_sizeof ( const H264E_create_param_t * param , int * sizeof_persist , int * sizeof_scratch )` |

<a id="library-media-nestegg"></a>
## nestegg

Демультиплексирование WebM/Matroska и проверка заголовков контейнера без сетевого соединения.

[Справка библиотеки](../../docs/core_catalog/bindings/media_nestegg.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_nestegg.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_nestegg.lmx)

### Пример

Четыре нулевых байта не являются началом EBML-заголовка WebM.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_nestegg\capi_10edd758cdb5fa82(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `buffer` | Exactly four readable zero bytes. |
| `length` | `4` — Actual byte count. |

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_nestegg.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\nestegg_destroy`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L233) | Destroy a nestegg context and free associated memory. `void nestegg_destroy ( nestegg * context )` |
| [`video\nestegg_duration`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L240) | Query the duration of the media stream in nanoseconds. `int nestegg_duration ( nestegg * context , uint64_t * duration )` |
| [`video\nestegg_free_packet`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L423) | Destroy a nestegg\_packet and free associated memory. `void nestegg_free_packet ( nestegg_packet * packet )` |
| [`video\nestegg_get_cue_point`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L268) | Query the start and end offset for a particular cluster. `int nestegg_get_cue_point ( nestegg * context , unsigned int cluster_num , int64_t max_offset , int64_t * start_pos , int64_t * end_pos , uint64_t * tstamp )` |
| [`video\nestegg_has_cues`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L552) | Query the presence of cues. `int nestegg_has_cues ( nestegg * context )` |
| [`video\nestegg_init`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L229) | Initialize a nestegg context. `int nestegg_init ( nestegg * * context , nestegg_io io , nestegg_log callback , int64_t max_offset )` |
| [`video\nestegg_offset_seek`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L279) | `int nestegg_offset_seek ( nestegg * context , uint64_t offset )` |
| [`video\nestegg_packet_additional_data`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L482) | Get a pointer to additional data with identifier id of additional packet data. `int nestegg_packet_additional_data ( nestegg_packet * packet , unsigned int id , unsigned char * * data , size_t * length )` |
| [`video\nestegg_packet_count`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L459) | Query the number of data chunks contained in packet. `int nestegg_packet_count ( nestegg_packet * packet , unsigned int * count )` |
| [`video\nestegg_packet_data`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L469) | Get a pointer to chunk number item of packet data. `int nestegg_packet_data ( nestegg_packet * packet , unsigned int item , unsigned char * * data , size_t * length )` |
| [`video\nestegg_packet_discard_padding`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L490) | `int nestegg_packet_discard_padding ( nestegg_packet * packet , int64_t * discard_padding )` |
| [`video\nestegg_packet_duration`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L452) | Query the duration in nanoseconds of packet. `int nestegg_packet_duration ( nestegg_packet * packet , uint64_t * duration )` |
| [`video\nestegg_packet_encryption`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L504) | Query if a packet is encrypted. `int nestegg_packet_encryption ( nestegg_packet * packet )` |
| [`video\nestegg_packet_end_offset`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L546) | Query the logical stream position after a packet has been fully read. `int nestegg_packet_end_offset ( nestegg_packet * packet , int64_t * end_offset )` |
| [`video\nestegg_packet_has_keyframe`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L431) | Query the keyframe status for a given packet. `int nestegg_packet_has_keyframe ( nestegg_packet * packet )` |
| [`video\nestegg_packet_iv`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L515) | Query the IV for an encrypted packet. `int nestegg_packet_iv ( nestegg_packet * packet , unsigned char const * * iv , size_t * length )` |
| [`video\nestegg_packet_offsets`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L526) | Query the packet for offsets. `int nestegg_packet_offsets ( nestegg_packet * packet , uint32_t const * * partition_offsets , uint8_t * num_offsets )` |
| [`video\nestegg_packet_reference_block`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L535) | `int nestegg_packet_reference_block ( nestegg_packet * packet , int64_t * reference_block )` |
| [`video\nestegg_packet_track`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L438) | Query the track number of packet. `int nestegg_packet_track ( nestegg_packet * packet , unsigned int * track )` |
| [`video\nestegg_packet_tstamp`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L445) | Query the timestamp in nanoseconds of packet. `int nestegg_packet_tstamp ( nestegg_packet * packet , uint64_t * tstamp )` |
| [`video\nestegg_read_last_packet`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L409) | Read the last packet for a track without affecting current parser state. `int nestegg_read_last_packet ( nestegg * context , unsigned int track , nestegg_packet * * packet )` |
| [`video\nestegg_read_packet`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L401) | Read a packet of media data. `int nestegg_read_packet ( nestegg * context , nestegg_packet * * packet )` |
| [`video\nestegg_read_reset`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L390) | Reset parser state to the last valid state before nestegg\_read\_packet failed. `int nestegg_read_reset ( nestegg * context )` |
| [`video\nestegg_read_total_frames_count`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L419) | Read total frame count for a track without affecting current parser state.\\ This MUST be called before any call to nestegg\_read\_packet! `int nestegg_read_total_frames_count ( nestegg * context , uint64_t * frames_out )` |
| [`video\nestegg_sniff_mkv`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L566) | Try to determine if the buffer looks like the beginning of a Mkv file. `int nestegg_sniff_mkv ( unsigned char const * buffer , size_t length )` |
| [`video\nestegg_sniff_webm`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L559) | Try to determine if the buffer looks like the beginning of a WebM file. `int nestegg_sniff_webm ( unsigned char const * buffer , size_t length )` |
| [`video\nestegg_track_audio_params`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L351) | Query the audio parameters specified by track. `int nestegg_track_audio_params ( nestegg * context , unsigned int track , nestegg_audio_params * params )` |
| [`video\nestegg_track_codec_data`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L333) | Get a pointer to chunk number item of codec initialization data for track. `int nestegg_track_codec_data ( nestegg * context , unsigned int track , unsigned int item , unsigned char * * data , size_t * length )` |
| [`video\nestegg_track_codec_data_count`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L320) | Query the number of codec initialization chunks for track. `int nestegg_track_codec_data_count ( nestegg * context , unsigned int track , unsigned int * count )` |
| [`video\nestegg_track_codec_id`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L310) | Query the codec ID specified by track. `int nestegg_track_codec_id ( nestegg * context , unsigned int track )` |
| [`video\nestegg_track_content_enc_key_id`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L372) | Query the ContentEncKeyId for track. `int nestegg_track_content_enc_key_id ( nestegg * context , unsigned int track , unsigned char const * * content_enc_key_id , size_t * content_enc_key_id_length )` |
| [`video\nestegg_track_count`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L256) | Query the number of tracks in the media stream. `int nestegg_track_count ( nestegg * context , unsigned int * tracks )` |
| [`video\nestegg_track_default_duration`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L383) | Query the default frame duration for track. `int nestegg_track_default_duration ( nestegg * context , unsigned int track , uint64_t * duration )` |
| [`video\nestegg_track_encoding`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L361) | Query the encoding status for track. `int nestegg_track_encoding ( nestegg * context , unsigned int track )` |
| [`video\nestegg_track_seek`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L289) | Seek track to tstamp. `int nestegg_track_seek ( nestegg * context , unsigned int track , uint64_t tstamp )` |
| [`video\nestegg_track_type`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L298) | Query the type specified by track. `int nestegg_track_type ( nestegg * context , unsigned int track )` |
| [`video\nestegg_track_video_params`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L342) | Query the video parameters specified by track. `int nestegg_track_video_params ( nestegg * context , unsigned int track , nestegg_video_params * params )` |
| [`video\nestegg_tstamp_scale`](../../third_party/lmx_c99_compact/vendor/nestegg/include/nestegg/nestegg.h#L249) | Query the tstamp scale of the media stream in nanoseconds. `int nestegg_tstamp_scale ( nestegg * context , uint64_t * scale )` |

<a id="library-media-pl-mpeg"></a>
## pl_mpeg

Демультиплексирование и декодирование потоков MPEG через явные буферы и callbacks.

[Справка библиотеки](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/media_pl_mpeg.lm3) · [Каталог операций](../../docs/core_catalog/catalog/media_pl_mpeg.lmx)

### Пример

В новом буфере фиксированной памяти из четырёх байтов остаются все четыре байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_media_pl_mpeg\capi_c159a44fbad96ea6(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `self` | Live plm\_buffer\_t created by plm\_buffer\_create\_with\_memory over four caller-owned bytes \[0,0,1,179\], length=4, free\_when\_done=0, with no bits consumed yet. |

Условия примера:

- Destroy the buffer after the call; because free\_when\_done=0, the fixture retains ownership of its four bytes.

В проверке примера ожидается: `4`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/media_pl_mpeg.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`video\plm_audio_create_with_buffer`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L762) | `plm_audio_t * plm_audio_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )` |
| [`video\plm_audio_decode`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L808) | `plm_samples_t * plm_audio_decode ( plm_audio_t * self )` |
| [`video\plm_audio_destroy`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L767) | `void plm_audio_destroy ( plm_audio_t * self )` |
| [`video\plm_audio_get_samplerate`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L778) | `int plm_audio_get_samplerate ( plm_audio_t * self )` |
| [`video\plm_audio_get_time`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L783) | `double plm_audio_get_time ( plm_audio_t * self )` |
| [`video\plm_audio_has_ended`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L800) | `int plm_audio_has_ended ( plm_audio_t * self )` |
| [`video\plm_audio_has_header`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L773) | `int plm_audio_has_header ( plm_audio_t * self )` |
| [`video\plm_audio_rewind`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L795) | `void plm_audio_rewind ( plm_audio_t * self )` |
| [`video\plm_audio_set_time`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L790) | `void plm_audio_set_time ( plm_audio_t * self , double time )` |
| [`video\plm_buffer_create_for_appending`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L527) | `plm_buffer_t * plm_buffer_create_for_appending ( size_t initial_capacity )` |
| [`video\plm_buffer_create_with_callbacks`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L499) | `plm_buffer_t * plm_buffer_create_with_callbacks ( plm_buffer_load_callback load_callback , plm_buffer_seek_callback seek_callback , plm_buffer_tell_callback tell_callback , size_t length , void * user )` |
| [`video\plm_buffer_create_with_capacity`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L519) | `plm_buffer_t * plm_buffer_create_with_capacity ( size_t capacity )` |
| [`video\plm_buffer_create_with_file`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L489) | `plm_buffer_t * plm_buffer_create_with_file ( FILE * fh , int close_when_done )` |
| [`video\plm_buffer_create_with_filename`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L483) | `plm_buffer_t * plm_buffer_create_with_filename ( const char * filename )` |
| [`video\plm_buffer_create_with_memory`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L513) | `plm_buffer_t * plm_buffer_create_with_memory ( uint8_t * bytes , size_t length , int free_when_done )` |
| [`video\plm_buffer_destroy`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L532) | `void plm_buffer_destroy ( plm_buffer_t * self )` |
| [`video\plm_buffer_get_remaining`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L572) | `size_t plm_buffer_get_remaining ( plm_buffer_t * self )` |
| [`video\plm_buffer_get_size`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L566) | `size_t plm_buffer_get_size ( plm_buffer_t * self )` |
| [`video\plm_buffer_has_ended`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L578) | `int plm_buffer_has_ended ( plm_buffer_t * self )` |
| [`video\plm_buffer_rewind`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L560) | `void plm_buffer_rewind ( plm_buffer_t * self )` |
| [`video\plm_buffer_set_load_callback`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L554) | `void plm_buffer_set_load_callback ( plm_buffer_t * self , plm_buffer_load_callback fp , void * user )` |
| [`video\plm_buffer_signal_end`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L549) | `void plm_buffer_signal_end ( plm_buffer_t * self )` |
| [`video\plm_buffer_write`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L541) | `size_t plm_buffer_write ( plm_buffer_t * self , uint8_t * bytes , size_t length )` |
| [`video\plm_create_with_buffer`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L291) | `plm_t * plm_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )` |
| [`video\plm_create_with_file`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L274) | `plm_t * plm_create_with_file ( FILE * fh , int close_when_done )` |
| [`video\plm_create_with_filename`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L268) | `plm_t * plm_create_with_filename ( const char * filename )` |
| [`video\plm_create_with_memory`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L284) | `plm_t * plm_create_with_memory ( uint8_t * bytes , size_t length , int free_when_done )` |
| [`video\plm_decode`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L422) | `void plm_decode ( plm_t * self , double seconds )` |
| [`video\plm_decode_audio`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L440) | `plm_samples_t * plm_decode_audio ( plm_t * self )` |
| [`video\plm_decode_video`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L431) | `plm_frame_t * plm_decode_video ( plm_t * self )` |
| [`video\plm_demux_create`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L600) | `plm_demux_t * plm_demux_create ( plm_buffer_t * buffer , int destroy_when_done )` |
| [`video\plm_demux_decode`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L667) | `plm_packet_t * plm_demux_decode ( plm_demux_t * self )` |
| [`video\plm_demux_destroy`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L605) | `void plm_demux_destroy ( plm_demux_t * self )` |
| [`video\plm_demux_get_duration`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L661) | `double plm_demux_get_duration ( plm_demux_t * self , int type )` |
| [`video\plm_demux_get_num_audio_streams`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L629) | `int plm_demux_get_num_audio_streams ( plm_demux_t * self )` |
| [`video\plm_demux_get_num_video_streams`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L623) | `int plm_demux_get_num_video_streams ( plm_demux_t * self )` |
| [`video\plm_demux_get_start_time`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L654) | `double plm_demux_get_start_time ( plm_demux_t * self , int type )` |
| [`video\plm_demux_has_ended`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L639) | `int plm_demux_has_ended ( plm_demux_t * self )` |
| [`video\plm_demux_has_headers`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L611) | `int plm_demux_has_headers ( plm_demux_t * self )` |
| [`video\plm_demux_probe`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L617) | `int plm_demux_probe ( plm_demux_t * self , size_t probesize )` |
| [`video\plm_demux_rewind`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L634) | `void plm_demux_rewind ( plm_demux_t * self )` |
| [`video\plm_demux_seek`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L648) | `plm_packet_t * plm_demux_seek ( plm_demux_t * self , double time , int type , int force_intra )` |
| [`video\plm_destroy`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L296) | `void plm_destroy ( plm_t * self )` |
| [`video\plm_frame_to_abgr`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L752) | `void plm_frame_to_abgr ( plm_frame_t * frame , uint8_t * dest , int stride )` |
| [`video\plm_frame_to_argb`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L751) | `void plm_frame_to_argb ( plm_frame_t * frame , uint8_t * dest , int stride )` |
| [`video\plm_frame_to_bgr`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L748) | `void plm_frame_to_bgr ( plm_frame_t * frame , uint8_t * dest , int stride )` |
| [`video\plm_frame_to_bgra`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L750) | `void plm_frame_to_bgra ( plm_frame_t * frame , uint8_t * dest , int stride )` |
| [`video\plm_frame_to_rgb`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L747) | `void plm_frame_to_rgb ( plm_frame_t * frame , uint8_t * dest , int stride )` |
| [`video\plm_frame_to_rgba`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L749) | `void plm_frame_to_rgba ( plm_frame_t * frame , uint8_t * dest , int stride )` |
| [`video\plm_get_audio_enabled`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L348) | `int plm_get_audio_enabled ( plm_t * self )` |
| [`video\plm_get_audio_lead_time`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L372) | `double plm_get_audio_lead_time ( plm_t * self )` |
| [`video\plm_get_duration`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L383) | `double plm_get_duration ( plm_t * self )` |
| [`video\plm_get_framerate`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L343) | `double plm_get_framerate ( plm_t * self )` |
| [`video\plm_get_height`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L337) | `int plm_get_height ( plm_t * self )` |
| [`video\plm_get_loop`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L393) | `int plm_get_loop ( plm_t * self )` |
| [`video\plm_get_num_audio_streams`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L354) | `int plm_get_num_audio_streams ( plm_t * self )` |
| [`video\plm_get_num_video_streams`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L331) | `int plm_get_num_video_streams ( plm_t * self )` |
| [`video\plm_get_pixel_aspect_ratio`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L338) | `double plm_get_pixel_aspect_ratio ( plm_t * self )` |
| [`video\plm_get_samplerate`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L364) | `int plm_get_samplerate ( plm_t * self )` |
| [`video\plm_get_time`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L378) | `double plm_get_time ( plm_t * self )` |
| [`video\plm_get_video_enabled`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L325) | `int plm_get_video_enabled ( plm_t * self )` |
| [`video\plm_get_width`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L336) | `int plm_get_width ( plm_t * self )` |
| [`video\plm_has_ended`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L400) | `int plm_has_ended ( plm_t * self )` |
| [`video\plm_has_headers`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L305) | `int plm_has_headers ( plm_t * self )` |
| [`video\plm_probe`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L320) | `int plm_probe ( plm_t * self , size_t probesize )` |
| [`video\plm_rewind`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L388) | `void plm_rewind ( plm_t * self )` |
| [`video\plm_seek`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L456) | `int plm_seek ( plm_t * self , double time , int seek_exact )` |
| [`video\plm_seek_frame`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L463) | `plm_frame_t * plm_seek_frame ( plm_t * self , double time , int seek_exact )` |
| [`video\plm_set_audio_decode_callback`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L414) | `void plm_set_audio_decode_callback ( plm_t * self , plm_audio_decode_callback fp , void * user )` |
| [`video\plm_set_audio_enabled`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L349) | `void plm_set_audio_enabled ( plm_t * self , int enabled )` |
| [`video\plm_set_audio_lead_time`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L373) | `void plm_set_audio_lead_time ( plm_t * self , double lead_time )` |
| [`video\plm_set_audio_stream`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L359) | `void plm_set_audio_stream ( plm_t * self , int stream_index )` |
| [`video\plm_set_loop`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L394) | `void plm_set_loop ( plm_t * self , int loop )` |
| [`video\plm_set_video_decode_callback`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L407) | `void plm_set_video_decode_callback ( plm_t * self , plm_video_decode_callback fp , void * user )` |
| [`video\plm_set_video_enabled`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L326) | `void plm_set_video_enabled ( plm_t * self , int enabled )` |
| [`video\plm_video_create_with_buffer`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L678) | `plm_video_t * plm_video_create_with_buffer ( plm_buffer_t * buffer , int destroy_when_done )` |
| [`video\plm_video_decode`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L737) | `plm_frame_t * plm_video_decode ( plm_video_t * self )` |
| [`video\plm_video_destroy`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L683) | `void plm_video_destroy ( plm_video_t * self )` |
| [`video\plm_video_get_framerate`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L694) | `double plm_video_get_framerate ( plm_video_t * self )` |
| [`video\plm_video_get_height`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L701) | `int plm_video_get_height ( plm_video_t * self )` |
| [`video\plm_video_get_pixel_aspect_ratio`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L695) | `double plm_video_get_pixel_aspect_ratio ( plm_video_t * self )` |
| [`video\plm_video_get_time`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L713) | `double plm_video_get_time ( plm_video_t * self )` |
| [`video\plm_video_get_width`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L700) | `int plm_video_get_width ( plm_video_t * self )` |
| [`video\plm_video_has_ended`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L730) | `int plm_video_has_ended ( plm_video_t * self )` |
| [`video\plm_video_has_header`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L689) | `int plm_video_has_header ( plm_video_t * self )` |
| [`video\plm_video_rewind`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L725) | `void plm_video_rewind ( plm_video_t * self )` |
| [`video\plm_video_set_no_delay`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L708) | `void plm_video_set_no_delay ( plm_video_t * self , int no_delay )` |
| [`video\plm_video_set_time`](../../third_party/lmx_c99_compact/vendor/pl_mpeg/pl_mpeg.h#L720) | `void plm_video_set_time ( plm_video_t * self , double time )` |

[Все группы операторов](../operators.ru.md)
