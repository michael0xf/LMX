# Геометрия и координаты

Геометрия и координаты — библиотеки GeographicLib C, H3, minmea, rtree.c и Shapelib.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo`.

Выберите представление задачи: географические координаты, ячейки пространственной сетки, прямоугольники индекса или геометрию файла. H3 принимает углы в радианах; геодезические операции на эллипсоиде — в градусах, а расстояния задают в метрах.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| GeographicLib C | [Справка](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L2163) | Прямая и обратная геодезические задачи на инициализированном эллипсоиде. |
| H3 | [Справка](../../docs/core_catalog/bindings/geospatial_h3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L2696) | H3 индексирует положения на иерархической шестиугольной сетке. |
| minmea | [Справка](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L4159) | Разбор навигационных сообщений NMEA и преобразование полученных значений с фиксированной точкой в числа с плавающей точкой. |
| rtree.c | [Справка](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L4520) | Индексирование прямоугольников вдоль координатных осей и поиск их пересечений. |
| Shapelib | [Справка](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L4793) | Чтение и запись shapefile и их таблиц атрибутов DBF через явные дескрипторы. |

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

| Аргументы | Назначение и использование |
| --- | --- |
| `g`, `l`, `p` | Описание эллипсоида, подготовленной геодезической линии или накапливаемого многоугольника. |
| `lat1`, `lon1`, `lat2`, `lon2`, `azi1` | В geodesic широты, долготы и азимуты задаются в градусах. H3 `LatLng` хранит радианы. |
| `s12`, `s12_a12`, `flags`, `caps` | Расстояние в метрах; `s12_a12` может задавать дугу в градусах при соответствующем флаге. `caps` выбирает вычисляемые характеристики линии. |
| `plat2`, `plon2`, `pazi2`, `ps12`, `pm12`, `pM12`, `pM21`, `pS12` | Выходные координаты/азимут, расстояние и приведённая длина в метрах, масштабы и площадь в m². |
| `pA`, `pP` | Выходные площадь в m² и периметр в метрах. |

- [`geo\radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L2712)
- [`geo\degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L2702)
- [`geo\cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3133)
- [`geo\geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L2223) — Решить прямую геодезическую задачу.
- [`geo\geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L2342) — Инициализировать geod_geodesicline по прямой геодезической задаче.
- [`geo\geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L2264) — Решить обобщённую прямую геодезическую задачу.
- [`geo\geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L2325) — Инициализировать geod_geodesicline по прямой геодезической задаче с расстоянием или длиной дуги.
- [`geo\geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L2205) — Выполнить обобщённый обратный геодезический расчёт.
- [`geo\geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L2486) — Вычислить положение на геодезической линии в общем виде.
- [`geo\geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L2465) — Задать положение точки 3 через расстояние или длину дуги.
- [`geo\geod_init`](../../docs/core_catalog/bindings/geo.lm2#L2183) — Инициализировать объект geod_geodesic.
- [`geo\geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L2240) — Решить обратную геодезическую задачу.
- [`geo\geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L2358) — Инициализировать geod_geodesicline по обратной геодезической задаче.
- [`geo\geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L2436) — Инициализировать объект geod_geodesicline.
- [`geo\geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L2407) — Добавить ребро в многоугольник или ломаную.
- [`geo\geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L2420) — Добавить точку в многоугольник или ломаную.
- [`geo\geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L2497) — Очистить многоугольник для построения нового.
- [`geo\geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L2452)
- [`geo\geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L2291) — Инициализировать объект geod_polygon.
- [`geo\geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L2376)
- [`geo\geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L2393)
- [`geo\geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L2307) — Вычислить площадь геодезического многоугольника.
- [`geo\geod_position`](../../docs/core_catalog/bindings/geo.lm2#L2279) — Вычислить положение на геодезической линии geod_geodesicline.
- [`geo\geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L2170) — Задать положение точки 3 через расстояние.
- [`geo\latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L2849)
- [`geo\minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L4241) — Преобразовать исходную координату в десятичные градусы DD.DDD… с плавающей точкой.
- [`geo\vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L3214)

<a id="example-capi_3932e2695b69a859"></a>
### Пример: `geo\degsToRads`

Перевод нуля градусов точно в ноль радиан.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\h3\prepared\degsToRads(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `degrees` | `0.0` — Угол в градусах. |

В проверке примера ожидается: `0.0`.

[Пример на LMX](../../docs/core_catalog/bindings/geospatial_h3.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/geospatial_h3.help.lmx#L62)


<a id="example-capi_526003efb9fc7595"></a>
### Пример: `geo\geod_geninverse`

Для совпадающих экваториальных координат обратная задача даёт нулевые дугу и расстояние.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\geodesic\prepared\geod_geninverse(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx#L89) · [Тест на LMX](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx#L115)


<a id="purpose-intersection"></a>
## Пересечения и столкновения

R-tree отбирает объекты по пересечению их прямоугольных границ. Данные приложения остаются связаны с вставленными объектами; дерево хранит пространственный индекс.

| Аргументы | Назначение и использование |
| --- | --- |
| `hTree`, `hDiskTree`, `hSBN`, `tr` | Пространственное дерево поиска в памяти или файле. |
| `padfBoundsMin`, `padfBoundsMax`, `min`, `max` | Минимальные и максимальные координаты прямоугольника запроса по каждой оси. |
| `pnShapeCount` | Место для числа найденных геометрических объектов. |
| `iter`, `udata` | Callback обработки найденных элементов R-tree и пользовательские данные. |

- [`geo\SHPTreeFindLikelyShapes`](../../docs/core_catalog/bindings/geo.lm2#L5437)
- [`geo\SHPSearchDiskTreeEx`](../../docs/core_catalog/bindings/geo.lm2#L5257)
- [`geo\SHPSearchDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5409)
- [`geo\SBNSearchDiskTreeInteger`](../../docs/core_catalog/bindings/geo.lm2#L5042)
- [`geo\SBNSearchDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5270)
- [`geo\rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L4556) — Найти в R-дереве и обойти элементы, пересекающие указанный прямоугольник.
- [`geo\SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L5324)

<a id="purpose-shapes"></a>
## Фигуры и границы

Операции сетки работают с индексами ячеек и их границами; операции shapefile — с объектами геометрии и открытыми файлами. Созданный объект и открытый файл имеют отдельные операции освобождения.

| Аргументы | Назначение и использование |
| --- | --- |
| `h3`, `origin`, `destination`, `edge` | Индексы H3-ячеек либо направленного ребра между ними. |
| `polygon`, `geoPolygon`, `gp`, `res` | Многоугольник с координатами в радианах и разрешение H3 от 0 до 15. |
| `out`, `gb`, `originDestination`, `edges`, `size` | Места для результата: границы, пары ячеек, рёбра или число необходимых элементов. |
| `h3Set`, `numHexes` | Массив ячеек и число элементов при восстановлении границы набора. |

- [`geo\cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3144)
- [`geo\cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3272)
- [`geo\cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L2861)
- [`geo\destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L3379)
- [`geo\directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L3069)
- [`geo\directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L3101)
- [`geo\getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L3112)
- [`geo\getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L3117)
- [`geo\greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L3349)
- [`geo\greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L3354)
- [`geo\greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L3359)
- [`geo\isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3412)
- [`geo\maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L2890)
- [`geo\maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L2908)
- [`geo\originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L3192)
- [`geo\polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L2895)
- [`geo\polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L2876)
- [`geo\reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L3122)
- [`geo\rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L4632) — Получить минимальный ограничивающий прямоугольник.

<a id="purpose-mesh"></a>
## Вершины ячеек сетки

| Аргументы | Назначение и использование |
| --- | --- |
| `origin`, `vertexNum` | Индекс ячейки H3 и локальный номер её вершины. |
| `vertex`, `edge`, `v1`, `v2` | Индекс вершины/ребра или номера вершин при переходе между представлениями. |
| `out`, `vertexes` | Место для индекса вершины или массива вершин ячейки. |

- [`geo\cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L3033)
- [`geo\cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3203)
- [`geo\edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L3227)
- [`geo\isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L3457)

<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

Площадь, длина и расстояние вычисляются в системе единиц выбранного представления. Для геодезических линий форма Земли задаётся параметрами эллипсоида.

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `h3`, `edge`, `origin` | Ячейка, ребро или начальная ячейка H3, для которых вычисляется характеристика. |
| `res` | Разрешение H3 0–15 для средней площади/длины. |
| `k` | Радиус окрестности в числе шагов по сетке, а не физических единицах. |
| `out`, `length`, `distance`, `distances` | Места для результата; суффикс Km/M/Rads определяет единицы, площади используют их квадрат, grid-distance — число шагов. |

- [`geo\getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L2783)
- [`geo\getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L2778)
- [`geo\edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L3090)
- [`geo\edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L3085)
- [`geo\edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L3080)
- [`geo\cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L3171)
- [`geo\cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L3176)
- [`geo\cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L3181)
- [`geo\getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L2768)
- [`geo\getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L2773)
- [`geo\gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L3047)
- [`geo\gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L3052)
- [`geo\gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3057)
- [`geo\gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L3284)

<a id="purpose-support"></a>
## Файлы, пространственный индекс и данные сетки


<a id="family-index"></a>
### Пространственный индекс

| Аргументы | Назначение и использование |
| --- | --- |
| `tr` | Изменяемое R-tree. |
| `min`, `max` | Границы объекта по осям; число координат соответствует размерности дерева. |
| `data` | Пользовательские данные элемента, связываемые с его границами. |
| `iter`, `compare`, `clone`, `free`, `udata` | Callback обхода, сравнения, копирования и освобождения элементов с пользовательскими данными. |

- [`geo\rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L4605) — Клонировать R-дерево с отложенным копированием изменяемых узлов.
- [`geo\rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L4610) — Получить число элементов R-дерева.
- [`geo\rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L4645) — Удалить элемент из R-дерева.
- [`geo\rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L4572) — Удалить элемент из R-дерева с использованием функции сравнения.
- [`geo\rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L4615) — Освободить R-дерево.
- [`geo\rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L4650) — Вставить элемент в R-дерево.
- [`geo\rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L4582) — Создать R-дерево.
- [`geo\rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L4594)
- [`geo\rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L4620)
- [`geo\rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L4541) — Обойти все элементы R-дерева.
- [`geo\rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L4528) — Задать callback копирования и освобождения элементов при вставке в R-дерево и удалении из него.
- [`geo\rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L4661) — Задать пользовательские данные R-дерева.

<a id="example-capi_d9aef1298360f406"></a>
#### Пример: `geo\rtree_count`

Подсчёт двух успешно вставленных непересекающихся прямоугольников.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\rtree\prepared\rtree_count(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `tr` | Живое `rtree` размерности по умолчанию после успешной вставки двух различных прямоугольников `[0,0]-[1,1]` и `[2,2]-[3,3]` с двумя живыми дескрипторами элементов. |

Условия примера:

- Для указанных координат требуется двумерная конфигурация `DIMS` (`RTREE_DIMS = 2` при переопределении). При другой размерности измените все координаты.
- Проверьте результаты обеих вставок. После вызова уничтожьте дерево и освободите ресурсы элементов, которыми владеете отдельно.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx#L63)


<a id="family-attributes"></a>
### Таблицы атрибутов

| Аргументы | Назначение и использование |
| --- | --- |
| `hDBF`, `psDBF` | Открытая DBF-таблица атрибутов. |
| `iShape`, `hEntity`, `iField` | Индекс записи и индекс поля, начиная с нуля. |
| `pszFieldName`, `eType`, `chType`, `nWidth`, `nDecimals` | Имя и тип поля, ширина записи и число десятичных знаков. |
| `pValue`, `bIsDeleted`, `panMap` | Значение поля, признак удалённой записи и перестановка полей. |
| `pszDBFFile`, `pszFilename`, `pszAccess`, `pszCodePage`, `psHooks` | Файл, режим доступа, кодовая страница и callback файлового ввода-вывода. |

- [`geo\DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L5097)
- [`geo\DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L5198)
- [`geo\DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L5243)
- [`geo\DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L5213)
- [`geo\DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L5138)
- [`geo\DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L5335)
- [`geo\DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L5521)
- [`geo\DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L5555)
- [`geo\DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5567)
- [`geo\DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L4856)
- [`geo\DBFGetCodePage`](../../docs/core_catalog/bindings/geo.lm2#L5385)
- [`geo\DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L5390)
- [`geo\DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L5187)
- [`geo\DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L5153)
- [`geo\DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L4861)
- [`geo\DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L5395)
- [`geo\DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L4929)
- [`geo\DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L4916)
- [`geo\DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L4971)
- [`geo\DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L5532)
- [`geo\DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5544)
- [`geo\DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4934)
- [`geo\DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4939)
- [`geo\DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4944)
- [`geo\DBFReadLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4949)
- [`geo\DBFReadStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4954)
- [`geo\DBFReadTuple`](../../docs/core_catalog/bindings/geo.lm2#L4905)
- [`geo\DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L5176)
- [`geo\DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L5026)
- [`geo\DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L4894)
- [`geo\DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L5340)
- [`geo\DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L5071)
- [`geo\DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4999)
- [`geo\DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L5013)
- [`geo\DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4985)
- [`geo\DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L4959)
- [`geo\DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L5084)
- [`geo\DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L5122)

<a id="example-capi_cf7b23ed3f7790a9"></a>
#### Пример: `geo\DBFGetFieldCount`

Проверка DBF-таблицы со схемой ровно из двух полей.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\shapelib\prepared\DBFGetFieldCount(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `psDBF` | Живой `DBFHandle`, открытый только для чтения на изолированном наборе с полями `NAME` (символьное) и `VALUE` (числовое), без других полей. |

Условия примера:

- Дескриптор DBF должен оставаться открытым до завершения вызова; затем закройте его. Проверка не меняет файл.

В проверке примера ожидается: `2`.

[Пример на LMX](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx#L62)


<a id="family-geometry-files"></a>
### Файлы геометрии и пространственные деревья

| Аргументы | Назначение и использование |
| --- | --- |
| `hSHP`, `psObject`, `hTree`, `hSBN`, `hDiskTree` | Открытый SHP, геометрический объект и пространственный индекс. |
| `nVertices`, `padfX`, `padfY`, `padfZ` | Число вершин и массивы координат той же длины. |
| `nParts`, `panPartStart`, `panPartType` | Число частей геометрии, начальные индексы частей и их типы. |
| `nShapeType`, `nSHPType`, `iShape`, `nShapeId`, `panShapeId` | Тип геометрии и индексы читаемых/записываемых объектов. |
| `pszShapeFile`, `pszFilename`, `pszSBNFilename`, `pszAccess`, `psHooks` | Путь, режим доступа и callback файлового ввода-вывода. |

- [`geo\SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L5491)
- [`geo\SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L5496)
- [`geo\SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5360)
- [`geo\SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5589)
- [`geo\SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L5481)
- [`geo\SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L5370)
- [`geo\SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5350)
- [`geo\SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L5506)
- [`geo\SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L5282)
- [`geo\SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L5295)
- [`geo\SHPCreateObject`](../../docs/core_catalog/bindings/geo.lm2#L4829)
- [`geo\SHPCreateSimpleObject`](../../docs/core_catalog/bindings/geo.lm2#L4844)
- [`geo\SHPCreateTree`](../../docs/core_catalog/bindings/geo.lm2#L5057)
- [`geo\SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L5511)
- [`geo\SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L5419)
- [`geo\SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L5228)
- [`geo\SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L5600)
- [`geo\SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L5578)
- [`geo\SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L5612)
- [`geo\SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L5309)
- [`geo\SHPPartTypeName`](../../docs/core_catalog/bindings/geo.lm2#L4799)
- [`geo\SHPReadObject`](../../docs/core_catalog/bindings/geo.lm2#L4883)
- [`geo\SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L5617)
- [`geo\SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L5165)
- [`geo\SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L4872)
- [`geo\SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L5448)
- [`geo\SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L5424)
- [`geo\SHPTypeName`](../../docs/core_catalog/bindings/geo.lm2#L4809)
- [`geo\SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L5375)
- [`geo\SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L5110)
- [`geo\SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L5459)
- [`geo\SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L5471)


<a id="family-grid"></a>
### Ячейки географической сетки

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `h3`, `origin`, `start`, `end`, `destination`, `parent`, `child` | Индексы H3-ячеек для обращения к соседям, маршрутам и иерархии. |
| `res`, `parentRes`, `childRes` | Разрешение H3 0–15: у родителя меньше, у потомка больше. |
| `k` | Радиус поиска в шагах по сетке. |
| `h3Set`, `numHexes`, `compactedSet`, `numCompacted`, `children`, `out` | Входные/выходные наборы ячеек и их размеры; размер массива результата сначала получают соответствующим size-запросом. |
| `str`, `childPos` | Текстовый H3-индекс или порядковая позиция потомка в иерархии. |

- [`geo\areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L3267)
- [`geo\cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L2946)
- [`geo\cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L2934)
- [`geo\cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L2958)
- [`geo\cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L2970)
- [`geo\cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L3322)
- [`geo\cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L2982)
- [`geo\childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L2726)
- [`geo\compactCells`](../../docs/core_catalog/bindings/geo.lm2#L2921)
- [`geo\constructCell`](../../docs/core_catalog/bindings/geo.lm2#L2740)
- [`geo\describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L3401)
- [`geo\getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L3422)
- [`geo\getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L3155)
- [`geo\getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L2994)
- [`geo\getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L2788)
- [`geo\getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L2793)
- [`geo\getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L3369)
- [`geo\getResolution`](../../docs/core_catalog/bindings/geo.lm2#L3427)
- [`geo\gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L3006)
- [`geo\gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3011)
- [`geo\gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L2836)
- [`geo\gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L3296)
- [`geo\gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L3308)
- [`geo\gridRing`](../../docs/core_catalog/bindings/geo.lm2#L3016)
- [`geo\gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L3021)
- [`geo\h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L3240)
- [`geo\isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L3432)
- [`geo\isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L3437)
- [`geo\isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L3442)
- [`geo\isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L3447)
- [`geo\localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L3254)
- [`geo\maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L3160)
- [`geo\maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L2752)
- [`geo\maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L2757)
- [`geo\pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L3332)
- [`geo\res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L3337)
- [`geo\stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L3390)
- [`geo\uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L2822)
- [`geo\uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L2807)


<a id="family-navigation"></a>
### Навигационные сообщения NMEA

| Аргументы | Назначение и использование |
| --- | --- |
| `sentence`, `frame` | Исходное NMEA-предложение и структура для разобранных полей выбранного типа сообщения. |
| `strict` | Включает строгую проверку формата/контрольной суммы. |
| `date`, `time_`, `tm`, `ts` | Разобранные дата/время и место для стандартного календарного времени или timestamp. |
| `f`, `new_scale` | Число minmea в виде value/scale и новый масштаб для пересчёта. |
| `format`, `varargs`, `talker`, `id` | Шаблон разбора с выходными аргументами либо идентификаторы отправителя/вида сообщения. |

- [`geo\minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L4189) — Проверить корректность сообщения и контрольную сумму.
- [`geo\minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L4307) — Вычислить контрольную сумму исходного сообщения.
- [`geo\minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L4319) — Преобразовать дату и время GPS в UTC в календарное время UNIX.
- [`geo\minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L4331) — Преобразовать дату и время GPS в UTC во временную метку UNIX.
- [`geo\minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L4165) — Проверить допустимость символа в поле данных сообщения.
- [`geo\minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L4257)
- [`geo\minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L4262)
- [`geo\minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L4267)
- [`geo\minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L4272)
- [`geo\minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L4277)
- [`geo\minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L4282)
- [`geo\minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L4287)
- [`geo\minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L4292)
- [`geo\minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L4297)
- [`geo\minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L4206) — Изменить масштаб числа с фиксированной точкой.
- [`geo\minmea_scan`](../../docs/core_catalog/bindings/geo.lm2#L4219) — Разобрать сообщение NMEA по формату, подобному scanf.
- [`geo\minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L4230) — Получить идентификатор сообщения как строку.
- [`geo\minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L4194)
- [`geo\minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L4177)
- [`geo\minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L4246) — Преобразовать число с фиксированной точкой в число с плавающей точкой.

<a id="example-capi_5c12e8e371fabc52"></a>
#### Пример: `geo\minmea_tofloat`

Преобразование значения 25 с масштабом 10 в 2.5.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\minmea\prepared\minmea_tofloat(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `f` | Живой `minmea_float` с `value = 25` и `scale = 10`. |

В проверке примера ожидается: `2.5`.

[Пример на LMX](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx#L61)


[Все группы операторов](../operators.ru.md)
