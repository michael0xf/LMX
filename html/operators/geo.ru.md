# Геометрия и координаты

Геометрия и координаты — библиотеки GeographicLib C, H3, minmea, rtree.c и Shapelib.

[Все группы операторов](../operators.ru.md)

Группа: `geo`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| GeographicLib C | [Справка](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geospatial_geodesic.lm3) | [Каталог](../../docs/core_catalog/catalog/geospatial_geodesic.lmx) |
| H3 | [Справка](../../docs/core_catalog/bindings/geospatial_h3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geospatial_h3.lm3) | [Каталог](../../docs/core_catalog/catalog/geospatial_h3.lmx) |
| minmea | [Справка](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geospatial_minmea.lm3) | [Каталог](../../docs/core_catalog/catalog/geospatial_minmea.lmx) |
| rtree.c | [Справка](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geospatial_rtree.lm3) | [Каталог](../../docs/core_catalog/catalog/geospatial_rtree.lmx) |
| Shapelib | [Справка](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geospatial_shapelib.lm3) | [Каталог](../../docs/core_catalog/catalog/geospatial_shapelib.lmx) |

## Связанные группы

- [Пересечения и столкновения](geo-collision.ru.md) — `geo\collision`.
- [Разбиение геометрических фигур](geo-tessellation.ru.md) — `geo\tessellation`.

## Содержание

- [Координаты и картографические преобразования](#purpose-projection)
- [Пересечения и столкновения](#purpose-intersection)
- [Фигуры и границы](#purpose-shapes)
- [Триангуляция и построение сетки](#purpose-mesh)
- [Расстояния, площади и ориентация](#purpose-measures)
- [Контексты и настройки вычислений](#purpose-support)

<a id="purpose-projection"></a>
## Координаты и картографические преобразования

- [`geo\DBFCloneEmpty`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L52)
- [`geo\cellToLatLng`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L71)
- [`geo\geod_direct`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L43) — Решить прямую геодезическую задачу.
- [`geo\geod_directline`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L44) — Инициализировать geod_geodesicline по прямой геодезической задаче.
- [`geo\geod_gendirect`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L45) — Решить обобщённую прямую геодезическую задачу.
- [`geo\geod_gendirectline`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L46) — Инициализировать geod_geodesicline по прямой геодезической задаче с расстоянием или длиной дуги.
- [`geo\geod_geninverse`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L47) — Выполнить обобщённый обратный геодезический расчёт.
- [`geo\geod_genposition`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L48) — Вычислить положение на геодезической линии в общем виде.
- [`geo\geod_gensetdistance`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L49) — Задать положение точки 3 через расстояние или длину дуги.
- [`geo\geod_init`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L50) — Инициализировать объект geod_geodesic.
- [`geo\geod_inverse`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L51) — Решить обратную геодезическую задачу.
- [`geo\geod_inverseline`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L52) — Инициализировать geod_geodesicline по обратной геодезической задаче.
- [`geo\geod_lineinit`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L53) — Инициализировать объект geod_geodesicline.
- [`geo\geod_polygon_addedge`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L54) — Добавить ребро в многоугольник или ломаную.
- [`geo\geod_polygon_addpoint`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L55) — Добавить точку в многоугольник или ломаную.
- [`geo\geod_polygon_clear`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L56) — Очистить многоугольник для построения нового.
- [`geo\geod_polygon_compute`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L57)
- [`geo\geod_polygon_init`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L58) — Инициализировать объект geod_polygon.
- [`geo\geod_polygon_testedge`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L59)
- [`geo\geod_polygon_testpoint`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L60)
- [`geo\geod_polygonarea`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L61) — Вычислить площадь геодезического многоугольника.
- [`geo\geod_position`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L62) — Вычислить положение на геодезической линии geod_geodesicline.
- [`geo\geod_setdistance`](../../docs/core_catalog/catalog/geospatial_geodesic.lmx#L63) — Задать положение точки 3 через расстояние.
- [`geo\latLngToCell`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L124)
- [`geo\minmea_tocoord`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L60) — Преобразовать исходную координату в десятичные градусы DD.DDD… с плавающей точкой.
- [`geo\rtree_clone`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L41) — Клонировать R-дерево с отложенным копированием изменяемых узлов.
- [`geo\vertexToLatLng`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L141)

<a id="example-capi_526003efb9fc7595"></a>
### Пример: `geo\geod_geninverse`

Для совпадающих экваториальных координат обратная задача даёт нулевые дугу и расстояние.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_geospatial_geodesic\capi_526003efb9fc7595(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `g` | Живой `geod_geodesic`, инициализированный через `geod_init` с большой полуосью 6378137 и сжатием `1/298.257223563`. |
| `lat1` | `0.0` — Первая широта в градусах. |
| `lon1` | `0.0` — Первая долгота в градусах. |
| `lat2` | `0.0` — Та же широта. |
| `lon2` | `0.0` — Та же долгота. |
| `ps12` | Доступный для записи нативный `double` для расстояния в метрах. |
| `pazi1` | Допустимый нулевой указатель `double`; азимут не запрашивается. |
| `pazi2` | Допустимый нулевой указатель `double`; азимут не запрашивается. |
| `pm12` | Допустимый нулевой указатель `double`; приведённая длина не запрашивается. |
| `pM12` | Допустимый нулевой указатель `double`; масштаб не запрашивается. |
| `pM21` | Допустимый нулевой указатель `double`; масштаб не запрашивается. |
| `pS12` | Допустимый нулевой указатель `double`; площадь не запрашивается. |

Условия примера:

- Сохранённое объявление включает `GEOD_DLL` в тип C и предоставляет `NativeValue`; требуется явное извлечение `double`.

В проверке примера ожидается: `0.0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx)

<a id="purpose-intersection"></a>
## Пересечения и столкновения

- [`geo\SHPCheckBoundsOverlap`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L106)

<a id="purpose-shapes"></a>
## Фигуры и границы

- [`geo\DBFWriteAttributeDirectly`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L79)
- [`geo\cellsToDirectedEdge`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L76)
- [`geo\cellsToLinkedMultiPolygon`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L77)
- [`geo\destroyLinkedMultiPolygon`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L83)
- [`geo\directedEdgeToBoundary`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L84)
- [`geo\directedEdgeToCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L85)
- [`geo\getDirectedEdgeDestination`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L91)
- [`geo\getDirectedEdgeOrigin`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L92)
- [`geo\greatCircleDistanceKm`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L103)
- [`geo\greatCircleDistanceM`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L104)
- [`geo\greatCircleDistanceRads`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L105)
- [`geo\isValidDirectedEdge`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L121)
- [`geo\maxPolygonToCellsSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L129)
- [`geo\maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L130)
- [`geo\originToDirectedEdges`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L131)
- [`geo\polygonToCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L133)
- [`geo\polygonToCellsExperimental`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L134)
- [`geo\reverseDirectedEdge`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L137)
- [`geo\rtree_rect`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L50) — Получить минимальный ограничивающий прямоугольник.

<a id="purpose-mesh"></a>
## Триангуляция и построение сетки

- [`geo\cellToVertex`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L74)
- [`geo\cellToVertexes`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L75)
- [`geo\edgeToVertexes`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L89)
- [`geo\isValidVertex`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L123)

<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

- [`geo\cellAreaKm2`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L63)
- [`geo\cellAreaM2`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L64)
- [`geo\cellAreaRads2`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L65)
- [`geo\getHexagonAreaAvgKm2`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L93)
- [`geo\getHexagonAreaAvgM2`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L94)
- [`geo\gridDiskDistances`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L107)
- [`geo\gridDiskDistancesSafe`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L108)
- [`geo\gridDiskDistancesUnsafe`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L109)
- [`geo\gridDistance`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L112)

<a id="purpose-support"></a>
## Контексты и настройки вычислений

- [`geo\DBFAddField`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L49)
- [`geo\DBFAddNativeFieldType`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L50)
- [`geo\DBFAlterFieldDefn`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L51)
- [`geo\DBFClose`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L53)
- [`geo\DBFCreate`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L54)
- [`geo\DBFCreateEx`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L55)
- [`geo\DBFCreateLL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L56)
- [`geo\DBFDeleteField`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L57)
- [`geo\DBFGetCodePage`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L58)
- [`geo\DBFGetFieldCount`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L59)
- [`geo\DBFGetFieldIndex`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L60)
- [`geo\DBFGetFieldInfo`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L61)
- [`geo\DBFGetNativeFieldType`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L62)
- [`geo\DBFGetRecordCount`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L63)
- [`geo\DBFIsAttributeNULL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L64)
- [`geo\DBFIsRecordDeleted`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L65)
- [`geo\DBFMarkRecordDeleted`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L66)
- [`geo\DBFOpen`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L67)
- [`geo\DBFOpenLL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L68)
- [`geo\DBFReadDateAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L69)
- [`geo\DBFReadDoubleAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L70)
- [`geo\DBFReadIntegerAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L71)
- [`geo\DBFReadLogicalAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L72)
- [`geo\DBFReadStringAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L73)
- [`geo\DBFReadTuple`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L74)
- [`geo\DBFReorderFields`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L75)
- [`geo\DBFSetLastModifiedDate`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L76)
- [`geo\DBFSetWriteEndOfFileChar`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L77)
- [`geo\DBFUpdateHeader`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L78)
- [`geo\DBFWriteDateAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L80)
- [`geo\DBFWriteDoubleAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L81)
- [`geo\DBFWriteIntegerAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L82)
- [`geo\DBFWriteLogicalAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L83)
- [`geo\DBFWriteNULLAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L84)
- [`geo\DBFWriteStringAttribute`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L85)
- [`geo\DBFWriteTuple`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L86)
- [`geo\SASetupDefaultHooks`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L96)
- [`geo\SASetupUtf8Hooks`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L97)
- [`geo\SBNCloseDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L98)
- [`geo\SBNOpenDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L99)
- [`geo\SBNSearchDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L100)
- [`geo\SBNSearchDiskTreeInteger`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L101)
- [`geo\SBNSearchFreeIds`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L102)
- [`geo\SHPClose`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L107)
- [`geo\SHPCloseDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L108)
- [`geo\SHPComputeExtents`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L109)
- [`geo\SHPCreate`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L110)
- [`geo\SHPCreateLL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L111)
- [`geo\SHPCreateObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L112)
- [`geo\SHPCreateSimpleObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L113)
- [`geo\SHPCreateTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L114)
- [`geo\SHPDestroyObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L115)
- [`geo\SHPDestroyTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L116)
- [`geo\SHPGetInfo`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L117)
- [`geo\SHPOpen`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L118)
- [`geo\SHPOpenDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L119)
- [`geo\SHPOpenLL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L120)
- [`geo\SHPOpenLLEx`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L121)
- [`geo\SHPPartTypeName`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L122)
- [`geo\SHPReadObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L123)
- [`geo\SHPRestoreSHX`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L124)
- [`geo\SHPRewindObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L125)
- [`geo\SHPSearchDiskTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L126)
- [`geo\SHPSearchDiskTreeEx`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L127)
- [`geo\SHPSetFastModeReadObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L128)
- [`geo\SHPTreeAddShapeId`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L129)
- [`geo\SHPTreeFindLikelyShapes`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L130)
- [`geo\SHPTreeTrimExtraNodes`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L131)
- [`geo\SHPTypeName`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L132)
- [`geo\SHPWriteHeader`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L133)
- [`geo\SHPWriteObject`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L134)
- [`geo\SHPWriteTree`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L135)
- [`geo\SHPWriteTreeLL`](../../docs/core_catalog/catalog/geospatial_shapelib.lmx#L136)
- [`geo\areNeighborCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L62)
- [`geo\cellToBoundary`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L66)
- [`geo\cellToCenterChild`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L67)
- [`geo\cellToChildPos`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L68)
- [`geo\cellToChildren`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L69)
- [`geo\cellToChildrenSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L70)
- [`geo\cellToLocalIj`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L72)
- [`geo\cellToParent`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L73)
- [`geo\childPosToCell`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L78)
- [`geo\compactCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L79)
- [`geo\constructCell`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L80)
- [`geo\degsToRads`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L81)
- [`geo\describeH3Error`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L82)
- [`geo\edgeLengthKm`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L86)
- [`geo\edgeLengthM`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L87)
- [`geo\edgeLengthRads`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L88)
- [`geo\getBaseCellNumber`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L90)
- [`geo\getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L95)
- [`geo\getHexagonEdgeLengthAvgM`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L96)
- [`geo\getIcosahedronFaces`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L97)
- [`geo\getIndexDigit`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L98)
- [`geo\getNumCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L99)
- [`geo\getPentagons`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L100)
- [`geo\getRes0Cells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L101)
- [`geo\getResolution`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L102)
- [`geo\gridDisk`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L106)
- [`geo\gridDiskUnsafe`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L110)
- [`geo\gridDisksUnsafe`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L111)
- [`geo\gridPathCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L113)
- [`geo\gridPathCellsSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L114)
- [`geo\gridRing`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L115)
- [`geo\gridRingUnsafe`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L116)
- [`geo\h3ToString`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L117)
- [`geo\isPentagon`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L118)
- [`geo\isResClassIII`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L119)
- [`geo\isValidCell`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L120)
- [`geo\isValidIndex`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L122)
- [`geo\localIjToCell`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L125)
- [`geo\maxFaceCount`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L126)
- [`geo\maxGridDiskSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L127)
- [`geo\maxGridRingSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L128)
- [`geo\minmea_check`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L41) — Проверить корректность сообщения и контрольную сумму.
- [`geo\minmea_checksum`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L42) — Вычислить контрольную сумму исходного сообщения.
- [`geo\minmea_getdatetime`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L43) — Преобразовать дату и время GPS в UTC в календарное время UNIX.
- [`geo\minmea_gettime`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L44) — Преобразовать дату и время GPS в UTC во временную метку UNIX.
- [`geo\minmea_isfield`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L45) — Проверить допустимость символа в поле данных сообщения.
- [`geo\minmea_parse_gbs`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L46)
- [`geo\minmea_parse_gga`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L47)
- [`geo\minmea_parse_gll`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L48)
- [`geo\minmea_parse_gsa`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L49)
- [`geo\minmea_parse_gst`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L50)
- [`geo\minmea_parse_gsv`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L51)
- [`geo\minmea_parse_rmc`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L52)
- [`geo\minmea_parse_vtg`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L53)
- [`geo\minmea_parse_zda`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L54)
- [`geo\minmea_rescale`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L55) — Изменить масштаб числа с фиксированной точкой.
- [`geo\minmea_scan`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L56) — Разобрать сообщение NMEA по формату, подобному scanf.
- [`geo\minmea_sentence`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L57) — Получить идентификатор сообщения как строку.
- [`geo\minmea_sentence_id`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L58)
- [`geo\minmea_talker_id`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L59)
- [`geo\minmea_tofloat`](../../docs/core_catalog/catalog/geospatial_minmea.lmx#L61) — Преобразовать число с фиксированной точкой в число с плавающей точкой.
- [`geo\pentagonCount`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L132)
- [`geo\radsToDegs`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L135)
- [`geo\res0CellCount`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L136)
- [`geo\rtree_count`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L42) — Получить число элементов R-дерева.
- [`geo\rtree_delete`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L43) — Удалить элемент из R-дерева.
- [`geo\rtree_delete_with_comparator`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L44) — Удалить элемент из R-дерева с использованием функции сравнения.
- [`geo\rtree_free`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L45) — Освободить R-дерево.
- [`geo\rtree_insert`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L46) — Вставить элемент в R-дерево.
- [`geo\rtree_new`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L47) — Создать R-дерево.
- [`geo\rtree_new_with_allocator`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L48)
- [`geo\rtree_opt_relaxed_atomics`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L49)
- [`geo\rtree_scan`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L51) — Обойти все элементы R-дерева.
- [`geo\rtree_search`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L52) — Найти в R-дереве и обойти элементы, пересекающие указанный прямоугольник.
- [`geo\rtree_set_item_callbacks`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L53) — Задать callback копирования и освобождения элементов при вставке в R-дерево и удалении из него.
- [`geo\rtree_set_udata`](../../docs/core_catalog/catalog/geospatial_rtree.lmx#L54) — Задать пользовательские данные R-дерева.
- [`geo\stringToH3`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L138)
- [`geo\uncompactCells`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L139)
- [`geo\uncompactCellsSize`](../../docs/core_catalog/catalog/geospatial_h3.lmx#L140)

<a id="example-capi_3932e2695b69a859"></a>
### Пример: `geo\degsToRads`

Перевод нуля градусов точно в ноль радиан.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_geospatial_h3\capi_3932e2695b69a859(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `degrees` | `0.0` — Угол в градусах. |

В проверке примера ожидается: `0.0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/geospatial_h3.help.lmx)

<a id="example-capi_5c12e8e371fabc52"></a>
### Пример: `geo\minmea_tofloat`

Преобразование значения 25 с масштабом 10 в 2.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_geospatial_minmea\capi_5c12e8e371fabc52(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `f` | Живой `minmea_float` с `value = 25` и `scale = 10`. |

В проверке примера ожидается: `2.5`.

[Пример и проверка результата](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx)

<a id="example-capi_d9aef1298360f406"></a>
### Пример: `geo\rtree_count`

Подсчёт двух успешно вставленных непересекающихся прямоугольников.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_geospatial_rtree\capi_d9aef1298360f406(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `tr` | Живое `rtree` размерности по умолчанию после успешной вставки двух различных прямоугольников `[0,0]-[1,1]` и `[2,2]-[3,3]` с двумя живыми дескрипторами элементов. |

Условия примера:

- Для указанных координат требуется двумерная конфигурация `DIMS` (`RTREE_DIMS = 2` при переопределении). При другой размерности измените все координаты.
- Проверьте результаты обеих вставок. После вызова уничтожьте дерево и освободите ресурсы элементов, которыми владеете отдельно.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx)

<a id="example-capi_cf7b23ed3f7790a9"></a>
### Пример: `geo\DBFGetFieldCount`

Проверка DBF-таблицы со схемой ровно из двух полей.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_geospatial_shapelib\capi_cf7b23ed3f7790a9(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `psDBF` | Живой `DBFHandle`, открытый только для чтения на изолированном наборе с полями `NAME` (символьное) и `VALUE` (числовое), без других полей. |

Условия примера:

- Дескриптор DBF должен оставаться открытым до завершения вызова; затем закройте его. Проверка не меняет файл.

В проверке примера ожидается: `2`.

[Пример и проверка результата](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx)

[Все группы операторов](../operators.ru.md)
