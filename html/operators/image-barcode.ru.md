# Штрихкоды

Штрихкоды — библиотека libdmtx.

[Все группы операторов](../operators.ru.md)

Группа: `image\barcode`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libdmtx | [Справка](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3) | Кодирование и декодирование Data Matrix и вспомогательные операции двумерной геометрии. |

## Содержание

- [Создание кода](#purpose-encoding)
- [Распознавание кода](#purpose-decoding)
- [Данные и результат распознавания](#purpose-results)
- [Изображения, параметры и ресурсы](#purpose-configuration)

<a id="purpose-encoding"></a>
## Создание кода

Создание Data Matrix начинается с контекста кодера и входных байтов. Параметры задают форму и размер символа; результат хранится в изображении, связанном с контекстом.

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
## Распознавание кода

Распознавание ищет область кода на изображении, определяет её геометрию и декодирует данные. Изображение должно сохраняться на всё время работы декодера и найденных областей.

- `image\barcode\dmtxDecodeDestroy`
- `image\barcode\dmtxDecodeGetCache`
- `image\barcode\dmtxDecodeGetPixelValue`
- `image\barcode\dmtxDecodeGetProp`
- `image\barcode\dmtxDecodeMatrixRegion`
- `image\barcode\dmtxDecodeMosaicRegion`
- `image\barcode\dmtxDecodePopulatedArray`
- `image\barcode\dmtxRegionScanPixel`

<a id="purpose-results"></a>
## Данные и результат распознавания

Сообщение содержит декодированные байты, а область — положение и геометрию найденного символа. Читайте результат до освобождения соответствующего объекта.

- `image\barcode\dmtxGetBlockDataSize`
- `image\barcode\dmtxGetSymbolAttribute`
- `image\barcode\dmtxSymbolModuleStatus`
- `image\barcode\getSizeIdxFromSymbolDimension`

<a id="purpose-configuration"></a>
## Изображения, параметры и ресурсы

Изображение задаётся памятью пикселей, размерами и порядком каналов. Геометрические помощники работают с векторами, лучами и матрицами, которые нужны при поиске и преобразовании области кода.

<a id="family-configuration-vectors"></a>
### Векторы и расстояния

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
#### Пример: `image\barcode\dmtxVector2Mag`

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

[Пример на LMX](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.help.lmx#L60)

<a id="family-configuration-matrices"></a>
### Матрицы и преобразования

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
### Ограничение времени поиска

- `image\barcode\dmtxTimeAdd`
- `image\barcode\dmtxTimeExceeded`
- `image\barcode\dmtxTimeNow`

<a id="family-configuration-image"></a>
### Пиксели и параметры изображения

- `image\barcode\dmtxImageContainsFloat`
- `image\barcode\dmtxImageContainsInt`
- `image\barcode\dmtxImageDestroy`
- `image\barcode\dmtxImageGetPixelValue`
- `image\barcode\dmtxImageGetProp`

<a id="family-configuration-bytes"></a>
### Последовательности байтов

- `image\barcode\dmtxByteListBuild`
- `image\barcode\dmtxByteListClear`
- `image\barcode\dmtxByteListCopy`
- `image\barcode\dmtxByteListHasCapacity`
- `image\barcode\dmtxByteListInit`
- `image\barcode\dmtxByteListPop`
- `image\barcode\dmtxByteListPrint`
- `image\barcode\dmtxByteListPush`

<a id="family-configuration-rays"></a>
### Лучи и расстояния

- `image\barcode\dmtxDistanceAlongRay2`
- `image\barcode\dmtxDistanceFromRay2`
- `image\barcode\dmtxPointAlongRay2`
- `image\barcode\dmtxRay2Intersect`

<a id="family-configuration-regions"></a>
### Поиск и геометрия области кода

- `image\barcode\dmtxRegionDestroy`
- `image\barcode\dmtxRegionFindNext`
- `image\barcode\dmtxRegionFindNextDeterministic`
- `image\barcode\dmtxRegionUpdateCorners`
- `image\barcode\dmtxRegionUpdateXfrms`

<a id="family-configuration-message"></a>
### Память сообщения и свойства декодера

- `image\barcode\dmtxHasReaderProgramming`
- `image\barcode\dmtxMessageDestroy`
- `image\barcode\dmtxVersion`

[Все группы операторов](../operators.ru.md)
