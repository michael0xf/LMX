# Геометрия и координаты

Геометрия и координаты — библиотеки GeographicLib C, H3, minmea, rtree.c и Shapelib.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo`.

Выберите представление задачи: географические координаты, ячейки пространственной сетки, прямоугольники индекса или геометрию файла. H3 принимает углы в радианах; геодезические операции на эллипсоиде — в градусах, а расстояния задают в метрах.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| GeographicLib C | [Справка](../../docs/core_catalog/bindings/geospatial_geodesic.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L2404) | Прямая и обратная геодезические задачи на инициализированном эллипсоиде. |
| H3 | [Справка](../../docs/core_catalog/bindings/geospatial_h3.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L2979) | H3 индексирует положения на иерархической шестиугольной сетке. |
| minmea | [Справка](../../docs/core_catalog/bindings/geospatial_minmea.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L4602) | Разбор навигационных сообщений NMEA и преобразование полученных значений с фиксированной точкой в числа с плавающей точкой. |
| rtree.c | [Справка](../../docs/core_catalog/bindings/geospatial_rtree.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L5005) | Индексирование прямоугольников вдоль координатных осей и поиск их пересечений. |
| Shapelib | [Справка](../../docs/core_catalog/bindings/geospatial_shapelib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L5306) | Чтение и запись shapefile и их таблиц атрибутов DBF через явные дескрипторы. |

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

- [`geo\radsToDegs`](../../docs/core_catalog/bindings/geo.lm2#L7379)
- [`geo\degsToRads`](../../docs/core_catalog/bindings/geo.lm2#L7283)
- [`geo\cellToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L7273)
- [`geo\geod_direct`](../../docs/core_catalog/bindings/geo.lm2#L7292) — Решить прямую геодезическую задачу.
- [`geo\geod_directline`](../../docs/core_catalog/bindings/geo.lm2#L7293) — Инициализировать geod_geodesicline по прямой геодезической задаче.
- [`geo\geod_gendirect`](../../docs/core_catalog/bindings/geo.lm2#L7294) — Решить обобщённую прямую геодезическую задачу.
- [`geo\geod_gendirectline`](../../docs/core_catalog/bindings/geo.lm2#L7295) — Инициализировать geod_geodesicline по прямой геодезической задаче с расстоянием или длиной дуги.
- [`geo\geod_geninverse`](../../docs/core_catalog/bindings/geo.lm2#L7296) — Выполнить обобщённый обратный геодезический расчёт.
- [`geo\geod_genposition`](../../docs/core_catalog/bindings/geo.lm2#L7297) — Вычислить положение на геодезической линии в общем виде.
- [`geo\geod_gensetdistance`](../../docs/core_catalog/bindings/geo.lm2#L7298) — Задать положение точки 3 через расстояние или длину дуги.
- [`geo\geod_init`](../../docs/core_catalog/bindings/geo.lm2#L7299) — Инициализировать объект geod_geodesic.
- [`geo\geod_inverse`](../../docs/core_catalog/bindings/geo.lm2#L7300) — Решить обратную геодезическую задачу.
- [`geo\geod_inverseline`](../../docs/core_catalog/bindings/geo.lm2#L7301) — Инициализировать geod_geodesicline по обратной геодезической задаче.
- [`geo\geod_lineinit`](../../docs/core_catalog/bindings/geo.lm2#L7302) — Инициализировать объект geod_geodesicline.
- [`geo\geod_polygon_addedge`](../../docs/core_catalog/bindings/geo.lm2#L7303) — Добавить ребро в многоугольник или ломаную.
- [`geo\geod_polygon_addpoint`](../../docs/core_catalog/bindings/geo.lm2#L7304) — Добавить точку в многоугольник или ломаную.
- [`geo\geod_polygon_clear`](../../docs/core_catalog/bindings/geo.lm2#L7305) — Очистить многоугольник для построения нового.
- [`geo\geod_polygon_compute`](../../docs/core_catalog/bindings/geo.lm2#L7306)
- [`geo\geod_polygon_init`](../../docs/core_catalog/bindings/geo.lm2#L7307) — Инициализировать объект geod_polygon.
- [`geo\geod_polygon_testedge`](../../docs/core_catalog/bindings/geo.lm2#L7308)
- [`geo\geod_polygon_testpoint`](../../docs/core_catalog/bindings/geo.lm2#L7309)
- [`geo\geod_polygonarea`](../../docs/core_catalog/bindings/geo.lm2#L7310) — Вычислить площадь геодезического многоугольника.
- [`geo\geod_position`](../../docs/core_catalog/bindings/geo.lm2#L7311) — Вычислить положение на геодезической линии geod_geodesicline.
- [`geo\geod_setdistance`](../../docs/core_catalog/bindings/geo.lm2#L7312) — Задать положение точки 3 через расстояние.
- [`geo\latLngToCell`](../../docs/core_catalog/bindings/geo.lm2#L7347)
- [`geo\minmea_tocoord`](../../docs/core_catalog/bindings/geo.lm2#L7373) — Преобразовать исходную координату в десятичные градусы DD.DDD… с плавающей точкой.
- [`geo\vertexToLatLng`](../../docs/core_catalog/bindings/geo.lm2#L7399)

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

- [`geo\SHPTreeFindLikelyShapes`](../../docs/core_catalog/bindings/geo.lm2#L7257)
- [`geo\SHPSearchDiskTreeEx`](../../docs/core_catalog/bindings/geo.lm2#L7254)
- [`geo\SHPSearchDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7253)
- [`geo\SBNSearchDiskTreeInteger`](../../docs/core_catalog/bindings/geo.lm2#L7231)
- [`geo\SBNSearchDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7230)
- [`geo\rtree_search`](../../docs/core_catalog/bindings/geo.lm2#L7393) — Найти в R-дереве и обойти элементы, пересекающие указанный прямоугольник.
- [`geo\SHPCheckBoundsOverlap`](../../docs/core_catalog/bindings/geo.lm2#L7233)

<a id="purpose-shapes"></a>
## Фигуры и границы

Операции сетки работают с индексами ячеек и их границами; операции shapefile — с объектами геометрии и открытыми файлами. Созданный объект и открытый файл имеют отдельные операции освобождения.

| Аргументы | Назначение и использование |
| --- | --- |
| `h3`, `origin`, `destination`, `edge` | Индексы H3-ячеек либо направленного ребра между ними. |
| `polygon`, `geoPolygon`, `gp`, `res` | Многоугольник с координатами в радианах и разрешение H3 от 0 до 15. |
| `out`, `gb`, `originDestination`, `edges`, `size` | Места для результата: границы, пары ячеек, рёбра или число необходимых элементов. |
| `h3Set`, `numHexes` | Массив ячеек и число элементов при восстановлении границы набора. |

- [`geo\cellToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L7268)
- [`geo\cellsToDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L7278)
- [`geo\cellsToLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L7279)
- [`geo\destroyLinkedMultiPolygon`](../../docs/core_catalog/bindings/geo.lm2#L7285)
- [`geo\directedEdgeToBoundary`](../../docs/core_catalog/bindings/geo.lm2#L7286)
- [`geo\directedEdgeToCells`](../../docs/core_catalog/bindings/geo.lm2#L7287)
- [`geo\getDirectedEdgeDestination`](../../docs/core_catalog/bindings/geo.lm2#L7314)
- [`geo\getDirectedEdgeOrigin`](../../docs/core_catalog/bindings/geo.lm2#L7315)
- [`geo\greatCircleDistanceKm`](../../docs/core_catalog/bindings/geo.lm2#L7326)
- [`geo\greatCircleDistanceM`](../../docs/core_catalog/bindings/geo.lm2#L7327)
- [`geo\greatCircleDistanceRads`](../../docs/core_catalog/bindings/geo.lm2#L7328)
- [`geo\isValidDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L7344)
- [`geo\maxPolygonToCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L7352)
- [`geo\maxPolygonToCellsSizeExperimental`](../../docs/core_catalog/bindings/geo.lm2#L7353)
- [`geo\originToDirectedEdges`](../../docs/core_catalog/bindings/geo.lm2#L7375)
- [`geo\polygonToCells`](../../docs/core_catalog/bindings/geo.lm2#L7377)
- [`geo\polygonToCellsExperimental`](../../docs/core_catalog/bindings/geo.lm2#L7378)
- [`geo\reverseDirectedEdge`](../../docs/core_catalog/bindings/geo.lm2#L7381)
- [`geo\rtree_rect`](../../docs/core_catalog/bindings/geo.lm2#L7391) — Получить минимальный ограничивающий прямоугольник.

<a id="purpose-mesh"></a>
## Вершины ячеек сетки

| Аргументы | Назначение и использование |
| --- | --- |
| `origin`, `vertexNum` | Индекс ячейки H3 и локальный номер её вершины. |
| `vertex`, `edge`, `v1`, `v2` | Индекс вершины/ребра или номера вершин при переходе между представлениями. |
| `out`, `vertexes` | Место для индекса вершины или массива вершин ячейки. |

- [`geo\cellToVertex`](../../docs/core_catalog/bindings/geo.lm2#L7276)
- [`geo\cellToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L7277)
- [`geo\edgeToVertexes`](../../docs/core_catalog/bindings/geo.lm2#L7291)
- [`geo\isValidVertex`](../../docs/core_catalog/bindings/geo.lm2#L7346)

<a id="purpose-measures"></a>
## Расстояния, площади и ориентация

Площадь, длина и расстояние вычисляются в системе единиц выбранного представления. Для геодезических линий форма Земли задаётся параметрами эллипсоида.

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `h3`, `edge`, `origin` | Ячейка, ребро или начальная ячейка H3, для которых вычисляется характеристика. |
| `res` | Разрешение H3 0–15 для средней площади/длины. |
| `k` | Радиус окрестности в числе шагов по сетке, а не физических единицах. |
| `out`, `length`, `distance`, `distances` | Места для результата; суффикс Km/M/Rads определяет единицы, площади используют их квадрат, grid-distance — число шагов. |

- [`geo\getHexagonEdgeLengthAvgM`](../../docs/core_catalog/bindings/geo.lm2#L7319)
- [`geo\getHexagonEdgeLengthAvgKm`](../../docs/core_catalog/bindings/geo.lm2#L7318)
- [`geo\edgeLengthRads`](../../docs/core_catalog/bindings/geo.lm2#L7290)
- [`geo\edgeLengthM`](../../docs/core_catalog/bindings/geo.lm2#L7289)
- [`geo\edgeLengthKm`](../../docs/core_catalog/bindings/geo.lm2#L7288)
- [`geo\cellAreaKm2`](../../docs/core_catalog/bindings/geo.lm2#L7265)
- [`geo\cellAreaM2`](../../docs/core_catalog/bindings/geo.lm2#L7266)
- [`geo\cellAreaRads2`](../../docs/core_catalog/bindings/geo.lm2#L7267)
- [`geo\getHexagonAreaAvgKm2`](../../docs/core_catalog/bindings/geo.lm2#L7316)
- [`geo\getHexagonAreaAvgM2`](../../docs/core_catalog/bindings/geo.lm2#L7317)
- [`geo\gridDiskDistances`](../../docs/core_catalog/bindings/geo.lm2#L7330)
- [`geo\gridDiskDistancesSafe`](../../docs/core_catalog/bindings/geo.lm2#L7331)
- [`geo\gridDiskDistancesUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L7332)
- [`geo\gridDistance`](../../docs/core_catalog/bindings/geo.lm2#L7335)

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

- [`geo\rtree_clone`](../../docs/core_catalog/bindings/geo.lm2#L7382) — Клонировать R-дерево с отложенным копированием изменяемых узлов.
- [`geo\rtree_count`](../../docs/core_catalog/bindings/geo.lm2#L7383) — Получить число элементов R-дерева.
- [`geo\rtree_delete`](../../docs/core_catalog/bindings/geo.lm2#L7384) — Удалить элемент из R-дерева.
- [`geo\rtree_delete_with_comparator`](../../docs/core_catalog/bindings/geo.lm2#L7385) — Удалить элемент из R-дерева с использованием функции сравнения.
- [`geo\rtree_free`](../../docs/core_catalog/bindings/geo.lm2#L7386) — Освободить R-дерево.
- [`geo\rtree_insert`](../../docs/core_catalog/bindings/geo.lm2#L7387) — Вставить элемент в R-дерево.
- [`geo\rtree_new`](../../docs/core_catalog/bindings/geo.lm2#L7388) — Создать R-дерево.
- [`geo\rtree_new_with_allocator`](../../docs/core_catalog/bindings/geo.lm2#L7389)
- [`geo\rtree_opt_relaxed_atomics`](../../docs/core_catalog/bindings/geo.lm2#L7390)
- [`geo\rtree_scan`](../../docs/core_catalog/bindings/geo.lm2#L7392) — Обойти все элементы R-дерева.
- [`geo\rtree_set_item_callbacks`](../../docs/core_catalog/bindings/geo.lm2#L7394) — Задать callback копирования и освобождения элементов при вставке в R-дерево и удалении из него.
- [`geo\rtree_set_udata`](../../docs/core_catalog/bindings/geo.lm2#L7395) — Задать пользовательские данные R-дерева.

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

- [`geo\DBFWriteAttributeDirectly`](../../docs/core_catalog/bindings/geo.lm2#L7218)
- [`geo\DBFCloneEmpty`](../../docs/core_catalog/bindings/geo.lm2#L7191)
- [`geo\DBFAddField`](../../docs/core_catalog/bindings/geo.lm2#L7188)
- [`geo\DBFAddNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L7189)
- [`geo\DBFAlterFieldDefn`](../../docs/core_catalog/bindings/geo.lm2#L7190)
- [`geo\DBFClose`](../../docs/core_catalog/bindings/geo.lm2#L7192)
- [`geo\DBFCreate`](../../docs/core_catalog/bindings/geo.lm2#L7193)
- [`geo\DBFCreateEx`](../../docs/core_catalog/bindings/geo.lm2#L7194)
- [`geo\DBFCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L7195)
- [`geo\DBFDeleteField`](../../docs/core_catalog/bindings/geo.lm2#L7196)
- [`geo\DBFGetCodePage`](../../docs/core_catalog/bindings/geo.lm2#L7197)
- [`geo\DBFGetFieldCount`](../../docs/core_catalog/bindings/geo.lm2#L7198)
- [`geo\DBFGetFieldIndex`](../../docs/core_catalog/bindings/geo.lm2#L7199)
- [`geo\DBFGetFieldInfo`](../../docs/core_catalog/bindings/geo.lm2#L7200)
- [`geo\DBFGetNativeFieldType`](../../docs/core_catalog/bindings/geo.lm2#L7201)
- [`geo\DBFGetRecordCount`](../../docs/core_catalog/bindings/geo.lm2#L7202)
- [`geo\DBFIsAttributeNULL`](../../docs/core_catalog/bindings/geo.lm2#L7203)
- [`geo\DBFIsRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L7204)
- [`geo\DBFMarkRecordDeleted`](../../docs/core_catalog/bindings/geo.lm2#L7205)
- [`geo\DBFOpen`](../../docs/core_catalog/bindings/geo.lm2#L7206)
- [`geo\DBFOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L7207)
- [`geo\DBFReadDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7208)
- [`geo\DBFReadDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7209)
- [`geo\DBFReadIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7210)
- [`geo\DBFReadLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7211)
- [`geo\DBFReadStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7212)
- [`geo\DBFReadTuple`](../../docs/core_catalog/bindings/geo.lm2#L7213)
- [`geo\DBFReorderFields`](../../docs/core_catalog/bindings/geo.lm2#L7214)
- [`geo\DBFSetLastModifiedDate`](../../docs/core_catalog/bindings/geo.lm2#L7215)
- [`geo\DBFSetWriteEndOfFileChar`](../../docs/core_catalog/bindings/geo.lm2#L7216)
- [`geo\DBFUpdateHeader`](../../docs/core_catalog/bindings/geo.lm2#L7217)
- [`geo\DBFWriteDateAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7219)
- [`geo\DBFWriteDoubleAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7220)
- [`geo\DBFWriteIntegerAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7221)
- [`geo\DBFWriteLogicalAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7222)
- [`geo\DBFWriteNULLAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7223)
- [`geo\DBFWriteStringAttribute`](../../docs/core_catalog/bindings/geo.lm2#L7224)
- [`geo\DBFWriteTuple`](../../docs/core_catalog/bindings/geo.lm2#L7225)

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

- [`geo\SASetupDefaultHooks`](../../docs/core_catalog/bindings/geo.lm2#L7226)
- [`geo\SASetupUtf8Hooks`](../../docs/core_catalog/bindings/geo.lm2#L7227)
- [`geo\SBNCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7228)
- [`geo\SBNOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7229)
- [`geo\SBNSearchFreeIds`](../../docs/core_catalog/bindings/geo.lm2#L7232)
- [`geo\SHPClose`](../../docs/core_catalog/bindings/geo.lm2#L7234)
- [`geo\SHPCloseDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7235)
- [`geo\SHPComputeExtents`](../../docs/core_catalog/bindings/geo.lm2#L7236)
- [`geo\SHPCreate`](../../docs/core_catalog/bindings/geo.lm2#L7237)
- [`geo\SHPCreateLL`](../../docs/core_catalog/bindings/geo.lm2#L7238)
- [`geo\SHPCreateObject`](../../docs/core_catalog/bindings/geo.lm2#L7239)
- [`geo\SHPCreateSimpleObject`](../../docs/core_catalog/bindings/geo.lm2#L7240)
- [`geo\SHPCreateTree`](../../docs/core_catalog/bindings/geo.lm2#L7241)
- [`geo\SHPDestroyObject`](../../docs/core_catalog/bindings/geo.lm2#L7242)
- [`geo\SHPDestroyTree`](../../docs/core_catalog/bindings/geo.lm2#L7243)
- [`geo\SHPGetInfo`](../../docs/core_catalog/bindings/geo.lm2#L7244)
- [`geo\SHPOpen`](../../docs/core_catalog/bindings/geo.lm2#L7245)
- [`geo\SHPOpenDiskTree`](../../docs/core_catalog/bindings/geo.lm2#L7246)
- [`geo\SHPOpenLL`](../../docs/core_catalog/bindings/geo.lm2#L7247)
- [`geo\SHPOpenLLEx`](../../docs/core_catalog/bindings/geo.lm2#L7248)
- [`geo\SHPPartTypeName`](../../docs/core_catalog/bindings/geo.lm2#L7249)
- [`geo\SHPReadObject`](../../docs/core_catalog/bindings/geo.lm2#L7250)
- [`geo\SHPRestoreSHX`](../../docs/core_catalog/bindings/geo.lm2#L7251)
- [`geo\SHPRewindObject`](../../docs/core_catalog/bindings/geo.lm2#L7252)
- [`geo\SHPSetFastModeReadObject`](../../docs/core_catalog/bindings/geo.lm2#L7255)
- [`geo\SHPTreeAddShapeId`](../../docs/core_catalog/bindings/geo.lm2#L7256)
- [`geo\SHPTreeTrimExtraNodes`](../../docs/core_catalog/bindings/geo.lm2#L7258)
- [`geo\SHPTypeName`](../../docs/core_catalog/bindings/geo.lm2#L7259)
- [`geo\SHPWriteHeader`](../../docs/core_catalog/bindings/geo.lm2#L7260)
- [`geo\SHPWriteObject`](../../docs/core_catalog/bindings/geo.lm2#L7261)
- [`geo\SHPWriteTree`](../../docs/core_catalog/bindings/geo.lm2#L7262)
- [`geo\SHPWriteTreeLL`](../../docs/core_catalog/bindings/geo.lm2#L7263)


<a id="family-grid"></a>
### Ячейки географической сетки

| Аргументы | Назначение и использование |
| --- | --- |
| `h`, `h3`, `origin`, `start`, `end`, `destination`, `parent`, `child` | Индексы H3-ячеек для обращения к соседям, маршрутам и иерархии. |
| `res`, `parentRes`, `childRes` | Разрешение H3 0–15: у родителя меньше, у потомка больше. |
| `k` | Радиус поиска в шагах по сетке. |
| `h3Set`, `numHexes`, `compactedSet`, `numCompacted`, `children`, `out` | Входные/выходные наборы ячеек и их размеры; размер массива результата сначала получают соответствующим size-запросом. |
| `str`, `childPos` | Текстовый H3-индекс или порядковая позиция потомка в иерархии. |

- [`geo\areNeighborCells`](../../docs/core_catalog/bindings/geo.lm2#L7264)
- [`geo\cellToCenterChild`](../../docs/core_catalog/bindings/geo.lm2#L7269)
- [`geo\cellToChildPos`](../../docs/core_catalog/bindings/geo.lm2#L7270)
- [`geo\cellToChildren`](../../docs/core_catalog/bindings/geo.lm2#L7271)
- [`geo\cellToChildrenSize`](../../docs/core_catalog/bindings/geo.lm2#L7272)
- [`geo\cellToLocalIj`](../../docs/core_catalog/bindings/geo.lm2#L7274)
- [`geo\cellToParent`](../../docs/core_catalog/bindings/geo.lm2#L7275)
- [`geo\childPosToCell`](../../docs/core_catalog/bindings/geo.lm2#L7280)
- [`geo\compactCells`](../../docs/core_catalog/bindings/geo.lm2#L7281)
- [`geo\constructCell`](../../docs/core_catalog/bindings/geo.lm2#L7282)
- [`geo\describeH3Error`](../../docs/core_catalog/bindings/geo.lm2#L7284)
- [`geo\getBaseCellNumber`](../../docs/core_catalog/bindings/geo.lm2#L7313)
- [`geo\getIcosahedronFaces`](../../docs/core_catalog/bindings/geo.lm2#L7320)
- [`geo\getIndexDigit`](../../docs/core_catalog/bindings/geo.lm2#L7321)
- [`geo\getNumCells`](../../docs/core_catalog/bindings/geo.lm2#L7322)
- [`geo\getPentagons`](../../docs/core_catalog/bindings/geo.lm2#L7323)
- [`geo\getRes0Cells`](../../docs/core_catalog/bindings/geo.lm2#L7324)
- [`geo\getResolution`](../../docs/core_catalog/bindings/geo.lm2#L7325)
- [`geo\gridDisk`](../../docs/core_catalog/bindings/geo.lm2#L7329)
- [`geo\gridDiskUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L7333)
- [`geo\gridDisksUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L7334)
- [`geo\gridPathCells`](../../docs/core_catalog/bindings/geo.lm2#L7336)
- [`geo\gridPathCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L7337)
- [`geo\gridRing`](../../docs/core_catalog/bindings/geo.lm2#L7338)
- [`geo\gridRingUnsafe`](../../docs/core_catalog/bindings/geo.lm2#L7339)
- [`geo\h3ToString`](../../docs/core_catalog/bindings/geo.lm2#L7340)
- [`geo\isPentagon`](../../docs/core_catalog/bindings/geo.lm2#L7341)
- [`geo\isResClassIII`](../../docs/core_catalog/bindings/geo.lm2#L7342)
- [`geo\isValidCell`](../../docs/core_catalog/bindings/geo.lm2#L7343)
- [`geo\isValidIndex`](../../docs/core_catalog/bindings/geo.lm2#L7345)
- [`geo\localIjToCell`](../../docs/core_catalog/bindings/geo.lm2#L7348)
- [`geo\maxFaceCount`](../../docs/core_catalog/bindings/geo.lm2#L7349)
- [`geo\maxGridDiskSize`](../../docs/core_catalog/bindings/geo.lm2#L7350)
- [`geo\maxGridRingSize`](../../docs/core_catalog/bindings/geo.lm2#L7351)
- [`geo\pentagonCount`](../../docs/core_catalog/bindings/geo.lm2#L7376)
- [`geo\res0CellCount`](../../docs/core_catalog/bindings/geo.lm2#L7380)
- [`geo\stringToH3`](../../docs/core_catalog/bindings/geo.lm2#L7396)
- [`geo\uncompactCells`](../../docs/core_catalog/bindings/geo.lm2#L7397)
- [`geo\uncompactCellsSize`](../../docs/core_catalog/bindings/geo.lm2#L7398)


<a id="family-navigation"></a>
### Навигационные сообщения NMEA

| Аргументы | Назначение и использование |
| --- | --- |
| `sentence`, `frame` | Исходное NMEA-предложение и структура для разобранных полей выбранного типа сообщения. |
| `strict` | Включает строгую проверку формата/контрольной суммы. |
| `date`, `time_`, `tm`, `ts` | Разобранные дата/время и место для стандартного календарного времени или timestamp. |
| `f`, `new_scale` | Число minmea в виде value/scale и новый масштаб для пересчёта. |
| `format`, `varargs`, `talker`, `id` | Шаблон разбора с выходными аргументами либо идентификаторы отправителя/вида сообщения. |

- [`geo\minmea_check`](../../docs/core_catalog/bindings/geo.lm2#L7354) — Проверить корректность сообщения и контрольную сумму.
- [`geo\minmea_checksum`](../../docs/core_catalog/bindings/geo.lm2#L7355) — Вычислить контрольную сумму исходного сообщения.
- [`geo\minmea_getdatetime`](../../docs/core_catalog/bindings/geo.lm2#L7356) — Преобразовать дату и время GPS в UTC в календарное время UNIX.
- [`geo\minmea_gettime`](../../docs/core_catalog/bindings/geo.lm2#L7357) — Преобразовать дату и время GPS в UTC во временную метку UNIX.
- [`geo\minmea_isfield`](../../docs/core_catalog/bindings/geo.lm2#L7358) — Проверить допустимость символа в поле данных сообщения.
- [`geo\minmea_parse_gbs`](../../docs/core_catalog/bindings/geo.lm2#L7359)
- [`geo\minmea_parse_gga`](../../docs/core_catalog/bindings/geo.lm2#L7360)
- [`geo\minmea_parse_gll`](../../docs/core_catalog/bindings/geo.lm2#L7361)
- [`geo\minmea_parse_gsa`](../../docs/core_catalog/bindings/geo.lm2#L7362)
- [`geo\minmea_parse_gst`](../../docs/core_catalog/bindings/geo.lm2#L7363)
- [`geo\minmea_parse_gsv`](../../docs/core_catalog/bindings/geo.lm2#L7364)
- [`geo\minmea_parse_rmc`](../../docs/core_catalog/bindings/geo.lm2#L7365)
- [`geo\minmea_parse_vtg`](../../docs/core_catalog/bindings/geo.lm2#L7366)
- [`geo\minmea_parse_zda`](../../docs/core_catalog/bindings/geo.lm2#L7367)
- [`geo\minmea_rescale`](../../docs/core_catalog/bindings/geo.lm2#L7368) — Изменить масштаб числа с фиксированной точкой.
- [`geo\minmea_scan`](../../docs/core_catalog/bindings/geo.lm2#L7369) — Разобрать сообщение NMEA по формату, подобному scanf.
- [`geo\minmea_sentence`](../../docs/core_catalog/bindings/geo.lm2#L7370) — Получить идентификатор сообщения как строку.
- [`geo\minmea_sentence_id`](../../docs/core_catalog/bindings/geo.lm2#L7371)
- [`geo\minmea_talker_id`](../../docs/core_catalog/bindings/geo.lm2#L7372)
- [`geo\minmea_tofloat`](../../docs/core_catalog/bindings/geo.lm2#L7374) — Преобразовать число с фиксированной точкой в число с плавающей точкой.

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
