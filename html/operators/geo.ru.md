# Геометрия и координаты

[Все группы операторов](../operators.ru.md)

Группа: `geo`.

## Связанные группы

- [Пересечения и столкновения](geo-collision.ru.md) — `geo\collision`.
- [Разбиение геометрических фигур](geo-tessellation.ru.md) — `geo\tessellation`.

## Библиотеки

- [geodesic](#library-geospatial-geodesic)
- [h3](#library-geospatial-h3)
- [minmea](#library-geospatial-minmea)
- [rtree](#library-geospatial-rtree)
- [shapelib](#library-geospatial-shapelib)

<a id="library-geospatial-geodesic"></a>
## geodesic

Прямая и обратная геодезические задачи на инициализированном эллипсоиде. Расстояния задаются в метрах, углы — в градусах.

[Справка библиотеки](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/geospatial_geodesic.lm3) · [Каталог операций](../../docs/core_catalog/catalog/geospatial_geodesic.lmx)

### Пример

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
| `g` | Live geod\_geodesic initialized by geod\_init with semi-major axis 6378137 and flattening 1/298.257223563. |
| `lat1` | `0.0` — First latitude in degrees. |
| `lon1` | `0.0` — First longitude in degrees. |
| `lat2` | `0.0` — The same latitude. |
| `lon2` | `0.0` — The same longitude. |
| `ps12` | Writable native double for distance in meters. |
| `pazi1` | Admitted null double pointer; azimuth is not requested. |
| `pazi2` | Admitted null double pointer; azimuth is not requested. |
| `pm12` | Admitted null double pointer; reduced length is not requested. |
| `pM12` | Admitted null double pointer; scale is not requested. |
| `pM21` | Admitted null double pointer; scale is not requested. |
| `pS12` | Admitted null double pointer; area is not requested. |

Условия примера:

- The saved declaration includes GEOD\_DLL in the C type and currently exposes NativeValue; admit an explicit double projection.

В проверке примера ожидается: `0.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`geo\geod_direct`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L183) | Solve the direct geodesic problem. `void GEOD_DLL geod_direct ( const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , double s12 , double * plat2 , double * plon2 , double * pazi2 )` |
| [`geo\geod_directline`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L375) | Initialize a geod\_geodesicline object in terms of the direct geodesic problem. `void GEOD_DLL geod_directline ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , double s12 , unsigned caps )` |
| [`geo\geod_gendirect`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L225) | The general direct geodesic problem. `double GEOD_DLL geod_gendirect ( const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , unsigned flags , double s12_a12 , double * plat2 , double * plon2 , double * pazi2 , double * ps12 , double * pm12 , double * pM12 , double * pM21 , double * pS12 )` |
| [`geo\geod_gendirectline`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L406) | Initialize a geod\_geodesicline object in terms of the direct geodesic problem specified in terms of either distance or arc length. `void GEOD_DLL geod_gendirectline ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , unsigned flags , double s12_a12 , unsigned caps )` |
| [`geo\geod_geninverse`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L303) | The general inverse geodesic calculation. `double GEOD_DLL geod_geninverse ( const struct geod_geodesic * g , double lat1 , double lon1 , double lat2 , double lon2 , double * ps12 , double * pazi1 , double * pazi2 , double * pm12 , double * pM12 , double * pM21 , double * pS12 )` |
| [`geo\geod_genposition`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L550) | The general position function. `double GEOD_DLL geod_genposition ( const struct geod_geodesicline * l , unsigned flags , double s12_a12 , double * plat2 , double * plon2 , double * pazi2 , double * ps12 , double * pm12 , double * pM12 , double * pM21 , double * pS12 )` |
| [`geo\geod_gensetdistance`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L584) | Specify position of point 3 in terms of either distance or arc length. `void GEOD_DLL geod_gensetdistance ( struct geod_geodesicline * l , unsigned flags , double s13_a13 )` |
| [`geo\geod_init`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L145) | Initialize a geod\_geodesic object. `void GEOD_DLL geod_init ( struct geod_geodesic * g , double a , double f )` |
| [`geo\geod_inverse`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L271) | Solve the inverse geodesic problem. `void GEOD_DLL geod_inverse ( const struct geod_geodesic * g , double lat1 , double lon1 , double lat2 , double lon2 , double * ps12 , double * pazi1 , double * pazi2 )` |
| [`geo\geod_inverseline`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L432) | Initialize a geod\_geodesicline object in terms of the inverse geodesic problem. `void GEOD_DLL geod_inverseline ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double lat2 , double lon2 , unsigned caps )` |
| [`geo\geod_lineinit`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L349) | Initialize a geod\_geodesicline object. `void GEOD_DLL geod_lineinit ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , unsigned caps )` |
| [`geo\geod_polygon_addedge`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L653) | Add an edge to the polygon or polyline. `void GEOD_DLL geod_polygon_addedge ( const struct geod_geodesic * g , struct geod_polygon * p , double azi , double s )` |
| [`geo\geod_polygon_addpoint`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L633) | Add a point to the polygon or polyline. `void GEOD_DLL geod_polygon_addpoint ( const struct geod_geodesic * g , struct geod_polygon * p , double lat , double lon )` |
| [`geo\geod_polygon_clear`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L613) | Clear the polygon, allowing a new polygon to be started. `void GEOD_DLL geod_polygon_clear ( struct geod_polygon * p )` |
| [`geo\geod_polygon_compute`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L702) | `unsigned GEOD_DLL geod_polygon_compute ( const struct geod_geodesic * g , const struct geod_polygon * p , int reverse , int sign , double * pA , double * pP )` |
| [`geo\geod_polygon_init`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L606) | Initialize a geod\_polygon object. `void GEOD_DLL geod_polygon_init ( struct geod_polygon * p , int polylinep )` |
| [`geo\geod_polygon_testedge`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L764) | `unsigned GEOD_DLL geod_polygon_testedge ( const struct geod_geodesic * g , const struct geod_polygon * p , double azi , double s , int reverse , int sign , double * pA , double * pP )` |
| [`geo\geod_polygon_testpoint`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L733) | `unsigned GEOD_DLL geod_polygon_testpoint ( const struct geod_geodesic * g , const struct geod_polygon * p , double lat , double lon , int reverse , int sign , double * pA , double * pP )` |
| [`geo\geod_polygonarea`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L803) | A simple interface for computing the area of a geodesic polygon. `void GEOD_DLL geod_polygonarea ( const struct geod_geodesic * g , double lats [ ] , double lons [ ] , int n , double * pA , double * pP )` |
| [`geo\geod_position`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L483) | Compute the position along a geod\_geodesicline. `void GEOD_DLL geod_position ( const struct geod_geodesicline * l , double s12 , double * plat2 , double * plon2 , double * pazi2 )` |
| [`geo\geod_setdistance`](../../third_party/lmx_c99_compact/vendor/geodesic/src/geodesic.h#L567) | Specify position of point 3 in terms of distance. `void GEOD_DLL geod_setdistance ( struct geod_geodesicline * l , double s13 )` |

<a id="library-geospatial-h3"></a>
## h3

H3 индексирует положения на иерархической шестиугольной сетке. API координат использует радианы.

[Справка библиотеки](../../docs/core_catalog/bindings/geospatial_h3.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/geospatial_h3.lm3) · [Каталог операций](../../docs/core_catalog/catalog/geospatial_h3.lmx)

### Пример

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
| `degrees` | `0.0` — Angle in degrees. |

В проверке примера ожидается: `0.0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/geospatial_h3.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`geo\areNeighborCells`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L699) | `H3Error areNeighborCells ( H3Index origin , H3Index destination , int * out )` |
| [`geo\cellAreaKm2`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L405) | `H3Error cellAreaKm2 ( H3Index h , double * out )` |
| [`geo\cellAreaM2`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L408) | `H3Error cellAreaM2 ( H3Index h , double * out )` |
| [`geo\cellAreaRads2`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L401) | `H3Error cellAreaRads2 ( H3Index h , double * out )` |
| [`geo\cellToBoundary`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L251) | `H3Error cellToBoundary ( H3Index h3 , CellBoundary * gp )` |
| [`geo\cellToCenterChild`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L616) | `H3Error cellToCenterChild ( H3Index h , int childRes , H3Index * child )` |
| [`geo\cellToChildPos`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L626) | `H3Error cellToChildPos ( H3Index child , int parentRes , int64_t * out )` |
| [`geo\cellToChildren`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L606) | `H3Error cellToChildren ( H3Index h , int childRes , H3Index * children )` |
| [`geo\cellToChildrenSize`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L602) | `H3Error cellToChildrenSize ( H3Index h , int childRes , int64_t * out )` |
| [`geo\cellToLatLng`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L243) | `H3Error cellToLatLng ( H3Index h3 , LatLng * g )` |
| [`geo\cellToLocalIj`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L853) | `H3Error cellToLocalIj ( H3Index origin , H3Index h3 , uint32_t mode , CoordIJ * out )` |
| [`geo\cellToParent`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L592) | `H3Error cellToParent ( H3Index h , int parentRes , H3Index * parent )` |
| [`geo\cellToVertex`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L788) | `H3Error cellToVertex ( H3Index origin , int vertexNum , H3Index * out )` |
| [`geo\cellToVertexes`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L797) | `H3Error cellToVertexes ( H3Index origin , H3Index * vertexes )` |
| [`geo\cellsToDirectedEdge`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L709) | `H3Error cellsToDirectedEdge ( H3Index origin , H3Index destination , H3Index * out )` |
| [`geo\cellsToLinkedMultiPolygon`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L343) | `H3Error cellsToLinkedMultiPolygon ( const H3Index * h3Set , const int numHexes , LinkedGeoPolygon * out )` |
| [`geo\childPosToCell`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L636) | `H3Error childPosToCell ( int64_t childPos , H3Index parent , int childRes , H3Index * child )` |
| [`geo\compactCells`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L645) | `H3Error compactCells ( const H3Index * h3Set , H3Index * compactedSet , const int64_t numHexes )` |
| [`geo\constructCell`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L545) | `H3Error constructCell ( int res , int baseCellNumber , const int * digits , H3Index * out )` |
| [`geo\degsToRads`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L356) | `double degsToRads ( double degrees )` |
| [`geo\describeH3Error`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L121) | `const char * describeH3Error ( H3Error err )` |
| [`geo\destroyLinkedMultiPolygon`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L348) | `void destroyLinkedMultiPolygon ( LinkedGeoPolygon * polygon )` |
| [`geo\directedEdgeToBoundary`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L770) | `H3Error directedEdgeToBoundary ( H3Index edge , CellBoundary * gb )` |
| [`geo\directedEdgeToCells`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L750) | `H3Error directedEdgeToCells ( H3Index edge , H3Index * originDestination )` |
| [`geo\edgeLengthKm`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L430) | `H3Error edgeLengthKm ( H3Index edge , double * length )` |
| [`geo\edgeLengthM`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L433) | `H3Error edgeLengthM ( H3Index edge , double * length )` |
| [`geo\edgeLengthRads`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L427) | `H3Error edgeLengthRads ( H3Index edge , double * length )` |
| [`geo\edgeToVertexes`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L806) | `H3Error edgeToVertexes ( H3Index edge , H3Index * v1 , H3Index * v2 )` |
| [`geo\getBaseCellNumber`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L524) | `int getBaseCellNumber ( H3Index h )` |
| [`geo\getDirectedEdgeDestination`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L739) | `H3Error getDirectedEdgeDestination ( H3Index edge , H3Index * out )` |
| [`geo\getDirectedEdgeOrigin`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L729) | `H3Error getDirectedEdgeOrigin ( H3Index edge , H3Index * out )` |
| [`geo\getHexagonAreaAvgKm2`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L390) | `H3Error getHexagonAreaAvgKm2 ( int res , double * out )` |
| [`geo\getHexagonAreaAvgM2`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L393) | `H3Error getHexagonAreaAvgM2 ( int res , double * out )` |
| [`geo\getHexagonEdgeLengthAvgKm`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L416) | `H3Error getHexagonEdgeLengthAvgKm ( int res , double * out )` |
| [`geo\getHexagonEdgeLengthAvgM`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L419) | `H3Error getHexagonEdgeLengthAvgM ( int res , double * out )` |
| [`geo\getIcosahedronFaces`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L691) | `H3Error getIcosahedronFaces ( H3Index h3 , int * out )` |
| [`geo\getIndexDigit`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L535) | `H3Error getIndexDigit ( H3Index h , int res , int * out )` |
| [`geo\getNumCells`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L482) | `H3Error getNumCells ( int res , int64_t * out )` |
| [`geo\getPentagons`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L504) | `H3Error getPentagons ( int res , H3Index * out )` |
| [`geo\getRes0Cells`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L493) | `H3Error getRes0Cells ( H3Index * out )` |
| [`geo\getResolution`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L513) | `int getResolution ( H3Index h )` |
| [`geo\greatCircleDistanceKm`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L377) | `double greatCircleDistanceKm ( const LatLng * a , const LatLng * b )` |
| [`geo\greatCircleDistanceM`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L381) | `double greatCircleDistanceM ( const LatLng * a , const LatLng * b )` |
| [`geo\greatCircleDistanceRads`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L372) | `double greatCircleDistanceRads ( const LatLng * a , const LatLng * b )` |
| [`geo\gridDisk`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L281) | `H3Error gridDisk ( H3Index origin , int k , H3Index * out )` |
| [`geo\gridDiskDistances`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L290) | `H3Error gridDiskDistances ( H3Index origin , int k , H3Index * out , int * distances )` |
| [`geo\gridDiskDistancesSafe`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L273) | `H3Error gridDiskDistancesSafe ( H3Index origin , int k , H3Index * out , int * distances )` |
| [`geo\gridDiskDistancesUnsafe`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L267) | `H3Error gridDiskDistancesUnsafe ( H3Index origin , int k , H3Index * out , int * distances )` |
| [`geo\gridDiskUnsafe`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L262) | `H3Error gridDiskUnsafe ( H3Index origin , int k , H3Index * out )` |
| [`geo\gridDisksUnsafe`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L277) | `H3Error gridDisksUnsafe ( H3Index * h3Set , int length , int k , H3Index * out )` |
| [`geo\gridDistance`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L831) | `H3Error gridDistance ( H3Index origin , H3Index h3 , int64_t * distance )` |
| [`geo\gridPathCells`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L844) | `H3Error gridPathCells ( H3Index start , H3Index end , H3Index * out )` |
| [`geo\gridPathCellsSize`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L840) | `H3Error gridPathCellsSize ( H3Index start , H3Index end , int64_t * size )` |
| [`geo\gridRing`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L305) | `H3Error gridRing ( H3Index origin , int k , H3Index * out )` |
| [`geo\gridRingUnsafe`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L302) | `H3Error gridRingUnsafe ( H3Index origin , int k , H3Index * out )` |
| [`geo\h3ToString`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L562) | `H3Error h3ToString ( H3Index h , char * str , size_t sz )` |
| [`geo\isPentagon`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L680) | `int isPentagon ( H3Index h )` |
| [`geo\isResClassIII`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L672) | `int isResClassIII ( H3Index h )` |
| [`geo\isValidCell`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L572) | `int isValidCell ( H3Index h )` |
| [`geo\isValidDirectedEdge`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L719) | `int isValidDirectedEdge ( H3Index edge )` |
| [`geo\isValidIndex`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L583) | `int isValidIndex ( H3Index h )` |
| [`geo\isValidVertex`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L823) | `int isValidVertex ( H3Index vertex )` |
| [`geo\latLngToCell`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L234) | `H3Error latLngToCell ( const LatLng * g , int res , H3Index * out )` |
| [`geo\localIjToCell`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L862) | `H3Error localIjToCell ( H3Index origin , const CoordIJ * ij , uint32_t mode , H3Index * out )` |
| [`geo\maxFaceCount`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L688) | `H3Error maxFaceCount ( H3Index h3 , int * out )` |
| [`geo\maxGridDiskSize`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L259) | `H3Error maxGridDiskSize ( int k , int64_t * out )` |
| [`geo\maxGridRingSize`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L299) | `H3Error maxGridRingSize ( int k , int64_t * out )` |
| [`geo\maxPolygonToCellsSize`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L313) | `H3Error maxPolygonToCellsSize ( const GeoPolygon * geoPolygon , int res , uint32_t flags , int64_t * out )` |
| [`geo\maxPolygonToCellsSizeExperimental`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L329) | `H3Error maxPolygonToCellsSizeExperimental ( const GeoPolygon * polygon , int res , uint32_t flags , int64_t * out )` |
| [`geo\originToDirectedEdges`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L761) | `H3Error originToDirectedEdges ( H3Index origin , H3Index * edges )` |
| [`geo\pentagonCount`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L501) | `int pentagonCount ( void )` |
| [`geo\polygonToCells`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L318) | `H3Error polygonToCells ( const GeoPolygon * geoPolygon , int res , uint32_t flags , H3Index * out )` |
| [`geo\polygonToCellsExperimental`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L333) | `H3Error polygonToCellsExperimental ( const GeoPolygon * polygon , int res , uint32_t flags , int64_t size , H3Index * out )` |
| [`geo\radsToDegs`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L364) | `double radsToDegs ( double radians )` |
| [`geo\res0CellCount`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L490) | `int res0CellCount ( void )` |
| [`geo\reverseDirectedEdge`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L780) | `H3Error reverseDirectedEdge ( H3Index edge , H3Index * out )` |
| [`geo\stringToH3`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L554) | `H3Error stringToH3 ( const char * str , H3Index * out )` |
| [`geo\uncompactCells`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L661) | `H3Error uncompactCells ( const H3Index * compactedSet , const int64_t numCompacted , H3Index * outSet , const int64_t numOut , const int res )` |
| [`geo\uncompactCellsSize`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L656) | `H3Error uncompactCellsSize ( const H3Index * compactedSet , const int64_t numCompacted , const int res , int64_t * out )` |
| [`geo\vertexToLatLng`](../../third_party/lmx_c99_compact/vendor/h3/src/h3lib/include/h3api.h.in#L815) | `H3Error vertexToLatLng ( H3Index vertex , LatLng * point )` |

<a id="library-geospatial-minmea"></a>
## minmea

Разбор навигационных сообщений NMEA и преобразование значений parser с фиксированной точкой в числа с плавающей точкой.

[Справка библиотеки](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/geospatial_minmea.lm3) · [Каталог операций](../../docs/core_catalog/catalog/geospatial_minmea.lmx)

### Пример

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
| `f` | Live minmea\_float with value=25 and scale=10. |

В проверке примера ожидается: `2.5`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`geo\minmea_check`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L207) | Check sentence validity and checksum. `bool minmea_check ( const char * sentence , bool strict )` |
| [`geo\minmea_checksum`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L202) | Calculate raw sentence checksum. `uint8_t minmea_checksum ( const char * sentence )` |
| [`geo\minmea_getdatetime`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L256) | Convert GPS UTC date/time representation to a UNIX calendar time. `int minmea_getdatetime ( struct tm * tm , const struct minmea_date * date , const struct minmea_time * time_ )` |
| [`geo\minmea_gettime`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L261) | Convert GPS UTC date/time representation to a UNIX timestamp. `int minmea_gettime ( struct timespec * ts , const struct minmea_date * date , const struct minmea_time * time_ )` |
| [`geo\minmea_isfield`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L310) | Check whether a character belongs to the set of characters allowed in a sentence data field. `static inline bool minmea_isfield ( char c )` |
| [`geo\minmea_parse_gbs`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L243) | `bool minmea_parse_gbs ( struct minmea_sentence_gbs * frame , const char * sentence )` |
| [`geo\minmea_parse_gga`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L245) | `bool minmea_parse_gga ( struct minmea_sentence_gga * frame , const char * sentence )` |
| [`geo\minmea_parse_gll`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L247) | `bool minmea_parse_gll ( struct minmea_sentence_gll * frame , const char * sentence )` |
| [`geo\minmea_parse_gsa`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L246) | `bool minmea_parse_gsa ( struct minmea_sentence_gsa * frame , const char * sentence )` |
| [`geo\minmea_parse_gst`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L248) | `bool minmea_parse_gst ( struct minmea_sentence_gst * frame , const char * sentence )` |
| [`geo\minmea_parse_gsv`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L249) | `bool minmea_parse_gsv ( struct minmea_sentence_gsv * frame , const char * sentence )` |
| [`geo\minmea_parse_rmc`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L244) | `bool minmea_parse_rmc ( struct minmea_sentence_rmc * frame , const char * sentence )` |
| [`geo\minmea_parse_vtg`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L250) | `bool minmea_parse_vtg ( struct minmea_sentence_vtg * frame , const char * sentence )` |
| [`geo\minmea_parse_zda`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L251) | `bool minmea_parse_zda ( struct minmea_sentence_zda * frame , const char * sentence )` |
| [`geo\minmea_rescale`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L266) | Rescale a fixed-point value to a different scale. `static inline int_least32_t minmea_rescale ( const struct minmea_float * f , int_least32_t new_scale )` |
| [`geo\minmea_scan`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L238) | Scanf-like processor for NMEA sentences. `bool minmea_scan ( const char * sentence , const char * format , ... )` |
| [`geo\minmea_sentence`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L217) | Get sentence id as string. `const char * minmea_sentence ( enum minmea_sentence_id id )` |
| [`geo\minmea_sentence_id`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L222) | `enum minmea_sentence_id minmea_sentence_id ( const char * sentence , bool strict )` |
| [`geo\minmea_talker_id`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L212) | `bool minmea_talker_id ( char talker [ 3 ] , const char * sentence )` |
| [`geo\minmea_tocoord`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L293) | Convert a raw coordinate to a floating point DD.DDD... value. `static inline float minmea_tocoord ( const struct minmea_float * f )` |
| [`geo\minmea_tofloat`](../../third_party/lmx_c99_compact/vendor/minmea/minmea.h#L282) | Convert a fixed-point value to a floating-point value. `static inline float minmea_tofloat ( const struct minmea_float * f )` |

<a id="library-geospatial-rtree"></a>
## rtree

Индексирование прямоугольников вдоль координатных осей и поиск их пересечений. Владение деревом и объектами приложения разделено.

[Справка библиотеки](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/geospatial_rtree.lm3) · [Каталог операций](../../docs/core_catalog/catalog/geospatial_rtree.lmx)

### Пример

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
| `tr` | Live default-dimensional rtree after successful insertion of two distinct rectangles, \[0,0\]-\[1,1\] and \[2,2\]-\[3,3\], with two live item handles. |

Условия примера:

- Require the retained two-dimensional DIMS configuration (RTREE\_DIMS=2 when overridden) for the stated coordinate fixture; adapt all coordinates if a different dimension is selected.
- Check both insertion results; destroy the tree and release separately owned item resources after the call.

В проверке примера ожидается: `2`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`geo\rtree_clone`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L28) | rtree\_clone makes an instant copy of the btree. `struct rtree * rtree_clone ( struct rtree * tr )` |
| [`geo\rtree_count`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L78) | rtree\_count returns the number of items in the rtree. `size_t rtree_count ( const struct rtree * tr )` |
| [`geo\rtree_delete`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L87) | rtree\_delete deletes an item from the rtree. `bool rtree_delete ( struct rtree * tr , const double * min , const double * max , const void * data )` |
| [`geo\rtree_delete_with_comparator`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L95) | rtree\_delete\_with\_comparator deletes an item from the rtree. `bool rtree_delete_with_comparator ( struct rtree * tr , const double * min , const double * max , const void * data , int ( * compare ) ( const void * a , const void * b , void * udata ) , void * udata )` |
| [`geo\rtree_free`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L23) | rtree\_free frees an rtree `void rtree_free ( struct rtree * tr )` |
| [`geo\rtree_insert`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L59) | rtree\_insert inserts an item into the rtree. `bool rtree_insert ( struct rtree * tr , const double * min , const double * max , const void * data )` |
| [`geo\rtree_new`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L14) | rtree\_new returns a new rtree `struct rtree * rtree_new ( void )` |
| [`geo\rtree_new_with_allocator`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L20) | `struct rtree * rtree_new_with_allocator ( void * ( * malloc ) ( size_t ) , void ( * free ) ( void * ) )` |
| [`geo\rtree_opt_relaxed_atomics`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L106) | `void rtree_opt_relaxed_atomics ( struct rtree * tr )` |
| [`geo\rtree_rect`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L102) | rtree\_rect returns the MBR. `void rtree_rect ( struct rtree * tr , double * min , double * max )` |
| [`geo\rtree_scan`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L73) | rtree\_scan iterates over every item in the rtree. `void rtree_scan ( const struct rtree * tr , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )` |
| [`geo\rtree_search`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L66) | rtree\_search searches the rtree and iterates over each item that intersect the provided rectangle. `void rtree_search ( const struct rtree * tr , const double * min , const double * max , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )` |
| [`geo\rtree_set_item_callbacks`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L38) | rtree\_set\_item\_callbacks sets the item clone and free callbacks that will be called internally by the rtree when items are inserted and removed. `void rtree_set_item_callbacks ( struct rtree * tr , bool ( * clone ) ( const void * item , void * * into , void * udata ) , void ( * free ) ( const void * item , void * udata ) )` |
| [`geo\rtree_set_udata`](../../third_party/lmx_c99_compact/vendor/rtree/rtree.h#L46) | rtree\_set\_udata sets the user-defined data. `void rtree_set_udata ( struct rtree * tr , void * udata )` |

<a id="library-geospatial-shapelib"></a>
## shapelib

Чтение и запись shapefile и их таблиц атрибутов DBF через явные дескрипторы.

[Справка библиотеки](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/geospatial_shapelib.lm3) · [Каталог операций](../../docs/core_catalog/catalog/geospatial_shapelib.lmx)

### Пример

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
| `psDBF` | Live DBFHandle opened read-only on an isolated fixture with fields NAME (character) and VALUE (numeric), and no other fields. |

Условия примера:

- Keep the DBF handle open through the call and close it afterwards; this test does not alter the file.

В проверке примера ожидается: `2`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`geo\DBFAddField`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L505) | `int SHPAPI_CALL DBFAddField ( DBFHandle hDBF , const char * pszFieldName , DBFFieldType eType , int nWidth , int nDecimals )` |
| [`geo\DBFAddNativeFieldType`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L508) | `int SHPAPI_CALL DBFAddNativeFieldType ( DBFHandle hDBF , const char * pszFieldName , char chType , int nWidth , int nDecimals )` |
| [`geo\DBFAlterFieldDefn`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L516) | `int SHPAPI_CALL DBFAlterFieldDefn ( DBFHandle psDBF , int iField , const char * pszFieldName , char chType , int nWidth , int nDecimals )` |
| [`geo\DBFCloneEmpty`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L566) | `DBFHandle SHPAPI_CALL DBFCloneEmpty ( const DBFHandle psDBF , const char * pszFilename )` |
| [`geo\DBFClose`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L569) | `void SHPAPI_CALL DBFClose ( DBFHandle hDBF )` |
| [`geo\DBFCreate`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L496) | `DBFHandle SHPAPI_CALL DBFCreate ( const char * pszDBFFile )` |
| [`geo\DBFCreateEx`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L497) | `DBFHandle SHPAPI_CALL DBFCreateEx ( const char * pszDBFFile , const char * pszCodePage )` |
| [`geo\DBFCreateLL`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L499) | `DBFHandle SHPAPI_CALL DBFCreateLL ( const char * pszDBFFile , const char * pszCodePage , const SAHooks * psHooks )` |
| [`geo\DBFDeleteField`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L512) | `int SHPAPI_CALL DBFDeleteField ( DBFHandle hDBF , int iField )` |
| [`geo\DBFGetCodePage`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L573) | `const char SHPAPI_CALL1 ( * ) DBFGetCodePage ( const DBFHandle psDBF )` |
| [`geo\DBFGetFieldCount`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L503) | `int SHPAPI_CALL DBFGetFieldCount ( const DBFHandle psDBF )` |
| [`geo\DBFGetFieldIndex`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L524) | `int SHPAPI_CALL DBFGetFieldIndex ( const DBFHandle psDBF , const char * pszFieldName )` |
| [`geo\DBFGetFieldInfo`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L520) | `DBFFieldType SHPAPI_CALL DBFGetFieldInfo ( const DBFHandle psDBF , int iField , char * pszFieldName , int * pnWidth , int * pnDecimals )` |
| [`geo\DBFGetNativeFieldType`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L571) | `char SHPAPI_CALL DBFGetNativeFieldType ( const DBFHandle hDBF , int iField )` |
| [`geo\DBFGetRecordCount`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L504) | `int SHPAPI_CALL DBFGetRecordCount ( const DBFHandle psDBF )` |
| [`geo\DBFIsAttributeNULL`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L537) | `int SHPAPI_CALL DBFIsAttributeNULL ( const DBFHandle hDBF , int iShape , int iField )` |
| [`geo\DBFIsRecordDeleted`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L562) | `int SHPAPI_CALL DBFIsRecordDeleted ( const DBFHandle psDBF , int iShape )` |
| [`geo\DBFMarkRecordDeleted`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L563) | `int SHPAPI_CALL DBFMarkRecordDeleted ( DBFHandle psDBF , int iShape , int bIsDeleted )` |
| [`geo\DBFOpen`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L491) | `DBFHandle SHPAPI_CALL DBFOpen ( const char * pszDBFFile , const char * pszAccess )` |
| [`geo\DBFOpenLL`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L493) | `DBFHandle SHPAPI_CALL DBFOpenLL ( const char * pszDBFFile , const char * pszAccess , const SAHooks * psHooks )` |
| [`geo\DBFReadDateAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L535) | `SHPDate SHPAPI_CALL DBFReadDateAttribute ( DBFHandle hDBF , int iShape , int iField )` |
| [`geo\DBFReadDoubleAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L529) | `double SHPAPI_CALL DBFReadDoubleAttribute ( DBFHandle hDBF , int iShape , int iField )` |
| [`geo\DBFReadIntegerAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L527) | `int SHPAPI_CALL DBFReadIntegerAttribute ( DBFHandle hDBF , int iShape , int iField )` |
| [`geo\DBFReadLogicalAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L534) | `const char SHPAPI_CALL1 ( * ) DBFReadLogicalAttribute ( DBFHandle hDBF , int iShape , int iField )` |
| [`geo\DBFReadStringAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L532) | `const char SHPAPI_CALL1 ( * ) DBFReadStringAttribute ( DBFHandle hDBF , int iShape , int iField )` |
| [`geo\DBFReadTuple`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L558) | `const char SHPAPI_CALL1 ( * ) DBFReadTuple ( DBFHandle psDBF , int hEntity )` |
| [`geo\DBFReorderFields`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L514) | `int SHPAPI_CALL DBFReorderFields ( DBFHandle psDBF , const int * panMap )` |
| [`geo\DBFSetLastModifiedDate`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L575) | `void SHPAPI_CALL DBFSetLastModifiedDate ( DBFHandle psDBF , int nYYSince1900 , int nMM , int nDD )` |
| [`geo\DBFSetWriteEndOfFileChar`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L578) | `void SHPAPI_CALL DBFSetWriteEndOfFileChar ( DBFHandle psDBF , int bWriteFlag )` |
| [`geo\DBFUpdateHeader`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L570) | `void SHPAPI_CALL DBFUpdateHeader ( DBFHandle hDBF )` |
| [`geo\DBFWriteAttributeDirectly`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L556) | `int SHPAPI_CALL DBFWriteAttributeDirectly ( DBFHandle psDBF , int hEntity , int iField , const void * pValue )` |
| [`geo\DBFWriteDateAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L553) | `int SHPAPI_CALL DBFWriteDateAttribute ( DBFHandle hDBF , int iShape , int iField , const SHPDate * dateFieldValue )` |
| [`geo\DBFWriteDoubleAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L542) | `int SHPAPI_CALL DBFWriteDoubleAttribute ( DBFHandle hDBF , int iShape , int iField , double dFieldValue )` |
| [`geo\DBFWriteIntegerAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L540) | `int SHPAPI_CALL DBFWriteIntegerAttribute ( DBFHandle hDBF , int iShape , int iField , int nFieldValue )` |
| [`geo\DBFWriteLogicalAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L550) | `int SHPAPI_CALL DBFWriteLogicalAttribute ( DBFHandle hDBF , int iShape , int iField , const char lFieldValue )` |
| [`geo\DBFWriteNULLAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L547) | `int SHPAPI_CALL DBFWriteNULLAttribute ( DBFHandle hDBF , int iShape , int iField )` |
| [`geo\DBFWriteStringAttribute`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L544) | `int SHPAPI_CALL DBFWriteStringAttribute ( DBFHandle hDBF , int iShape , int iField , const char * pszFieldValue )` |
| [`geo\DBFWriteTuple`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L559) | `int SHPAPI_CALL DBFWriteTuple ( DBFHandle psDBF , int hEntity , const void * pRawTuple )` |
| [`geo\SASetupDefaultHooks`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L154) | `void SHPAPI_CALL SASetupDefaultHooks ( SAHooks * psHooks )` |
| [`geo\SASetupUtf8Hooks`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L156) | `void SHPAPI_CALL SASetupUtf8Hooks ( SAHooks * psHooks )` |
| [`geo\SBNCloseDiskTree`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L405) | `void SHPAPI_CALL SBNCloseDiskTree ( SBNSearchHandle hSBN )` |
| [`geo\SBNOpenDiskTree`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L402) | `SBNSearchHandle SHPAPI_CALL SBNOpenDiskTree ( const char * pszSBNFilename , const SAHooks * psHooks )` |
| [`geo\SBNSearchDiskTree`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L408) | `int SHPAPI_CALL1 ( * ) SBNSearchDiskTree ( const SBNSearchHandle hSBN , const double * padfBoundsMin , const double * padfBoundsMax , int * pnShapeCount )` |
| [`geo\SBNSearchDiskTreeInteger`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L413) | `int SHPAPI_CALL1 ( * ) SBNSearchDiskTreeInteger ( const SBNSearchHandle hSBN , int bMinX , int bMinY , int bMaxX , int bMaxY , int * pnShapeCount )` |
| [`geo\SBNSearchFreeIds`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L417) | `void SHPAPI_CALL SBNSearchFreeIds ( int * panShapeId )` |
| [`geo\SHPCheckBoundsOverlap`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L374) | `int SHPAPI_CALL SHPCheckBoundsOverlap ( const double * , const double * , const double * , const double * , int )` |
| [`geo\SHPClose`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L316) | `void SHPAPI_CALL SHPClose ( SHPHandle hSHP )` |
| [`geo\SHPCloseDiskTree`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L386) | `void SHPAPI_CALL SHPCloseDiskTree ( SHPTreeDiskHandle hDiskTree )` |
| [`geo\SHPComputeExtents`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L304) | `void SHPAPI_CALL SHPComputeExtents ( SHPObject * psObject )` |
| [`geo\SHPCreate`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L292) | `SHPHandle SHPAPI_CALL SHPCreate ( const char * pszShapeFile , int nShapeType )` |
| [`geo\SHPCreateLL`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L293) | `SHPHandle SHPAPI_CALL SHPCreateLL ( const char * pszShapeFile , int nShapeType , const SAHooks * psHooks )` |
| [`geo\SHPCreateObject`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L306) | `SHPObject SHPAPI_CALL1 ( * ) SHPCreateObject ( int nSHPType , int nShapeId , int nParts , const int * panPartStart , const int * panPartType , int nVertices , const double * padfX , const double * padfY , const double * padfZ , const double * padfM )` |
| [`geo\SHPCreateSimpleObject`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L311) | `SHPObject SHPAPI_CALL1 ( * ) SHPCreateSimpleObject ( int nSHPType , int nVertices , const double * padfX , const double * padfY , const double * padfZ )` |
| [`geo\SHPCreateTree`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L361) | `SHPTree SHPAPI_CALL1 ( * ) SHPCreateTree ( SHPHandle hSHP , int nDimension , int nMaxDepth , const double * padfBoundsMin , const double * padfBoundsMax )` |
| [`geo\SHPDestroyObject`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L303) | `void SHPAPI_CALL SHPDestroyObject ( SHPObject * psObject )` |
| [`geo\SHPDestroyTree`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L363) | `void SHPAPI_CALL SHPDestroyTree ( SHPTree * hTree )` |
| [`geo\SHPGetInfo`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L295) | `void SHPAPI_CALL SHPGetInfo ( const SHPHandle hSHP , int * pnEntities , int * pnShapeType , double * padfMinBound , double * padfMaxBound )` |
| [`geo\SHPOpen`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L273) | `SHPHandle SHPAPI_CALL SHPOpen ( const char * pszShapeFile , const char * pszAccess )` |
| [`geo\SHPOpenDiskTree`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L383) | `SHPTreeDiskHandle SHPAPI_CALL SHPOpenDiskTree ( const char * pszQIXFilename , const SAHooks * psHooks )` |
| [`geo\SHPOpenLL`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L275) | `SHPHandle SHPAPI_CALL SHPOpenLL ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )` |
| [`geo\SHPOpenLLEx`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L278) | `SHPHandle SHPAPI_CALL SHPOpenLLEx ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks , int bRestoreSHX )` |
| [`geo\SHPPartTypeName`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L320) | `const char SHPAPI_CALL1 ( * ) SHPPartTypeName ( int nPartType )` |
| [`geo\SHPReadObject`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L299) | `SHPObject SHPAPI_CALL1 ( * ) SHPReadObject ( const SHPHandle hSHP , int iShape )` |
| [`geo\SHPRestoreSHX`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L282) | `int SHPAPI_CALL SHPRestoreSHX ( const char * pszShapeFile , const char * pszAccess , const SAHooks * psHooks )` |
| [`geo\SHPRewindObject`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L314) | `int SHPAPI_CALL SHPRewindObject ( const SHPHandle hSHP , SHPObject * psObject )` |
| [`geo\SHPSearchDiskTree`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L378) | `int SHPAPI_CALL1 ( * ) SHPSearchDiskTree ( FILE * fp , double * padfBoundsMin , double * padfBoundsMax , int * pnShapeCount )` |
| [`geo\SHPSearchDiskTreeEx`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L389) | `int SHPAPI_CALL1 ( * ) SHPSearchDiskTreeEx ( const SHPTreeDiskHandle hDiskTree , double * padfBoundsMin , double * padfBoundsMax , int * pnShapeCount )` |
| [`geo\SHPSetFastModeReadObject`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L290) | `void SHPAPI_CALL SHPSetFastModeReadObject ( SHPHandle hSHP , int bFastMode )` |
| [`geo\SHPTreeAddShapeId`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L367) | `int SHPAPI_CALL SHPTreeAddShapeId ( SHPTree * hTree , SHPObject * psObject )` |
| [`geo\SHPTreeFindLikelyShapes`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L372) | `int SHPAPI_CALL1 ( * ) SHPTreeFindLikelyShapes ( const SHPTree * hTree , double * padfBoundsMin , double * padfBoundsMax , int * )` |
| [`geo\SHPTreeTrimExtraNodes`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L369) | `void SHPAPI_CALL SHPTreeTrimExtraNodes ( SHPTree * hTree )` |
| [`geo\SHPTypeName`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L319) | `const char SHPAPI_CALL1 ( * ) SHPTypeName ( int nSHPType )` |
| [`geo\SHPWriteHeader`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L317) | `void SHPAPI_CALL SHPWriteHeader ( SHPHandle hSHP )` |
| [`geo\SHPWriteObject`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L300) | `int SHPAPI_CALL SHPWriteObject ( SHPHandle hSHP , int iShape , const SHPObject * psObject )` |
| [`geo\SHPWriteTree`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L365) | `int SHPAPI_CALL SHPWriteTree ( SHPTree * hTree , const char * pszFilename )` |
| [`geo\SHPWriteTreeLL`](../../third_party/lmx_c99_compact/vendor/shapelib/shapefil.h#L393) | `int SHPAPI_CALL SHPWriteTreeLL ( SHPTree * hTree , const char * pszFilename , const SAHooks * psHooks )` |

[Все группы операторов](../operators.ru.md)
