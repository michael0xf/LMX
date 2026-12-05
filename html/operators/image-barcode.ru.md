# Штрихкоды

Штрихкоды — библиотека libdmtx.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `enc`, `dec`, `img`, `reg` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `pxl`, `width`, `height`, `pack`, `bitsPerChannel`, `channelStart`, `totalBytes` | Пиксельная память, размеры и раскладка каналов; totalBytes ограничивает доступный массив. |
| `s`, `n` | Входные байты сообщения и их количество при кодировании. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `scale`, `sizeIdx`, `symbolFormat`, `bReaderProgramming`, `headerBytes`, `style` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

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
## Распознавание кода

Распознавание ищет область кода на изображении, определяет её геометрию и декодирует данные. Изображение должно сохраняться на всё время работы декодера и найденных областей.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `dec`, `reg`, `msg` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `sizeIdx`, `fix` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

- [`image\barcode\dmtxDecodeDestroy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L875)
- [`image\barcode\dmtxDecodeGetCache`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L887)
- [`image\barcode\dmtxDecodeGetPixelValue`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L901)
- [`image\barcode\dmtxDecodeGetProp`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L917)
- [`image\barcode\dmtxDecodeMatrixRegion`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L930)
- [`image\barcode\dmtxDecodeMosaicRegion`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L944)
- [`image\barcode\dmtxDecodePopulatedArray`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L958)
- [`image\barcode\dmtxRegionScanPixel`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1554)

<a id="purpose-results"></a>
## Данные и результат распознавания

Сообщение содержит декодированные байты, а область — положение и геометрию найденного символа. Читайте результат до освобождения соответствующего объекта.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `sizeIdx`, `attribute`, `blockIdx` | Размер символа, запрашиваемый атрибут и номер блока данных. |
| `mapping`, `row`, `col`, `rows`, `cols` | Карта модулей символа, координаты модуля и размеры карты. |

- [`image\barcode\dmtxGetBlockDataSize`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L712)
- [`image\barcode\dmtxGetSymbolAttribute`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L721)
- [`image\barcode\dmtxSymbolModuleStatus`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1598)
- [`image\barcode\getSizeIdxFromSymbolDimension`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L730)

<a id="purpose-configuration"></a>
## Изображения, параметры и ресурсы

Изображение задаётся памятью пикселей, размерами и порядком каналов. Геометрические помощники работают с векторами, лучами и матрицами, которые нужны при поиске и преобразовании области кода.

<a id="family-configuration-vectors"></a>
### Векторы и расстояния

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `v`, `v1`, `v2` | Вектор либо пара входных векторов. Нормализация изменяет переданный вектор. |
| `vOut` | Вектор назначения для арифметического результата. |
| `s` | Скалярный множитель вектора. |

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

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `m`, `m0`, `m1`, `mOut` | Матрицы преобразований; mOut — место произведения, m — матрица, заполняемая операцией построения. |
| `v`, `vIn`, `vOut` | Входной и выходной векторы преобразования. |
| `angle` | Угол поворота в радианах. |
| `tx`, `ty`, `sx`, `sy`, `shx`, `shy`, `b0`, `b1`, `sz` | Перенос, масштаб, сдвиг и коэффициенты перспективного преобразования. |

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
### Ограничение времени поиска

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `t`, `msec` | Исходный момент и добавляемое число миллисекунд. |
| `timeout` | Предельный момент завершения поиска. |

- [`image\barcode\dmtxTimeAdd`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1613)
- [`image\barcode\dmtxTimeExceeded`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1626)
- [`image\barcode\dmtxTimeNow`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1638)

<a id="family-configuration-image"></a>
### Пиксели и параметры изображения

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `img` | Кодер, декодер, изображение, найденная область и сообщение Data Matrix. Подготовьте изображение до поиска областей. |
| `x`, `y`, `channel` | Координаты пикселя и выбираемый цветовой канал. |
| `prop`, `value`, `margin` | Выбранное свойство и значение, поля/масштаб кода, формат символа и настройки декодирования. sizeIdx выбирает размер символа из таблицы библиотеки. |

- [`image\barcode\dmtxImageContainsFloat`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1102)
- [`image\barcode\dmtxImageContainsInt`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1116)
- [`image\barcode\dmtxImageDestroy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1146)
- [`image\barcode\dmtxImageGetPixelValue`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1172)
- [`image\barcode\dmtxImageGetProp`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1188)

<a id="family-configuration-bytes"></a>
### Последовательности байтов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `list`, `src`, `dst`, `storage`, `capacity` | Список байтов, исходный и целевой списки, рабочее хранилище и его ёмкость. |
| `length`, `value` | Число используемых байтов и добавляемый байт. |
| `passFail`, `prefix` | Место для признака успеха и префикс диагностической печати. |

- [`image\barcode\dmtxByteListBuild`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L741)
- [`image\barcode\dmtxByteListClear`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L754)
- [`image\barcode\dmtxByteListCopy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L766)
- [`image\barcode\dmtxByteListHasCapacity`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L780)
- [`image\barcode\dmtxByteListInit`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L792)
- [`image\barcode\dmtxByteListPop`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L807)
- [`image\barcode\dmtxByteListPrint`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L820)
- [`image\barcode\dmtxByteListPush`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L833)

<a id="family-configuration-rays"></a>
### Лучи и расстояния

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `r`, `p0`, `p1` | Луч и два луча для поиска пересечения. |
| `q`, `point` | Точка, относительно которой измеряется расстояние, или выходная точка на луче. |
| `t` | Параметр положения вдоль луча. |

- [`image\barcode\dmtxDistanceAlongRay2`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L986)
- [`image\barcode\dmtxDistanceFromRay2`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L999)
- [`image\barcode\dmtxPointAlongRay2`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1476)
- [`image\barcode\dmtxRay2Intersect`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1490)

<a id="family-configuration-regions"></a>
### Поиск и геометрия области кода

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `dec`, `reg` | Декодер и найденная область. |
| `p00`, `p01`, `p10`, `p11` | Четыре угла области для обновления её геометрии. |
| `timeout`, `constraint` | Ограничение времени либо детерминированное ограничение объёма поиска. |

- [`image\barcode\dmtxRegionDestroy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1516)
- [`image\barcode\dmtxRegionFindNext`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1528)
- [`image\barcode\dmtxRegionFindNextDeterministic`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1541)
- [`image\barcode\dmtxRegionUpdateCorners`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1568)
- [`image\barcode\dmtxRegionUpdateXfrms`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1585)

<a id="family-configuration-message"></a>
### Память сообщения и свойства декодера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `msg` | Сообщение Data Matrix для освобождения или проверки признака программирования считывателя. Запрос версии не принимает аргументов. |

- [`image\barcode\dmtxHasReaderProgramming`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1091)
- [`image\barcode\dmtxMessageDestroy`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1464)
- [`image\barcode\dmtxVersion`](../../docs/core_catalog/bindings/knowledge_extra_libdmtx.lm3#L1780)

[Все группы операторов](../operators.ru.md)
