# Штрихкоды

Штрихкоды — библиотека libdmtx.

[Все группы операторов](../operators.ru.md)

Группа: `image\barcode`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libdmtx | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3) | [Каталог](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx) |

## Содержание

- [Создание кода](#purpose-encoding)
- [Распознавание кода](#purpose-decoding)
- [Данные и результат распознавания](#purpose-results)
- [Изображения, параметры и ресурсы](#purpose-configuration)

<a id="purpose-encoding"></a>
## Создание кода

- [`image\barcode\dmtxDecodeCreate`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L56)
- [`image\barcode\dmtxDecodeCreateDiagnostic`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L57)
- [`image\barcode\dmtxDecodeSetProp`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L65)
- [`image\barcode\dmtxEncodeCreate`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L68)
- [`image\barcode\dmtxEncodeDataMatrix`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L69)
- [`image\barcode\dmtxEncodeDataMosaic`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L70)
- [`image\barcode\dmtxEncodeDestroy`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L71)
- [`image\barcode\dmtxEncodeGetProp`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L72)
- [`image\barcode\dmtxEncodeSetProp`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L73)
- [`image\barcode\dmtxImageCreate`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L79)
- [`image\barcode\dmtxImageGetByteOffset`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L81)
- [`image\barcode\dmtxImageSetChannel`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L84)
- [`image\barcode\dmtxImageSetPixelValue`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L85)
- [`image\barcode\dmtxImageSetProp`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L86)
- [`image\barcode\dmtxMessageCreate`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L102)
- [`image\barcode\dmtxRegionCreate`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L106)

<a id="purpose-decoding"></a>
## Распознавание кода

- [`image\barcode\dmtxDecodeDestroy`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L58)
- [`image\barcode\dmtxDecodeGetCache`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L59)
- [`image\barcode\dmtxDecodeGetPixelValue`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L60)
- [`image\barcode\dmtxDecodeGetProp`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L61)
- [`image\barcode\dmtxDecodeMatrixRegion`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L62)
- [`image\barcode\dmtxDecodeMosaicRegion`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L63)
- [`image\barcode\dmtxDecodePopulatedArray`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L64)
- [`image\barcode\dmtxRegionScanPixel`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L110)

<a id="purpose-results"></a>
## Данные и результат распознавания

- [`image\barcode\dmtxGetBlockDataSize`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L74)
- [`image\barcode\dmtxGetSymbolAttribute`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L75)
- [`image\barcode\dmtxSymbolModuleStatus`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L113)
- [`image\barcode\getSizeIdxFromSymbolDimension`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L128)

<a id="purpose-configuration"></a>
## Изображения, параметры и ресурсы

- [`image\barcode\dmtxByteListBuild`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L48)
- [`image\barcode\dmtxByteListClear`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L49)
- [`image\barcode\dmtxByteListCopy`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L50)
- [`image\barcode\dmtxByteListHasCapacity`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L51)
- [`image\barcode\dmtxByteListInit`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L52)
- [`image\barcode\dmtxByteListPop`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L53)
- [`image\barcode\dmtxByteListPrint`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L54)
- [`image\barcode\dmtxByteListPush`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L55)
- [`image\barcode\dmtxDistanceAlongRay2`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L66)
- [`image\barcode\dmtxDistanceFromRay2`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L67)
- [`image\barcode\dmtxHasReaderProgramming`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L76)
- [`image\barcode\dmtxImageContainsFloat`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L77)
- [`image\barcode\dmtxImageContainsInt`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L78)
- [`image\barcode\dmtxImageDestroy`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L80)
- [`image\barcode\dmtxImageGetPixelValue`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L82)
- [`image\barcode\dmtxImageGetProp`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L83)
- [`image\barcode\dmtxMatrix3Copy`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L87)
- [`image\barcode\dmtxMatrix3Identity`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L88)
- [`image\barcode\dmtxMatrix3LineSkewSide`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L89)
- [`image\barcode\dmtxMatrix3LineSkewSideInv`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L90)
- [`image\barcode\dmtxMatrix3LineSkewTop`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L91)
- [`image\barcode\dmtxMatrix3LineSkewTopInv`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L92)
- [`image\barcode\dmtxMatrix3Multiply`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L93)
- [`image\barcode\dmtxMatrix3MultiplyBy`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L94)
- [`image\barcode\dmtxMatrix3Print`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L95)
- [`image\barcode\dmtxMatrix3Rotate`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L96)
- [`image\barcode\dmtxMatrix3Scale`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L97)
- [`image\barcode\dmtxMatrix3Shear`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L98)
- [`image\barcode\dmtxMatrix3Translate`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L99)
- [`image\barcode\dmtxMatrix3VMultiply`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L100)
- [`image\barcode\dmtxMatrix3VMultiplyBy`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L101)
- [`image\barcode\dmtxMessageDestroy`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L103)
- [`image\barcode\dmtxPointAlongRay2`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L104)
- [`image\barcode\dmtxRay2Intersect`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L105)
- [`image\barcode\dmtxRegionDestroy`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L107)
- [`image\barcode\dmtxRegionFindNext`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L108)
- [`image\barcode\dmtxRegionFindNextDeterministic`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L109)
- [`image\barcode\dmtxRegionUpdateCorners`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L111)
- [`image\barcode\dmtxRegionUpdateXfrms`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L112)
- [`image\barcode\dmtxTimeAdd`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L114)
- [`image\barcode\dmtxTimeExceeded`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L115)
- [`image\barcode\dmtxTimeNow`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L116)
- [`image\barcode\dmtxVector2Add`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L117)
- [`image\barcode\dmtxVector2AddTo`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L118)
- [`image\barcode\dmtxVector2Cross`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L119)
- [`image\barcode\dmtxVector2Dot`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L120)
- [`image\barcode\dmtxVector2Mag`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L121)
- [`image\barcode\dmtxVector2Norm`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L122)
- [`image\barcode\dmtxVector2Scale`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L123)
- [`image\barcode\dmtxVector2ScaleBy`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L124)
- [`image\barcode\dmtxVector2Sub`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L125)
- [`image\barcode\dmtxVector2SubFrom`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L126)
- [`image\barcode\dmtxVersion`](../../docs/core_catalog/catalog/knowledge_extra_libdmtx.lmx#L127)

<a id="example-capi_8ce0865f63ab68ef"></a>
### Пример: `image\barcode\dmtxVector2Mag`

Длина вектора (3,4) равна 5.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `v` | Доступный для чтения `DmtxVector2` с `X = 3.0` и `Y = 4.0`. |

В проверке примера ожидается: `5.0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx)

[Все группы операторов](../operators.ru.md)
