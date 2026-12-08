# geospatial:h3 — справка по методам

Закреплённая версия исходников: `4.6.0`. Лицензия: Apache-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_f066040a58337ee6"></a>
## `areNeighborCells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `destination` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@int` | Принимает признак общего ребра у двух ячеек. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error areNeighborCells ( H3Index origin , H3Index destination , int * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`areNeighborCells`](../geo.lm2#L2867):**

```lm2
geo\h3\areNeighborCells(input_origin input_destination input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [directedEdge.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-38)

Источник: [h3api.h.in:699](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L699)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: areNeighborCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L699)


<a id="method-capi_3e51d32ced145ca7"></a>
## `cellAreaKm2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@double` | Принимает площадь ячейки в квадратных километрах. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellAreaKm2 ( H3Index h , double * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellAreaKm2`](../geo.lm2#L3252):**

```lm2
geo\h3\cellAreaKm2(input_h input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [area.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=ru#line-210)

Источник: [h3api.h.in:405](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L405)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellAreaKm2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L405)


<a id="method-capi_333076c0a581afb8"></a>
## `cellAreaM2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@double` | Принимает площадь ячейки в квадратных метрах. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellAreaM2 ( H3Index h , double * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellAreaM2`](../geo.lm2#L3258):**

```lm2
geo\h3\cellAreaM2(input_h input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [area.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=ru#line-225)

Источник: [h3api.h.in:408](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L408)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellAreaM2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L408)


<a id="method-capi_2103ceac69c8bbee"></a>
## `cellAreaRads2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@double` | Принимает площадь ячейки в стерадианах (квадратных радианах). † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellAreaRads2 ( H3Index h , double * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellAreaRads2`](../geo.lm2#L3264):**

```lm2
geo\h3\cellAreaRads2(input_h input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [area.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Farea.c&lang=ru#line-120)

Источник: [h3api.h.in:401](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L401)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellAreaRads2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L401)


<a id="method-capi_8a2a8688257b6f2e"></a>
## `cellToBoundary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h3` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `gp` | `@CellBoundary` | Выходная граница с числом вершин и географическими координатами в радианах. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellToBoundary ( H3Index h3 , CellBoundary * gp )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
}
printf("The index is: %" PRIx64 "\n", indexed);

// Get the vertices of the H3 index.
CellBoundary boundary;
if (cellToBoundary(indexed, &boundary) != E_SUCCESS) {
    printf("Failed\n");
    return 1;
}
// Indexes can have different number of vertices under some cases,
// which is why boundary.numVerts is needed.
for (int v = 0; v < boundary.numVerts; v++) {
    printf("Boundary vertex #%d: %lf, %lf\n", v,
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`cellToBoundary`](../geo.lm2#L3093):**

```lm2
geo\h3\cellToBoundary(input_h3 input_gp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1211)

Источник: [h3api.h.in:251](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L251) · [index.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L40)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToBoundary](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L251)


<a id="method-capi_24d3ff62be974c3b"></a>
## `cellToCenterChild`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `childRes` | `int` | Разрешение требуемых дочерних ячеек от 0 до 15. † |
| `child` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellToCenterChild ( H3Index h , int childRes , H3Index * child )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellToCenterChild`](../geo.lm2#L2924):**

```lm2
geo\h3\cellToCenterChild(input_h input_childRes input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-536)

Источник: [h3api.h.in:616](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L616)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToCenterChild](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L616)


<a id="method-capi_af917a3d95a1071f"></a>
## `cellToChildPos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `child` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `parentRes` | `int` | Разрешение предковой ячейки, используемой операцией иерархии. † |
| `out` | `@int64_t` | Принимает позицию ячейки в упорядоченных потомках выбранного предка. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellToChildPos ( H3Index child , int parentRes , int64_t * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellToChildPos`](../geo.lm2#L3057):**

```lm2
geo\h3\cellToChildPos(input_child input_parentRes input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:1387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1387)

Источник: [h3api.h.in:626](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L626)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToChildPos](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L626)


<a id="method-capi_ce305b84260d8c92"></a>
## `cellToChildren`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `childRes` | `int` | Разрешение требуемых дочерних ячеек от 0 до 15. † |
| `children` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellToChildren ( H3Index h , int childRes , H3Index * children )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellToChildren`](../geo.lm2#L2937):**

```lm2
geo\h3\cellToChildren(input_h input_childRes input_children)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-499)

Источник: [h3api.h.in:606](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L606)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToChildren](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L606)


<a id="method-capi_35d29cbc456ab3eb"></a>
## `cellToChildrenSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `childRes` | `int` | Разрешение требуемых дочерних ячеек от 0 до 15. † |
| `out` | `@int64_t` | Принимает число потомков на требуемом разрешении. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellToChildrenSize ( H3Index h , int childRes , int64_t * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellToChildrenSize`](../geo.lm2#L3070):**

```lm2
geo\h3\cellToChildrenSize(input_h input_childRes input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-460)

Источник: [h3api.h.in:602](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L602)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToChildrenSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L602)


<a id="method-capi_a55975fb79c71cfe"></a>
## `cellToLatLng`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h3` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `g` | `@LatLng` | Географические координаты широты и долготы. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellToLatLng ( H3Index h3 , LatLng * g )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
               radsToDegs(boundary.verts[v].lng));
    }

    // Get the center coordinates.
    LatLng center;
    if (cellToLatLng(indexed, &center) != E_SUCCESS) {
        printf("Failed\n");
        return 1;
    }
    printf("Center coordinates: %lf, %lf\n", radsToDegs(center.lat),
           radsToDegs(center.lng));
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`cellToLatLng`](../geo.lm2#L3176):**

```lm2
geo\h3\cellToLatLng(input_h3 input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1195)

Источник: [h3api.h.in:243](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L243) · [index.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L54)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToLatLng](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L243)


<a id="method-capi_44dcf5cef7bc75fa"></a>
## `cellToLocalIj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `h3` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `mode` | `uint32_t` | Режим преобразования координат, который в текущем API должен быть нулевым. † |
| `out` | `@CoordIJ` | Принимает локальные целочисленные координаты сетки I/J относительно исходной ячейки. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellToLocalIj ( H3Index origin , H3Index h3 , uint32_t mode , CoordIJ * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellToLocalIj`](../geo.lm2#L2910):**

```lm2
geo\h3\cellToLocalIj(input_origin input_h3 input_mode input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [localij.c:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-536)

Источник: [h3api.h.in:853](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L853)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToLocalIj](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L853)


<a id="method-capi_bd4a8e78ad46336b"></a>
## `cellToParent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `parentRes` | `int` | Разрешение предковой ячейки, используемой операцией иерархии. † |
| `parent` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellToParent ( H3Index h , int parentRes , H3Index * parent )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellToParent`](../geo.lm2#L2950):**

```lm2
geo\h3\cellToParent(input_h input_parentRes input_parent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-416)

Источник: [h3api.h.in:592](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L592)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToParent](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L592)


<a id="method-capi_3afc2e979db3e655"></a>
## `cellToVertex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `vertexNum` | `int` | Номер угла границы ячейки, начиная с нуля. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellToVertex ( H3Index origin , int vertexNum , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellToVertex`](../geo.lm2#L2997):**

```lm2
geo\h3\cellToVertex(input_origin input_vertexNum input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vertex.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-213)

Источник: [h3api.h.in:788](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L788)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToVertex](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L788)


<a id="method-capi_64e6a615579121e0"></a>
## `cellToVertexes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `vertexes` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellToVertexes ( H3Index origin , H3Index * vertexes )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellToVertexes`](../geo.lm2#L3150):**

```lm2
geo\h3\cellToVertexes(input_origin input_vertexes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vertex.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-301)

Источник: [h3api.h.in:797](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellToVertexes](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L797)


<a id="method-capi_bba38623cb312db4"></a>
## `cellsToDirectedEdge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `destination` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellsToDirectedEdge ( H3Index origin , H3Index destination , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
int main(int argc, char *argv[]) {
    H3Index origin = 0x8a2a1072b59ffffL;
    H3Index destination = 0x8a2a1072b597fffL;  // north of the origin

    H3Index edge;
    cellsToDirectedEdge(origin, destination, &edge);
    printf("The edge is %" PRIx64 "\n", edge);

    CellBoundary boundary;
    directedEdgeToBoundary(edge, &boundary);
    for (int v = 0; v < boundary.numVerts; v++) {
        printf("Edge vertex #%d: %lf, %lf\n", v,
               radsToDegs(boundary.verts[v].lat),
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`cellsToDirectedEdge`](../geo.lm2#L2840):**

```lm2
geo\h3\cellsToDirectedEdge(input_origin input_destination input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [directedEdge.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-132)

Источник: [h3api.h.in:709](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L709) · [edge.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L30)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellsToDirectedEdge](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L709)


<a id="method-capi_753a9c285912854e"></a>
## `cellsToLinkedMultiPolygon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h3Set` | `@const_H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `numHexes` | `const_int` | Число входных индексов ячеек H3. † |
| `out` | `@LinkedGeoPolygon` | Выходная связная структура многоугольников для внешних контуров и отверстий. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error cellsToLinkedMultiPolygon ( const H3Index * h3Set , const int numHexes , LinkedGeoPolygon * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`cellsToLinkedMultiPolygon`](../geo.lm2#L3526):**

```lm2
geo\h3\cellsToLinkedMultiPolygon(input_h3Set input_numHexes input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-1193)

Источник: [h3api.h.in:343](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L343)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: cellsToLinkedMultiPolygon](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L343)


<a id="method-capi_dfe68878f3b85f2b"></a>
## `childPosToCell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `childPos` | `int64_t` | Позиция в порядке потомков, определяющая дочернюю ячейку требуемого разрешения. † |
| `parent` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `childRes` | `int` | Разрешение требуемых дочерних ячеек от 0 до 15. † |
| `child` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error childPosToCell ( int64_t childPos , H3Index parent , int childRes , H3Index * child )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`childPosToCell`](../geo.lm2#L3310):**

```lm2
geo\h3\childPosToCell(input_childPos input_parent input_childRes input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1467)

Источник: [h3api.h.in:636](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L636)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: childPosToCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L636)


<a id="method-capi_f6eeb618b6eec915"></a>
## `compactCells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h3Set` | `@const_H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `compactedSet` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `numHexes` | `const_int64_t` | Число входных индексов ячеек H3. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error compactCells ( const H3Index * h3Set , H3Index * compactedSet , const int64_t numHexes )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
    0x8a2a1070c96ffffL, 0x8a2a1072b4b7fffL, 0x8a2a1072b4a7fffL};
int inputSize = sizeof(input) / sizeof(H3Index);
printf("Starting with %d indexes.\n", inputSize);

H3Index *compacted = calloc(inputSize, sizeof(H3Index));
H3Error err = compactCells(input, compacted, inputSize);
// An error case can occur on e.g. duplicate input.
assert(err == E_SUCCESS);

int compactedCount = 0;
printf("Compacted:\n");
for (int i = 0; i < inputSize; i++) {
    if (compacted[i] != 0) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`compactCells`](../geo.lm2#L3540):**

```lm2
geo\h3\compactCells(input_h3Set input_compactedSet input_numHexes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-556)

Источник: [h3api.h.in:645](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L645) · [compactCells.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L38)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: compactCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L645)


<a id="method-capi_266e7c3c6efa36af"></a>
## `constructCell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `baseCellNumber` | `int` | Номер базовой ячейки, выбирающий корень иерархии индекса. † |
| `digits` | `const_int_ptr` | Цифры направлений дочерних ячеек по уровням разрешения, образующие индекс ячейки. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error constructCell ( int res , int baseCellNumber , const int * digits , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`constructCell`](../geo.lm2#L3326):**

```lm2
geo\h3\constructCell(input_res input_baseCellNumber input_digits input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-135)

Источник: [h3api.h.in:545](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L545)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: constructCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L545)


<a id="method-capi_3932e2695b69a859"></a>
## `degsToRads`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `degrees` | `double` | Угол в градусах для преобразования в радианы. † |

**Тип результата LMX:** `double`.

```c
double degsToRads ( double degrees )
```

**Нативный результат:** `double`.

**Фрагмент исходного примера:**

```c
#include <stdio.h>

int main(int argc, char *argv[]) {
    // Get the H3 index of some location and print it.
    LatLng location;
    location.lat = degsToRads(40.689167);
    location.lng = degsToRads(-74.044444);
    int resolution = 10;
    H3Index indexed;
    if (latLngToCell(&location, resolution, &indexed) != E_SUCCESS) {
        printf("Failed\n");
        return 1;
    }
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`degsToRads`](../geo.lm2#L2817):**

```lm2
geo\h3\degsToRads(input_degrees)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-101)

Источник: [h3api.h.in:356](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L356) · [index.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L28)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: degsToRads](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L356)


<a id="method-capi_0a6b17b8e1d27366"></a>
## `describeH3Error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `H3Error` | Код ошибки H3, для которого запрашивается поясняющий текст. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * describeH3Error ( H3Error err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`describeH3Error`](../geo.lm2#L2684):**

```lm2
geo\h3\describeH3Error(input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-74)

Источник: [h3api.h.in:121](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L121)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: describeH3Error](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L121)


<a id="method-capi_9ee9eb243831f7d9"></a>
## `destroyLinkedMultiPolygon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `polygon` | `@LinkedGeoPolygon` | Связная структура географических многоугольников, выделенные контуры и вершины которой освобождаются. † |

```c
void destroyLinkedMultiPolygon ( LinkedGeoPolygon * polygon )
```

**Нативный результат:** `void`.

**Форма вызова [`destroyLinkedMultiPolygon`](../geo.lm2#L3587):**

```lm2
geo\h3\destroyLinkedMultiPolygon(input_polygon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [linkedGeo.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlinkedGeo.c&lang=ru#line-112)

Источник: [h3api.h.in:348](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L348)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: destroyLinkedMultiPolygon](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L348)


<a id="method-capi_39b7c8592f8646ad"></a>
## `directedEdgeToBoundary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `edge` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `gb` | `@CellBoundary` | Выходная граница с числом вершин и географическими координатами в радианах. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error directedEdgeToBoundary ( H3Index edge , CellBoundary * gb )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
H3Index edge;
cellsToDirectedEdge(origin, destination, &edge);
printf("The edge is %" PRIx64 "\n", edge);

CellBoundary boundary;
directedEdgeToBoundary(edge, &boundary);
for (int v = 0; v < boundary.numVerts; v++) {
    printf("Edge vertex #%d: %lf, %lf\n", v,
           radsToDegs(boundary.verts[v].lat),
           radsToDegs(boundary.verts[v].lng));
}
// Output:
// The edge is 16a2a1072b59ffff
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`directedEdgeToBoundary`](../geo.lm2#L3082):**

```lm2
geo\h3\directedEdgeToBoundary(input_edge input_gb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [directedEdge.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-258)

Источник: [h3api.h.in:770](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L770) · [edge.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L34)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: directedEdgeToBoundary](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L770)


<a id="method-capi_221d20f1c61f282c"></a>
## `directedEdgeToCells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `edge` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `originDestination` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error directedEdgeToCells ( H3Index edge , H3Index * originDestination )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`directedEdgeToCells`](../geo.lm2#L3105):**

```lm2
geo\h3\directedEdgeToCells(input_edge input_originDestination)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [directedEdge.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-214)

Источник: [h3api.h.in:750](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L750)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: directedEdgeToCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L750)


<a id="method-capi_125de1f9af5be43f"></a>
## `edgeLengthKm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `edge` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `length` | `@double` | Принимает длину направленного ребра в километрах. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error edgeLengthKm ( H3Index edge , double * length )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`edgeLengthKm`](../geo.lm2#L3229):**

```lm2
geo\h3\edgeLengthKm(input_edge input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-318)

Источник: [h3api.h.in:430](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L430)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: edgeLengthKm](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L430)


<a id="method-capi_54ac056232976556"></a>
## `edgeLengthM`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `edge` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `length` | `@double` | Принимает длину направленного ребра в метрах. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error edgeLengthM ( H3Index edge , double * length )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`edgeLengthM`](../geo.lm2#L3235):**

```lm2
geo\h3\edgeLengthM(input_edge input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-331)

Источник: [h3api.h.in:433](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L433)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: edgeLengthM](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L433)


<a id="method-capi_7a345aaa22f0f387"></a>
## `edgeLengthRads`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `edge` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `length` | `@double` | Принимает угловую длину направленного ребра в радианах. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error edgeLengthRads ( H3Index edge , double * length )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`edgeLengthRads`](../geo.lm2#L3241):**

```lm2
geo\h3\edgeLengthRads(input_edge input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-294)

Источник: [h3api.h.in:427](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L427)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: edgeLengthRads](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L427)


<a id="method-capi_72b0185b62bb82c8"></a>
## `edgeToVertexes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `edge` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `v1` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `v2` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error edgeToVertexes ( H3Index edge , H3Index * v1 , H3Index * v2 )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`edgeToVertexes`](../geo.lm2#L3164):**

```lm2
geo\h3\edgeToVertexes(input_edge input_v1 input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vertex.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-327)

Источник: [h3api.h.in:806](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L806)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: edgeToVertexes](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L806)


<a id="method-capi_31873a8f9b583c71"></a>
## `getBaseCellNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `int`.

```c
int getBaseCellNumber ( H3Index h )
```

**Нативный результат:** `int`.

**Форма вызова [`getBaseCellNumber`](../geo.lm2#L2713):**

```lm2
geo\h3\getBaseCellNumber(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-98)

Источник: [h3api.h.in:524](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L524)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getBaseCellNumber](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L524)


<a id="method-capi_50729cf5a7c770b4"></a>
## `getDirectedEdgeDestination`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `edge` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getDirectedEdgeDestination ( H3Index edge , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getDirectedEdgeDestination`](../geo.lm2#L3116):**

```lm2
geo\h3\getDirectedEdgeDestination(input_edge input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [directedEdge.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-172)

Источник: [h3api.h.in:739](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L739)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getDirectedEdgeDestination](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L739)


<a id="method-capi_b0cec00ece02e716"></a>
## `getDirectedEdgeOrigin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `edge` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getDirectedEdgeOrigin ( H3Index edge , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getDirectedEdgeOrigin`](../geo.lm2#L3122):**

```lm2
geo\h3\getDirectedEdgeOrigin(input_edge input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [directedEdge.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-156)

Источник: [h3api.h.in:729](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L729)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getDirectedEdgeOrigin](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L729)


<a id="method-capi_8ab747714572200e"></a>
## `getHexagonAreaAvgKm2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `out` | `@double` | Место для результата операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getHexagonAreaAvgKm2 ( int res , double * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getHexagonAreaAvgKm2`](../geo.lm2#L3350):**

```lm2
geo\h3\getHexagonAreaAvgKm2(input_res input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-223)

Источник: [h3api.h.in:390](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L390)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getHexagonAreaAvgKm2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L390)


<a id="method-capi_89ee8c7c1488fff2"></a>
## `getHexagonAreaAvgM2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `out` | `@double` | Место для результата операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getHexagonAreaAvgM2 ( int res , double * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getHexagonAreaAvgM2`](../geo.lm2#L3356):**

```lm2
geo\h3\getHexagonAreaAvgM2(input_res input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-238)

Источник: [h3api.h.in:393](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L393)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getHexagonAreaAvgM2](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L393)


<a id="method-capi_0ef3b135ec9247be"></a>
## `getHexagonEdgeLengthAvgKm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `out` | `@double` | Место для результата операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getHexagonEdgeLengthAvgKm ( int res , double * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getHexagonEdgeLengthAvgKm`](../geo.lm2#L3362):**

```lm2
geo\h3\getHexagonEdgeLengthAvgKm(input_res input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-253)

Источник: [h3api.h.in:416](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L416)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getHexagonEdgeLengthAvgKm](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L416)


<a id="method-capi_aea13d36c02cf902"></a>
## `getHexagonEdgeLengthAvgM`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `out` | `@double` | Место для результата операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getHexagonEdgeLengthAvgM ( int res , double * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getHexagonEdgeLengthAvgM`](../geo.lm2#L3368):**

```lm2
geo\h3\getHexagonEdgeLengthAvgM(input_res input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-266)

Источник: [h3api.h.in:419](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L419)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getHexagonEdgeLengthAvgM](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L419)


<a id="method-capi_60cd446ca5aea357"></a>
## `getIcosahedronFaces`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h3` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@int` | Место для результата операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getIcosahedronFaces ( H3Index h3 , int * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getIcosahedronFaces`](../geo.lm2#L3276):**

```lm2
geo\h3\getIcosahedronFaces(input_h3 input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1249)

Источник: [h3api.h.in:691](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L691)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getIcosahedronFaces](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L691)


<a id="method-capi_51284a83e2fcf941"></a>
## `getIndexDigit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `res` | `int` | Разрешение иерархии, для которого запрашивается цифра направления потомка. † |
| `out` | `@int` | Место для результата операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getIndexDigit ( H3Index h , int res , int * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getIndexDigit`](../geo.lm2#L3043):**

```lm2
geo\h3\getIndexDigit(input_h input_res input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-116)

Источник: [h3api.h.in:535](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L535)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getIndexDigit](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L535)


<a id="method-capi_956c9057ed34f8f3"></a>
## `getNumCells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `out` | `@int64_t` | Место для результата операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getNumCells ( int res , int64_t * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getNumCells`](../geo.lm2#L3397):**

```lm2
geo\h3\getNumCells(input_res input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-279)

Источник: [h3api.h.in:482](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L482)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getNumCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L482)


<a id="method-capi_4c8b23956a5abace"></a>
## `getPentagons`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getPentagons ( int res , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getPentagons`](../geo.lm2#L3338):**

```lm2
geo\h3\getPentagons(input_res input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1337)

Источник: [h3api.h.in:504](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L504)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getPentagons](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L504)


<a id="method-capi_4f07fc1f9ab79720"></a>
## `getRes0Cells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error getRes0Cells ( H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`getRes0Cells`](../geo.lm2#L3578):**

```lm2
geo\h3\getRes0Cells(input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [baseCells.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=ru#line-931)

Источник: [h3api.h.in:493](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L493)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getRes0Cells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L493)


<a id="method-capi_8e6b9f63e55b313d"></a>
## `getResolution`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `int`.

```c
int getResolution ( H3Index h )
```

**Нативный результат:** `int`.

**Форма вызова [`getResolution`](../geo.lm2#L2718):**

```lm2
geo\h3\getResolution(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-87)

Источник: [h3api.h.in:513](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L513)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: getResolution](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L513)


<a id="method-capi_76877a60f679d8ff"></a>
## `greatCircleDistanceKm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_LatLng` | Географические координаты широты и долготы. † |
| `b` | `@const_LatLng` | Географические координаты широты и долготы. † |

**Тип результата LMX:** `double`.

```c
double greatCircleDistanceKm ( const LatLng * a , const LatLng * b )
```

**Нативный результат:** `double`.

**Форма вызова [`greatCircleDistanceKm`](../geo.lm2#L3599):**

```lm2
geo\h3\greatCircleDistanceKm(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-199)

Источник: [h3api.h.in:377](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L377)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: greatCircleDistanceKm](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L377)


<a id="method-capi_23d24954330c976f"></a>
## `greatCircleDistanceM`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_LatLng` | Географические координаты широты и долготы. † |
| `b` | `@const_LatLng` | Географические координаты широты и долготы. † |

**Тип результата LMX:** `double`.

```c
double greatCircleDistanceM ( const LatLng * a , const LatLng * b )
```

**Нативный результат:** `double`.

**Форма вызова [`greatCircleDistanceM`](../geo.lm2#L3605):**

```lm2
geo\h3\greatCircleDistanceM(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-211)

Источник: [h3api.h.in:381](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L381)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: greatCircleDistanceM](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L381)


<a id="method-capi_bee0d31ea285f2ba"></a>
## `greatCircleDistanceRads`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_LatLng` | Географические координаты широты и долготы. † |
| `b` | `@const_LatLng` | Географические координаты широты и долготы. † |

**Тип результата LMX:** `double`.

```c
double greatCircleDistanceRads ( const LatLng * a , const LatLng * b )
```

**Нативный результат:** `double`.

**Форма вызова [`greatCircleDistanceRads`](../geo.lm2#L3611):**

```lm2
geo\h3\greatCircleDistanceRads(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-171)

Источник: [h3api.h.in:372](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L372)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: greatCircleDistanceRads](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L372)


<a id="method-capi_fc3c954075692378"></a>
## `gridDisk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `k` | `int` | Радиус сетки, измеренный переходами между ячейками от исходной ячейки. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridDisk ( H3Index origin , int k , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
int k = 2;

int64_t maxNeighboring;
maxGridDiskSize(k, &maxNeighboring);
H3Index *neighboring = calloc(maxNeighboring, sizeof(H3Index));
gridDisk(indexed, k, neighboring);

printf("Neighbors:\n");
for (int i = 0; i < maxNeighboring; i++) {
    // Some indexes may be 0 to indicate fewer than the maximum
    // number of indexes.
    if (neighboring[i] != 0) {
        printf("%" PRIx64 "\n", neighboring[i]);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`gridDisk`](../geo.lm2#L2963):**

```lm2
geo\h3\gridDisk(input_origin input_k input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-201)

Источник: [h3api.h.in:281](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L281) · [neighbors.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/neighbors.c#L33)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDisk](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L281)


<a id="method-capi_df231f6cd707e666"></a>
## `gridDiskDistances`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `k` | `int` | Радиус сетки, измеренный переходами между ячейками от исходной ячейки. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `distances` | `@int` | Выходной массив расстояний в переходах, соответствующих возвращённым индексам ячеек. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridDiskDistances ( H3Index origin , int k , H3Index * out , int * distances )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`gridDiskDistances`](../geo.lm2#L3013):**

```lm2
geo\h3\gridDiskDistances(input_origin input_k input_out input_distances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-222)

Источник: [h3api.h.in:290](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L290)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDiskDistances](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L290)


<a id="method-capi_b1ac80c3058d483a"></a>
## `gridDiskDistancesSafe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `k` | `int` | Радиус сетки, измеренный переходами между ячейками от исходной ячейки. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `distances` | `@int` | Выходной массив расстояний в переходах, соответствующих возвращённым индексам ячеек. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridDiskDistancesSafe ( H3Index origin , int k , H3Index * out , int * distances )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`gridDiskDistancesSafe`](../geo.lm2#L3021):**

```lm2
geo\h3\gridDiskDistancesSafe(input_origin input_k input_out input_distances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-328)

Источник: [h3api.h.in:273](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L273)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDiskDistancesSafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L273)


<a id="method-capi_2f19d7530c33aa03"></a>
## `gridDiskDistancesUnsafe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `k` | `int` | Радиус сетки, измеренный переходами между ячейками от исходной ячейки. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `distances` | `@int` | Выходной массив расстояний в переходах, соответствующих возвращённым индексам ячеек. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridDiskDistancesUnsafe ( H3Index origin , int k , H3Index * out , int * distances )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`gridDiskDistancesUnsafe`](../geo.lm2#L3029):**

```lm2
geo\h3\gridDiskDistancesUnsafe(input_origin input_k input_out input_distances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-671)

Источник: [h3api.h.in:267](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L267)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDiskDistancesUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L267)


<a id="method-capi_f739fc4c8ebe7ee0"></a>
## `gridDiskUnsafe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `k` | `int` | Радиус сетки, измеренный переходами между ячейками от исходной ячейки. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridDiskUnsafe ( H3Index origin , int k , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`gridDiskUnsafe`](../geo.lm2#L2970):**

```lm2
geo\h3\gridDiskUnsafe(input_origin input_k input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-649)

Источник: [h3api.h.in:262](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L262)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDiskUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L262)


<a id="method-capi_575e3033f7fd3a21"></a>
## `gridDisksUnsafe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h3Set` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `length` | `int` | Число исходных ячеек, для которых строятся диски сетки. † |
| `k` | `int` | Радиус сетки, измеренный переходами между ячейками от исходной ячейки. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridDisksUnsafe ( H3Index * h3Set , int length , int k , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`gridDisksUnsafe`](../geo.lm2#L3413):**

```lm2
geo\h3\gridDisksUnsafe(input_h3Set input_length input_k input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-767)

Источник: [h3api.h.in:277](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L277)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDisksUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L277)


<a id="method-capi_5baf05c450c4bb59"></a>
## `gridDistance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `h3` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `distance` | `@int64_t` | Принимает кратчайшее расстояние между ячейками в переходах сетки. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridDistance ( H3Index origin , H3Index h3 , int64_t * distance )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
LatLng geoHQ2 = {0};
cellToLatLng(h3HQ1, &geoHQ1);
cellToLatLng(h3HQ2, &geoHQ2);

int64_t distance = 0;
assert(gridDistance(h3HQ1, h3HQ2, &distance) == E_SUCCESS);

printf(
    "origin: (%lf, %lf)\n"
    "destination: (%lf, %lf)\n"
    "grid distance: %" PRId64
    "\n"
    "distance in km: %lfkm\n",
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`gridDistance`](../geo.lm2#L2881):**

```lm2
geo\h3\gridDistance(input_origin input_h3 input_distance)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [localij.c:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-597)

Источник: [h3api.h.in:831](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L831) · [distance.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/distance.c#L65)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridDistance](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L831)


<a id="method-capi_dd0aafced9f18e7d"></a>
## `gridPathCells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `end` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridPathCells ( H3Index start , H3Index end , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`gridPathCells`](../geo.lm2#L2853):**

```lm2
geo\h3\gridPathCells(input_start input_end input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [localij.c:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-768)

Источник: [h3api.h.in:844](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L844)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridPathCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L844)


<a id="method-capi_2c4d276507f722f1"></a>
## `gridPathCellsSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `end` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `size` | `@int64_t` | Принимает число ячеек, необходимое для хранения пути по сетке. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridPathCellsSize ( H3Index start , H3Index end , int64_t * size )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`gridPathCellsSize`](../geo.lm2#L2894):**

```lm2
geo\h3\gridPathCellsSize(input_start input_end input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [localij.c:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-624)

Источник: [h3api.h.in:840](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L840)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridPathCellsSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L840)


<a id="method-capi_432ac1b89b76b0b2"></a>
## `gridRing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `k` | `int` | Радиус сетки, измеренный переходами между ячейками от исходной ячейки. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridRing ( H3Index origin , int k , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`gridRing`](../geo.lm2#L2977):**

```lm2
geo\h3\gridRing(input_origin input_k input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-369)

Источник: [h3api.h.in:305](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L305)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridRing](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L305)


<a id="method-capi_68e10bdd4d951359"></a>
## `gridRingUnsafe`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `k` | `int` | Радиус сетки, измеренный переходами между ячейками от исходной ячейки. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error gridRingUnsafe ( H3Index origin , int k , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`gridRingUnsafe`](../geo.lm2#L2984):**

```lm2
geo\h3\gridRingUnsafe(input_origin input_k input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-797)

Источник: [h3api.h.in:302](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L302)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: gridRingUnsafe](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L302)


<a id="method-capi_40e67fe347553716"></a>
## `h3ToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `sz` | `size_t` | Вместимость буфера текстового индекса в байтах, включая завершающий ноль. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error h3ToString ( H3Index h , char * str , size_t sz )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`h3ToString`](../geo.lm2#L3201):**

```lm2
geo\h3\h3ToString(input_h input_str input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-196)

Источник: [h3api.h.in:562](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L562)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: h3ToString](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L562)


<a id="method-capi_b10655bafa20744c"></a>
## `isPentagon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `int`.

```c
int isPentagon ( H3Index h )
```

**Нативный результат:** `int`.

**Форма вызова [`isPentagon`](../geo.lm2#L2723):**

```lm2
geo\h3\isPentagon(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-845)

Источник: [h3api.h.in:680](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L680)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isPentagon](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L680)


<a id="method-capi_610d238030215e20"></a>
## `isResClassIII`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `int`.

```c
int isResClassIII ( H3Index h )
```

**Нативный результат:** `int`.

**Форма вызова [`isResClassIII`](../geo.lm2#L2728):**

```lm2
geo\h3\isResClassIII(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-838)

Источник: [h3api.h.in:672](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L672)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isResClassIII](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L672)


<a id="method-capi_0aeaebae5977e899"></a>
## `isValidCell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `int`.

```c
int isValidCell ( H3Index h )
```

**Нативный результат:** `int`.

**Форма вызова [`isValidCell`](../geo.lm2#L2733):**

```lm2
geo\h3\isValidCell(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-343)

Источник: [h3api.h.in:572](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L572)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isValidCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L572)


<a id="method-capi_ca90ebd573a554e3"></a>
## `isValidDirectedEdge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `edge` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `int`.

```c
int isValidDirectedEdge ( H3Index edge )
```

**Нативный результат:** `int`.

**Форма вызова [`isValidDirectedEdge`](../geo.lm2#L2704):**

```lm2
geo\h3\isValidDirectedEdge(input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [directedEdge.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-189)

Источник: [h3api.h.in:719](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L719)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isValidDirectedEdge](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L719)


<a id="method-capi_db4208d0f2ad0004"></a>
## `isValidIndex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `int`.

```c
int isValidIndex ( H3Index h )
```

**Нативный результат:** `int`.

**Форма вызова [`isValidIndex`](../geo.lm2#L2738):**

```lm2
geo\h3\isValidIndex(input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-388)

Источник: [h3api.h.in:583](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L583)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isValidIndex](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L583)


<a id="method-capi_503af3039c6f7c7a"></a>
## `isValidVertex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vertex` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `int`.

```c
int isValidVertex ( H3Index vertex )
```

**Нативный результат:** `int`.

**Форма вызова [`isValidVertex`](../geo.lm2#L2747):**

```lm2
geo\h3\isValidVertex(input_vertex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vertex.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-396)

Источник: [h3api.h.in:823](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L823)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: isValidVertex](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L823)


<a id="method-capi_d81ed50642d3e02d"></a>
## `latLngToCell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_LatLng` | Географические координаты широты и долготы. † |
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error latLngToCell ( const LatLng * g , int res , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
LatLng location;
location.lat = degsToRads(40.689167);
location.lng = degsToRads(-74.044444);
int resolution = 10;
H3Index indexed;
if (latLngToCell(&location, resolution, &indexed) != E_SUCCESS) {
    printf("Failed\n");
    return 1;
}
printf("The index is: %" PRIx64 "\n", indexed);

// Get the vertices of the H3 index.
CellBoundary boundary;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`latLngToCell`](../geo.lm2#L3554):**

```lm2
geo\h3\latLngToCell(input_g input_res input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1042)

Источник: [h3api.h.in:234](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L234) · [index.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L32)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: latLngToCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L234)


<a id="method-capi_cf491c4731dbb942"></a>
## `localIjToCell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `ij` | `@const_CoordIJ` | Локальные целочисленные координаты I/J относительно исходной ячейки. † |
| `mode` | `uint32_t` | Режим преобразования координат, который в текущем API должен быть нулевым. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error localIjToCell ( H3Index origin , const CoordIJ * ij , uint32_t mode , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`localIjToCell`](../geo.lm2#L3217):**

```lm2
geo\h3\localIjToCell(input_origin input_ij input_mode input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [localij.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Flocalij.c&lang=ru#line-570)

Источник: [h3api.h.in:862](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L862)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: localIjToCell](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L862)


<a id="method-capi_7856ce16ab390a59"></a>
## `maxFaceCount`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h3` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@int` | Принимает максимальное число граней икосаэдра, пересекаемых ячейкой. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error maxFaceCount ( H3Index h3 , int * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`maxFaceCount`](../geo.lm2#L3282):**

```lm2
geo\h3\maxFaceCount(input_h3 input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1233)

Источник: [h3api.h.in:688](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L688)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: maxFaceCount](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L688)


<a id="method-capi_cd976581dc68084a"></a>
## `maxGridDiskSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Радиус сетки, измеренный переходами между ячейками от исходной ячейки. † |
| `out` | `@int64_t` | Принимает максимальное число индексов ячеек, требуемое для заданной окрестности сетки. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error maxGridDiskSize ( int k , int64_t * out )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
H3Index indexed = 0x8a2a1072b59ffffL;
// Distance away from the origin to find:
int k = 2;

int64_t maxNeighboring;
maxGridDiskSize(k, &maxNeighboring);
H3Index *neighboring = calloc(maxNeighboring, sizeof(H3Index));
gridDisk(indexed, k, neighboring);

printf("Neighbors:\n");
for (int i = 0; i < maxNeighboring; i++) {
    // Some indexes may be 0 to indicate fewer than the maximum
    // number of indexes.
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`maxGridDiskSize`](../geo.lm2#L3380):**

```lm2
geo\h3\maxGridDiskSize(input_k input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-169)

Источник: [h3api.h.in:259](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L259) · [neighbors.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/neighbors.c#L31)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: maxGridDiskSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L259)


<a id="method-capi_2e3d0bbfc419643b"></a>
## `maxGridRingSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `k` | `int` | Радиус сетки, измеренный переходами между ячейками от исходной ячейки. † |
| `out` | `@int64_t` | Принимает максимальное число индексов ячеек, требуемое для заданной окрестности сетки. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error maxGridRingSize ( int k , int64_t * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`maxGridRingSize`](../geo.lm2#L3386):**

```lm2
geo\h3\maxGridRingSize(input_k input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-345)

Источник: [h3api.h.in:299](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L299)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: maxGridRingSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L299)


<a id="method-capi_184917989a2e6a8e"></a>
## `maxPolygonToCellsSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `geoPolygon` | `@const_GeoPolygon` | Географический многоугольник с внешним контуром и необязательными отверстиями, с угловыми координатами в радианах. † |
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `flags` | `uint32_t` | Зарезервированные настройки заполнения многоугольника, которые в этом варианте API должны быть нулевыми. † |
| `out` | `@int64_t` | Принимает верхнюю оценку числа выходных индексов ячеек для покрытия многоугольника. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error maxPolygonToCellsSize ( const GeoPolygon * geoPolygon , int res , uint32_t flags , int64_t * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`maxPolygonToCellsSize`](../geo.lm2#L3463):**

```lm2
geo\h3\maxPolygonToCellsSize(input_geoPolygon input_res input_flags input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-880)

Источник: [h3api.h.in:313](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L313)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: maxPolygonToCellsSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L313)


<a id="method-capi_c219833ef68684a4"></a>
## `maxPolygonToCellsSizeExperimental`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `polygon` | `@const_GeoPolygon` | Географический многоугольник с внешним контуром и необязательными отверстиями, с угловыми координатами в радианах. † |
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `flags` | `uint32_t` | Выбор включения: центр ячейки, вся ячейка, любое пересечение либо пересечение ограничивающего прямоугольника. † |
| `out` | `@int64_t` | Принимает верхнюю оценку числа выходных индексов ячеек для покрытия многоугольника. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error maxPolygonToCellsSizeExperimental ( const GeoPolygon * polygon , int res , uint32_t flags , int64_t * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`maxPolygonToCellsSizeExperimental`](../geo.lm2#L3478):**

```lm2
geo\h3\maxPolygonToCellsSizeExperimental(input_polygon input_res input_flags input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [polyfill.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=ru#line-732)

Источник: [h3api.h.in:329](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L329)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: maxPolygonToCellsSizeExperimental](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L329)


<a id="method-capi_e0a76693bbd8bf53"></a>
## `originToDirectedEdges`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `edges` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error originToDirectedEdges ( H3Index origin , H3Index * edges )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`originToDirectedEdges`](../geo.lm2#L3139):**

```lm2
geo\h3\originToDirectedEdges(input_origin input_edges)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [directedEdge.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-234)

Источник: [h3api.h.in:761](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L761)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: originToDirectedEdges](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L761)


<a id="method-capi_b5117897b2caca08"></a>
## `pentagonCount`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int pentagonCount ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`pentagonCount`](../geo.lm2#L3563):**

```lm2
geo\h3\pentagonCount()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [h3Index.c:1329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-1329)

Источник: [h3api.h.in:501](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L501)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: pentagonCount](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L501)


<a id="method-capi_e050cc2764f77753"></a>
## `polygonToCells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `geoPolygon` | `@const_GeoPolygon` | Географический многоугольник с внешним контуром и необязательными отверстиями, с угловыми координатами в радианах. † |
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `flags` | `uint32_t` | Зарезервированные настройки заполнения многоугольника, которые в этом варианте API должны быть нулевыми. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error polygonToCells ( const GeoPolygon * geoPolygon , int res , uint32_t flags , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`polygonToCells`](../geo.lm2#L3447):**

```lm2
geo\h3\polygonToCells(input_geoPolygon input_res input_flags input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [algos.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Falgos.c&lang=ru#line-1004)

Источник: [h3api.h.in:318](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L318)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: polygonToCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L318)


<a id="method-capi_1db77bd830cba99e"></a>
## `polygonToCellsExperimental`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `polygon` | `@const_GeoPolygon` | Географический многоугольник с внешним контуром и необязательными отверстиями, с угловыми координатами в радианах. † |
| `res` | `int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `flags` | `uint32_t` | Выбор включения: центр ячейки, вся ячейка, любое пересечение либо пересечение ограничивающего прямоугольника. † |
| `size` | `int64_t` | Вместимость выходного массива, измеренная в индексах H3. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error polygonToCellsExperimental ( const GeoPolygon * polygon , int res , uint32_t flags , int64_t size , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`polygonToCellsExperimental`](../geo.lm2#L3431):**

```lm2
geo\h3\polygonToCellsExperimental(input_polygon input_res input_flags input_size input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [polyfill.c:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fpolyfill.c&lang=ru#line-700)

Источник: [h3api.h.in:333](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L333)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: polygonToCellsExperimental](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L333)


<a id="method-capi_18a4a69943cea89d"></a>
## `radsToDegs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `radians` | `double` | Угол в радианах для преобразования в градусы. † |

**Тип результата LMX:** `double`.

```c
double radsToDegs ( double radians )
```

**Нативный результат:** `double`.

**Фрагмент исходного примера:**

```c

    CellBoundary boundary;
    directedEdgeToBoundary(edge, &boundary);
    for (int v = 0; v < boundary.numVerts; v++) {
        printf("Edge vertex #%d: %lf, %lf\n", v,
               radsToDegs(boundary.verts[v].lat),
               radsToDegs(boundary.verts[v].lng));
    }
    // Output:
    // The edge is 16a2a1072b59ffff
    // Edge vertex #0: 40.690059, -74.044152
    // Edge vertex #1: 40.689908, -74.045062
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`radsToDegs`](../geo.lm2#L2826):**

```lm2
geo\h3\radsToDegs(input_radians)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [latLng.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FlatLng.c&lang=ru#line-109)

Источник: [h3api.h.in:364](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L364) · [edge.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L37)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: radsToDegs](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L364)


<a id="method-capi_cb5557d3d9934e9a"></a>
## `res0CellCount`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int res0CellCount ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`res0CellCount`](../geo.lm2#L3568):**

```lm2
geo\h3\res0CellCount()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [baseCells.c:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FbaseCells.c&lang=ru#line-922)

Источник: [h3api.h.in:490](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L490)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: res0CellCount](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L490)


<a id="method-capi_fc3faceedced63bf"></a>
## `reverseDirectedEdge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `edge` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error reverseDirectedEdge ( H3Index edge , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`reverseDirectedEdge`](../geo.lm2#L3128):**

```lm2
geo\h3\reverseDirectedEdge(input_edge input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [directedEdge.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2FdirectedEdge.c&lang=ru#line-301)

Источник: [h3api.h.in:780](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L780)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: reverseDirectedEdge](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L780)


<a id="method-capi_1e0c6888c45e6c9a"></a>
## `stringToH3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `out` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error stringToH3 ( const char * str , H3Index * out )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
}

int main(int argc, char *argv[]) {
    // 1455 Market St @ resolution 15
    H3Index h3HQ1 = 0;
    stringToH3("8f2830828052d25", &h3HQ1);
    // 555 Market St @ resolution 15
    H3Index h3HQ2 = 0;
    stringToH3("8f283082a30e623", &h3HQ2);

    LatLng geoHQ1 = {0};
    LatLng geoHQ2 = {0};
    cellToLatLng(h3HQ1, &geoHQ1);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`stringToH3`](../geo.lm2#L3294):**

```lm2
geo\h3\stringToH3(input_str input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-179)

Источник: [h3api.h.in:554](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L554) · [distance.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/distance.c#L54)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: stringToH3](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L554)


<a id="method-capi_2dc53834cea3e3c3"></a>
## `uncompactCells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compactedSet` | `@const_H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `numCompacted` | `const_int64_t` | Число входных индексов уплотнённых ячеек. † |
| `outSet` | `@H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `numOut` | `const_int64_t` | Вместимость выходного массива развёрнутых индексов ячеек. † |
| `res` | `const_int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error uncompactCells ( const H3Index * compactedSet , const int64_t numCompacted , H3Index * outSet , const int64_t numOut , const int res )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
int64_t uncompactedSize;
H3Error err2 = uncompactCellsSize(compacted, inputSize, uncompactRes,
                                  &uncompactedSize);
assert(err2 == E_SUCCESS);
H3Index *uncompacted = calloc(uncompactedSize, sizeof(H3Index));
int err3 = uncompactCells(compacted, compactedCount, uncompacted,
                          uncompactedSize, uncompactRes);
// An error case could happen if the output array is too small, or indexes
// have a higher resolution than uncompactRes.
assert(err3 == E_SUCCESS);

int uncompactedCount = 0;
printf("Uncompacted:\n");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`uncompactCells`](../geo.lm2#L3512):**

```lm2
geo\h3\uncompactCells(input_compactedSet input_numCompacted input_outSet input_numOut input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-779)

Источник: [h3api.h.in:661](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L661) · [compactCells.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L58)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: uncompactCells](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L661)


<a id="method-capi_24aa6b1d4314f7e9"></a>
## `uncompactCellsSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compactedSet` | `@const_H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `numCompacted` | `const_int64_t` | Число входных индексов уплотнённых ячеек. † |
| `res` | `const_int` | Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких. † |
| `out` | `@int64_t` | Принимает требуемое число индексов ячеек после развёртывания до целевого разрешения. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error uncompactCellsSize ( const H3Index * compactedSet , const int64_t numCompacted , const int res , int64_t * out )
```

**Нативный результат:** `H3Error`.

**Фрагмент исходного примера:**

```c
}
printf("Compacted to %d indexes.\n", compactedCount);

int uncompactRes = 10;
int64_t uncompactedSize;
H3Error err2 = uncompactCellsSize(compacted, inputSize, uncompactRes,
                                  &uncompactedSize);
assert(err2 == E_SUCCESS);
H3Index *uncompacted = calloc(uncompactedSize, sizeof(H3Index));
int err3 = uncompactCells(compacted, compactedCount, uncompacted,
                          uncompactedSize, uncompactRes);
// An error case could happen if the output array is too small, or indexes
// have a higher resolution than uncompactRes.
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Apache-2.0. Пример не запускался (NOT_RUN).

**Форма вызова [`uncompactCellsSize`](../geo.lm2#L3494):**

```lm2
geo\h3\uncompactCellsSize(input_compactedSet input_numCompacted input_res input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [h3Index.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fh3Index.c&lang=ru#line-806)

Источник: [h3api.h.in:656](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L656) · [compactCells.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L54)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: uncompactCellsSize](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L656)


<a id="method-capi_5f918e1cda055832"></a>
## `vertexToLatLng`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vertex` | `H3Index` | Индекс H3, обозначающий ячейку, ребро или вершину согласно выбранной операции. † |
| `point` | `@LatLng` | Географические координаты широты и долготы. † |

**Тип результата LMX:** `H3Error`.

```c
H3Error vertexToLatLng ( H3Index vertex , LatLng * point )
```

**Нативный результат:** `H3Error`.

**Форма вызова [`vertexToLatLng`](../geo.lm2#L3187):**

```lm2
geo\h3\vertexToLatLng(input_vertex input_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [vertex.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fh3%2Fsrc%2Fh3lib%2Flib%2Fvertex.c&lang=ru#line-364)

Источник: [h3api.h.in:815](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L815)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Discrete global grid (англ.)](https://en.wikipedia.org/wiki/Discrete_global_grid) · [Википедия: Геоинформационная система](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B8%D0%BD%D1%84%D0%BE%D1%80%D0%BC%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0) · [Репозиторий: h3: vertexToLatLng](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L815)
