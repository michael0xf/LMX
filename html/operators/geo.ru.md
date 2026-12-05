# Геометрия и координаты

Геометрия и координаты — библиотеки GeographicLib C, H3, minmea, rtree.c и Shapelib.

[Все группы операторов](../operators.ru.md)

Группа: `geo`.

Выберите представление задачи: географические координаты, ячейки пространственной сетки, прямоугольники индекса или геометрию файла. H3 принимает углы в радианах; геодезические операции на эллипсоиде — в градусах, а расстояния задают в метрах.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| GeographicLib C | [Справка](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geospatial_geodesic.lm3) | Прямая и обратная геодезические задачи на инициализированном эллипсоиде. |
| H3 | [Справка](../../docs/core_catalog/bindings/geospatial_h3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geospatial_h3.lm3) | H3 индексирует положения на иерархической шестиугольной сетке. |
| minmea | [Справка](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geospatial_minmea.lm3) | Разбор навигационных сообщений NMEA и преобразование полученных значений с фиксированной точкой в числа с плавающей точкой. |
| rtree.c | [Справка](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geospatial_rtree.lm3) | Индексирование прямоугольников вдоль координатных осей и поиск их пересечений. |
| Shapelib | [Справка](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geospatial_shapelib.lm3) | Чтение и запись shapefile и их таблиц атрибутов DBF через явные дескрипторы. |

## Связанные группы

- [Пересечения и столкновения](geo-collision.ru.md) — `geo\collision`.
- [Разбиение геометрических фигур](geo-tessellation.ru.md) — `geo\tessellation`.

## Содержание

- [Координаты и картографические преобразования](#purpose-projection)
- [Пересечения и столкновения](#purpose-intersection)
- [Фигуры и границы](#purpose-shapes)
- [Вершины ячеек сетки](#purpose-mesh)
- [Расстояния, площади и ориентация](#purpose-measures)
- [Файлы, пространственный индекс и данные сетки](#purpose-support)

<a id="purpose-projection"></a>
## Координаты и картографические преобразования

Преобразование координат, чтение навигационного сообщения и выбор ячейки сетки имеют разные входы. Для повторных геодезических расчётов сначала задайте эллипсоид, затем решайте прямую или обратную задачу.

- `geo\radsToDegs`
- `geo\degsToRads`
- `geo\cellToLatLng`
- `geo\geod_direct` — Решить прямую геодезическую задачу.
- `geo\geod_directline` — Инициализировать geod_geodesicline по прямой геодезической задаче.
- `geo\geod_gendirect` — Решить обобщённую прямую геодезическую задачу.
- `geo\geod_gendirectline` — Инициализировать geod_geodesicline по прямой геодезической задаче с расстоянием или длиной дуги.
- `geo\geod_geninverse` — Выполнить обобщённый обратный геодезический расчёт.
- `geo\geod_genposition` — Вычислить положение на геодезической линии в общем виде.
- `geo\geod_gensetdistance` — Задать положение точки 3 через расстояние или длину дуги.
- `geo\geod_init` — Инициализировать объект geod_geodesic.
- `geo\geod_inverse` — Решить обратную геодезическую задачу.
- `geo\geod_inverseline` — Инициализировать geod_geodesicline по обратной геодезической задаче.
- `geo\geod_lineinit` — Инициализировать объект geod_geodesicline.
- `geo\geod_polygon_addedge` — Добавить ребро в многоугольник или ломаную.
- `geo\geod_polygon_addpoint` — Добавить точку в многоугольник или ломаную.
- `geo\geod_polygon_clear` — Очистить многоугольник для построения нового.
- `geo\geod_polygon_compute`
- `geo\geod_polygon_init` — Инициализировать объект geod_polygon.
- `geo\geod_polygon_testedge`
- `geo\geod_polygon_testpoint`
- `geo\geod_polygonarea` — Вычислить площадь геодезического многоугольника.
- `geo\geod_position` — Вычислить положение на геодезической линии geod_geodesicline.
- `geo\geod_setdistance` — Задать положение точки 3 через расстояние.
- `geo\latLngToCell`
- `geo\minmea_tocoord` — Преобразовать исходную координату в десятичные градусы DD.DDD… с плавающей точкой.
- `geo\vertexToLatLng`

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

[Пример на LMX](../../docs/core_catalog/bindings/geospatial_h3.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/geospatial_h3.help.lmx#L61)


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

[Пример на LMX](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx#L87) · [Тест на LMX](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx#L114)


<a id="purpose-intersection"></a>
## Пересечения и столкновения

R-tree отбирает объекты по пересечению их прямоугольных границ. Данные приложения остаются связаны с вставленными объектами; дерево хранит пространственный индекс.

- `geo\SHPTreeFindLikelyShapes`
- `geo\SHPSearchDiskTreeEx`
- `geo\SHPSearchDiskTree`
- `geo\SBNSearchDiskTreeInteger`
- `geo\SBNSearchDiskTree`
- `geo\rtree_search` — Найти в R-дереве и обойти элементы, пересекающие указанный прямоугольник.
- `geo\SHPCheckBoundsOverlap`

<a id="purpose-shapes"></a>
## Фигуры и границы

Операции сетки работают с индексами ячеек и их границами; операции shapefile — с объектами геометрии и открытыми файлами. Созданный объект и открытый файл имеют отдельные операции освобождения.

- `geo\cellToBoundary`
- `geo\cellsToDirectedEdge`
- `geo\cellsToLinkedMultiPolygon`
- `geo\destroyLinkedMultiPolygon`
- `geo\directedEdgeToBoundary`
- `geo\directedEdgeToCells`
- `geo\getDirectedEdgeDestination`
- `geo\getDirectedEdgeOrigin`
- `geo\greatCircleDistanceKm`
- `geo\greatCircleDistanceM`
- `geo\greatCircleDistanceRads`
- `geo\isValidDirectedEdge`
- `geo\maxPolygonToCellsSize`
- `geo\maxPolygonToCellsSizeExperimental`
- `geo\originToDirectedEdges`
- `geo\polygonToCells`
- `geo\polygonToCellsExperimental`
- `geo\reverseDirectedEdge`
- `geo\rtree_rect` — Получить минимальный ограничивающий прямоугольник.

<a id="purpose-mesh"></a>
## Вершины ячеек сетки

- `geo\cellToVertex`
- `geo\cellToVertexes`
- `geo\edgeToVertexes`
- `geo\isValidVertex`

<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

Площадь, длина и расстояние вычисляются в системе единиц выбранного представления. Для геодезических линий форма Земли задаётся параметрами эллипсоида.

- `geo\getHexagonEdgeLengthAvgM`
- `geo\getHexagonEdgeLengthAvgKm`
- `geo\edgeLengthRads`
- `geo\edgeLengthM`
- `geo\edgeLengthKm`
- `geo\cellAreaKm2`
- `geo\cellAreaM2`
- `geo\cellAreaRads2`
- `geo\getHexagonAreaAvgKm2`
- `geo\getHexagonAreaAvgM2`
- `geo\gridDiskDistances`
- `geo\gridDiskDistancesSafe`
- `geo\gridDiskDistancesUnsafe`
- `geo\gridDistance`

<a id="purpose-support"></a>
## Файлы, пространственный индекс и данные сетки


<a id="family-index"></a>
### Пространственный индекс

- `geo\rtree_clone` — Клонировать R-дерево с отложенным копированием изменяемых узлов.
- `geo\rtree_count` — Получить число элементов R-дерева.
- `geo\rtree_delete` — Удалить элемент из R-дерева.
- `geo\rtree_delete_with_comparator` — Удалить элемент из R-дерева с использованием функции сравнения.
- `geo\rtree_free` — Освободить R-дерево.
- `geo\rtree_insert` — Вставить элемент в R-дерево.
- `geo\rtree_new` — Создать R-дерево.
- `geo\rtree_new_with_allocator`
- `geo\rtree_opt_relaxed_atomics`
- `geo\rtree_scan` — Обойти все элементы R-дерева.
- `geo\rtree_set_item_callbacks` — Задать callback копирования и освобождения элементов при вставке в R-дерево и удалении из него.
- `geo\rtree_set_udata` — Задать пользовательские данные R-дерева.

<a id="example-capi_d9aef1298360f406"></a>
#### Пример: `geo\rtree_count`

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

[Пример на LMX](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx#L62)


<a id="family-attributes"></a>
### Таблицы атрибутов

- `geo\DBFWriteAttributeDirectly`
- `geo\DBFCloneEmpty`
- `geo\DBFAddField`
- `geo\DBFAddNativeFieldType`
- `geo\DBFAlterFieldDefn`
- `geo\DBFClose`
- `geo\DBFCreate`
- `geo\DBFCreateEx`
- `geo\DBFCreateLL`
- `geo\DBFDeleteField`
- `geo\DBFGetCodePage`
- `geo\DBFGetFieldCount`
- `geo\DBFGetFieldIndex`
- `geo\DBFGetFieldInfo`
- `geo\DBFGetNativeFieldType`
- `geo\DBFGetRecordCount`
- `geo\DBFIsAttributeNULL`
- `geo\DBFIsRecordDeleted`
- `geo\DBFMarkRecordDeleted`
- `geo\DBFOpen`
- `geo\DBFOpenLL`
- `geo\DBFReadDateAttribute`
- `geo\DBFReadDoubleAttribute`
- `geo\DBFReadIntegerAttribute`
- `geo\DBFReadLogicalAttribute`
- `geo\DBFReadStringAttribute`
- `geo\DBFReadTuple`
- `geo\DBFReorderFields`
- `geo\DBFSetLastModifiedDate`
- `geo\DBFSetWriteEndOfFileChar`
- `geo\DBFUpdateHeader`
- `geo\DBFWriteDateAttribute`
- `geo\DBFWriteDoubleAttribute`
- `geo\DBFWriteIntegerAttribute`
- `geo\DBFWriteLogicalAttribute`
- `geo\DBFWriteNULLAttribute`
- `geo\DBFWriteStringAttribute`
- `geo\DBFWriteTuple`

<a id="example-capi_cf7b23ed3f7790a9"></a>
#### Пример: `geo\DBFGetFieldCount`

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

[Пример на LMX](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx#L61)


<a id="family-geometry-files"></a>
### Файлы геометрии и пространственные деревья

- `geo\SASetupDefaultHooks`
- `geo\SASetupUtf8Hooks`
- `geo\SBNCloseDiskTree`
- `geo\SBNOpenDiskTree`
- `geo\SBNSearchFreeIds`
- `geo\SHPClose`
- `geo\SHPCloseDiskTree`
- `geo\SHPComputeExtents`
- `geo\SHPCreate`
- `geo\SHPCreateLL`
- `geo\SHPCreateObject`
- `geo\SHPCreateSimpleObject`
- `geo\SHPCreateTree`
- `geo\SHPDestroyObject`
- `geo\SHPDestroyTree`
- `geo\SHPGetInfo`
- `geo\SHPOpen`
- `geo\SHPOpenDiskTree`
- `geo\SHPOpenLL`
- `geo\SHPOpenLLEx`
- `geo\SHPPartTypeName`
- `geo\SHPReadObject`
- `geo\SHPRestoreSHX`
- `geo\SHPRewindObject`
- `geo\SHPSetFastModeReadObject`
- `geo\SHPTreeAddShapeId`
- `geo\SHPTreeTrimExtraNodes`
- `geo\SHPTypeName`
- `geo\SHPWriteHeader`
- `geo\SHPWriteObject`
- `geo\SHPWriteTree`
- `geo\SHPWriteTreeLL`


<a id="family-grid"></a>
### Ячейки географической сетки

- `geo\areNeighborCells`
- `geo\cellToCenterChild`
- `geo\cellToChildPos`
- `geo\cellToChildren`
- `geo\cellToChildrenSize`
- `geo\cellToLocalIj`
- `geo\cellToParent`
- `geo\childPosToCell`
- `geo\compactCells`
- `geo\constructCell`
- `geo\describeH3Error`
- `geo\getBaseCellNumber`
- `geo\getIcosahedronFaces`
- `geo\getIndexDigit`
- `geo\getNumCells`
- `geo\getPentagons`
- `geo\getRes0Cells`
- `geo\getResolution`
- `geo\gridDisk`
- `geo\gridDiskUnsafe`
- `geo\gridDisksUnsafe`
- `geo\gridPathCells`
- `geo\gridPathCellsSize`
- `geo\gridRing`
- `geo\gridRingUnsafe`
- `geo\h3ToString`
- `geo\isPentagon`
- `geo\isResClassIII`
- `geo\isValidCell`
- `geo\isValidIndex`
- `geo\localIjToCell`
- `geo\maxFaceCount`
- `geo\maxGridDiskSize`
- `geo\maxGridRingSize`
- `geo\pentagonCount`
- `geo\res0CellCount`
- `geo\stringToH3`
- `geo\uncompactCells`
- `geo\uncompactCellsSize`


<a id="family-navigation"></a>
### Навигационные сообщения NMEA

- `geo\minmea_check` — Проверить корректность сообщения и контрольную сумму.
- `geo\minmea_checksum` — Вычислить контрольную сумму исходного сообщения.
- `geo\minmea_getdatetime` — Преобразовать дату и время GPS в UTC в календарное время UNIX.
- `geo\minmea_gettime` — Преобразовать дату и время GPS в UTC во временную метку UNIX.
- `geo\minmea_isfield` — Проверить допустимость символа в поле данных сообщения.
- `geo\minmea_parse_gbs`
- `geo\minmea_parse_gga`
- `geo\minmea_parse_gll`
- `geo\minmea_parse_gsa`
- `geo\minmea_parse_gst`
- `geo\minmea_parse_gsv`
- `geo\minmea_parse_rmc`
- `geo\minmea_parse_vtg`
- `geo\minmea_parse_zda`
- `geo\minmea_rescale` — Изменить масштаб числа с фиксированной точкой.
- `geo\minmea_scan` — Разобрать сообщение NMEA по формату, подобному scanf.
- `geo\minmea_sentence` — Получить идентификатор сообщения как строку.
- `geo\minmea_sentence_id`
- `geo\minmea_talker_id`
- `geo\minmea_tofloat` — Преобразовать число с фиксированной точкой в число с плавающей точкой.

<a id="example-capi_5c12e8e371fabc52"></a>
#### Пример: `geo\minmea_tofloat`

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

[Пример на LMX](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx#L43) · [Тест на LMX](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx#L60)


[Все группы операторов](../operators.ru.md)
