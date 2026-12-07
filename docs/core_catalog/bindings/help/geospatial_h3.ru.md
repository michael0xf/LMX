# geospatial:h3 — справка по методам

Закреплённая версия исходников: `4.6.0`. Лицензия: Apache-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_f066040a58337ee6"></a>
## `areNeighborCells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `destination` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `int *` | Параметр исходного C-объявления. |

```c
H3Error areNeighborCells ( H3Index origin , H3Index destination , int * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\areNeighborCells(origin := input_origin; destination := input_destination; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:699](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L699)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e51d32ced145ca7"></a>
## `cellAreaKm2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `double *` | Параметр исходного C-объявления. |

```c
H3Error cellAreaKm2 ( H3Index h , double * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellAreaKm2(h := input_h; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:405](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L405)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_333076c0a581afb8"></a>
## `cellAreaM2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `double *` | Параметр исходного C-объявления. |

```c
H3Error cellAreaM2 ( H3Index h , double * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellAreaM2(h := input_h; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:408](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L408)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2103ceac69c8bbee"></a>
## `cellAreaRads2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `double *` | Параметр исходного C-объявления. |

```c
H3Error cellAreaRads2 ( H3Index h , double * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellAreaRads2(h := input_h; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:401](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L401)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a2a8688257b6f2e"></a>
## `cellToBoundary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h3` | `H3Index` | Параметр исходного C-объявления. |
| `gp` | `CellBoundary *` | Параметр исходного C-объявления. |

```c
H3Error cellToBoundary ( H3Index h3 , CellBoundary * gp )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\cellToBoundary(h3 := input_h3; gp := input_gp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:251](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L251) · [index.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24d3ff62be974c3b"></a>
## `cellToCenterChild`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |
| `childRes` | `int` | Параметр исходного C-объявления. |
| `child` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error cellToCenterChild ( H3Index h , int childRes , H3Index * child )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellToCenterChild(h := input_h; childRes := input_childRes; child := input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:616](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L616)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af917a3d95a1071f"></a>
## `cellToChildPos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `child` | `H3Index` | Параметр исходного C-объявления. |
| `parentRes` | `int` | Параметр исходного C-объявления. |
| `out` | `int64_t *` | Параметр исходного C-объявления. |

```c
H3Error cellToChildPos ( H3Index child , int parentRes , int64_t * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellToChildPos(child := input_child; parentRes := input_parentRes; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:626](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L626)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ce305b84260d8c92"></a>
## `cellToChildren`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |
| `childRes` | `int` | Параметр исходного C-объявления. |
| `children` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error cellToChildren ( H3Index h , int childRes , H3Index * children )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellToChildren(h := input_h; childRes := input_childRes; children := input_children)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:606](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L606)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35d29cbc456ab3eb"></a>
## `cellToChildrenSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |
| `childRes` | `int` | Параметр исходного C-объявления. |
| `out` | `int64_t *` | Параметр исходного C-объявления. |

```c
H3Error cellToChildrenSize ( H3Index h , int childRes , int64_t * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellToChildrenSize(h := input_h; childRes := input_childRes; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:602](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L602)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a55975fb79c71cfe"></a>
## `cellToLatLng`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h3` | `H3Index` | Параметр исходного C-объявления. |
| `g` | `LatLng *` | Параметр исходного C-объявления. |

```c
H3Error cellToLatLng ( H3Index h3 , LatLng * g )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\cellToLatLng(h3 := input_h3; g := input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:243](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L243) · [index.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44dcf5cef7bc75fa"></a>
## `cellToLocalIj`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `h3` | `H3Index` | Параметр исходного C-объявления. |
| `mode` | `uint32_t` | Параметр исходного C-объявления. |
| `out` | `CoordIJ *` | Параметр исходного C-объявления. |

```c
H3Error cellToLocalIj ( H3Index origin , H3Index h3 , uint32_t mode , CoordIJ * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellToLocalIj(origin := input_origin; h3 := input_h3; mode := input_mode; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:853](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L853)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd4a8e78ad46336b"></a>
## `cellToParent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |
| `parentRes` | `int` | Параметр исходного C-объявления. |
| `parent` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error cellToParent ( H3Index h , int parentRes , H3Index * parent )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellToParent(h := input_h; parentRes := input_parentRes; parent := input_parent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:592](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L592)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3afc2e979db3e655"></a>
## `cellToVertex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `vertexNum` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error cellToVertex ( H3Index origin , int vertexNum , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellToVertex(origin := input_origin; vertexNum := input_vertexNum; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:788](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L788)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64e6a615579121e0"></a>
## `cellToVertexes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `vertexes` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error cellToVertexes ( H3Index origin , H3Index * vertexes )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellToVertexes(origin := input_origin; vertexes := input_vertexes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:797](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L797)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bba38623cb312db4"></a>
## `cellsToDirectedEdge`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `destination` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error cellsToDirectedEdge ( H3Index origin , H3Index destination , H3Index * out )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\cellsToDirectedEdge(origin := input_origin; destination := input_destination; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:709](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L709) · [edge.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_753a9c285912854e"></a>
## `cellsToLinkedMultiPolygon`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h3Set` | `const H3Index *` | Параметр исходного C-объявления. |
| `numHexes` | `const int` | Параметр исходного C-объявления. |
| `out` | `LinkedGeoPolygon *` | Параметр исходного C-объявления. |

```c
H3Error cellsToLinkedMultiPolygon ( const H3Index * h3Set , const int numHexes , LinkedGeoPolygon * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\cellsToLinkedMultiPolygon(h3Set := input_h3Set; numHexes := input_numHexes; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:343](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L343)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dfe68878f3b85f2b"></a>
## `childPosToCell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `childPos` | `int64_t` | Параметр исходного C-объявления. |
| `parent` | `H3Index` | Параметр исходного C-объявления. |
| `childRes` | `int` | Параметр исходного C-объявления. |
| `child` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error childPosToCell ( int64_t childPos , H3Index parent , int childRes , H3Index * child )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\childPosToCell(childPos := input_childPos; parent := input_parent; childRes := input_childRes; child := input_child)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:636](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L636)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6eeb618b6eec915"></a>
## `compactCells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h3Set` | `const H3Index *` | Параметр исходного C-объявления. |
| `compactedSet` | `H3Index *` | Параметр исходного C-объявления. |
| `numHexes` | `const int64_t` | Параметр исходного C-объявления. |

```c
H3Error compactCells ( const H3Index * h3Set , H3Index * compactedSet , const int64_t numHexes )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\compactCells(h3Set := input_h3Set; compactedSet := input_compactedSet; numHexes := input_numHexes)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:645](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L645) · [compactCells.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_266e7c3c6efa36af"></a>
## `constructCell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `int` | Параметр исходного C-объявления. |
| `baseCellNumber` | `int` | Параметр исходного C-объявления. |
| `digits` | `const int *` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error constructCell ( int res , int baseCellNumber , const int * digits , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\constructCell(res := input_res; baseCellNumber := input_baseCellNumber; digits := input_digits; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:545](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L545)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3932e2695b69a859"></a>
## `degsToRads`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `degrees` | `double` | Параметр исходного C-объявления. |

```c
double degsToRads ( double degrees )
```

**Native result:** `double`.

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

**Форма вызова:**

```lm2
geo\h3\degsToRads(degrees := input_degrees)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:356](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L356) · [index.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a6b17b8e1d27366"></a>
## `describeH3Error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `err` | `H3Error` | Параметр исходного C-объявления. |

```c
const char * describeH3Error ( H3Error err )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
geo\h3\describeH3Error(err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:121](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ee9eb243831f7d9"></a>
## `destroyLinkedMultiPolygon`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `polygon` | `LinkedGeoPolygon *` | Параметр исходного C-объявления. |

```c
void destroyLinkedMultiPolygon ( LinkedGeoPolygon * polygon )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\h3\destroyLinkedMultiPolygon(polygon := input_polygon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:348](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L348)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39b7c8592f8646ad"></a>
## `directedEdgeToBoundary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `edge` | `H3Index` | Параметр исходного C-объявления. |
| `gb` | `CellBoundary *` | Параметр исходного C-объявления. |

```c
H3Error directedEdgeToBoundary ( H3Index edge , CellBoundary * gb )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\directedEdgeToBoundary(edge := input_edge; gb := input_gb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:770](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L770) · [edge.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_221d20f1c61f282c"></a>
## `directedEdgeToCells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `edge` | `H3Index` | Параметр исходного C-объявления. |
| `originDestination` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error directedEdgeToCells ( H3Index edge , H3Index * originDestination )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\directedEdgeToCells(edge := input_edge; originDestination := input_originDestination)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:750](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L750)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_125de1f9af5be43f"></a>
## `edgeLengthKm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `edge` | `H3Index` | Параметр исходного C-объявления. |
| `length` | `double *` | Параметр исходного C-объявления. |

```c
H3Error edgeLengthKm ( H3Index edge , double * length )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\edgeLengthKm(edge := input_edge; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:430](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L430)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54ac056232976556"></a>
## `edgeLengthM`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `edge` | `H3Index` | Параметр исходного C-объявления. |
| `length` | `double *` | Параметр исходного C-объявления. |

```c
H3Error edgeLengthM ( H3Index edge , double * length )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\edgeLengthM(edge := input_edge; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:433](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L433)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a345aaa22f0f387"></a>
## `edgeLengthRads`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `edge` | `H3Index` | Параметр исходного C-объявления. |
| `length` | `double *` | Параметр исходного C-объявления. |

```c
H3Error edgeLengthRads ( H3Index edge , double * length )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\edgeLengthRads(edge := input_edge; length := input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:427](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L427)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72b0185b62bb82c8"></a>
## `edgeToVertexes`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `edge` | `H3Index` | Параметр исходного C-объявления. |
| `v1` | `H3Index *` | Параметр исходного C-объявления. |
| `v2` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error edgeToVertexes ( H3Index edge , H3Index * v1 , H3Index * v2 )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\edgeToVertexes(edge := input_edge; v1 := input_v1; v2 := input_v2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:806](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L806)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31873a8f9b583c71"></a>
## `getBaseCellNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |

```c
int getBaseCellNumber ( H3Index h )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\h3\getBaseCellNumber(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:524](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L524)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50729cf5a7c770b4"></a>
## `getDirectedEdgeDestination`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `edge` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error getDirectedEdgeDestination ( H3Index edge , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getDirectedEdgeDestination(edge := input_edge; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:739](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L739)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0cec00ece02e716"></a>
## `getDirectedEdgeOrigin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `edge` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error getDirectedEdgeOrigin ( H3Index edge , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getDirectedEdgeOrigin(edge := input_edge; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:729](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L729)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ab747714572200e"></a>
## `getHexagonAreaAvgKm2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `int` | Параметр исходного C-объявления. |
| `out` | `double *` | Параметр исходного C-объявления. |

```c
H3Error getHexagonAreaAvgKm2 ( int res , double * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getHexagonAreaAvgKm2(res := input_res; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:390](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L390)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89ee8c7c1488fff2"></a>
## `getHexagonAreaAvgM2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `int` | Параметр исходного C-объявления. |
| `out` | `double *` | Параметр исходного C-объявления. |

```c
H3Error getHexagonAreaAvgM2 ( int res , double * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getHexagonAreaAvgM2(res := input_res; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:393](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L393)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ef3b135ec9247be"></a>
## `getHexagonEdgeLengthAvgKm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `int` | Параметр исходного C-объявления. |
| `out` | `double *` | Параметр исходного C-объявления. |

```c
H3Error getHexagonEdgeLengthAvgKm ( int res , double * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getHexagonEdgeLengthAvgKm(res := input_res; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:416](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L416)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aea13d36c02cf902"></a>
## `getHexagonEdgeLengthAvgM`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `int` | Параметр исходного C-объявления. |
| `out` | `double *` | Параметр исходного C-объявления. |

```c
H3Error getHexagonEdgeLengthAvgM ( int res , double * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getHexagonEdgeLengthAvgM(res := input_res; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:419](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L419)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60cd446ca5aea357"></a>
## `getIcosahedronFaces`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h3` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `int *` | Параметр исходного C-объявления. |

```c
H3Error getIcosahedronFaces ( H3Index h3 , int * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getIcosahedronFaces(h3 := input_h3; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:691](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L691)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51284a83e2fcf941"></a>
## `getIndexDigit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |
| `res` | `int` | Параметр исходного C-объявления. |
| `out` | `int *` | Параметр исходного C-объявления. |

```c
H3Error getIndexDigit ( H3Index h , int res , int * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getIndexDigit(h := input_h; res := input_res; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:535](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L535)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_956c9057ed34f8f3"></a>
## `getNumCells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `int` | Параметр исходного C-объявления. |
| `out` | `int64_t *` | Параметр исходного C-объявления. |

```c
H3Error getNumCells ( int res , int64_t * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getNumCells(res := input_res; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:482](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L482)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c8b23956a5abace"></a>
## `getPentagons`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error getPentagons ( int res , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getPentagons(res := input_res; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:504](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L504)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f07fc1f9ab79720"></a>
## `getRes0Cells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error getRes0Cells ( H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\getRes0Cells(out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:493](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L493)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e6b9f63e55b313d"></a>
## `getResolution`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |

```c
int getResolution ( H3Index h )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\h3\getResolution(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:513](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L513)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_76877a60f679d8ff"></a>
## `greatCircleDistanceKm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const LatLng *` | Параметр исходного C-объявления. |
| `b` | `const LatLng *` | Параметр исходного C-объявления. |

```c
double greatCircleDistanceKm ( const LatLng * a , const LatLng * b )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
geo\h3\greatCircleDistanceKm(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:377](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L377)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23d24954330c976f"></a>
## `greatCircleDistanceM`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const LatLng *` | Параметр исходного C-объявления. |
| `b` | `const LatLng *` | Параметр исходного C-объявления. |

```c
double greatCircleDistanceM ( const LatLng * a , const LatLng * b )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
geo\h3\greatCircleDistanceM(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:381](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L381)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bee0d31ea285f2ba"></a>
## `greatCircleDistanceRads`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const LatLng *` | Параметр исходного C-объявления. |
| `b` | `const LatLng *` | Параметр исходного C-объявления. |

```c
double greatCircleDistanceRads ( const LatLng * a , const LatLng * b )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
geo\h3\greatCircleDistanceRads(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:372](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L372)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc3c954075692378"></a>
## `gridDisk`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error gridDisk ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\gridDisk(origin := input_origin; k := input_k; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:281](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L281) · [neighbors.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/neighbors.c#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df231f6cd707e666"></a>
## `gridDiskDistances`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |
| `distances` | `int *` | Параметр исходного C-объявления. |

```c
H3Error gridDiskDistances ( H3Index origin , int k , H3Index * out , int * distances )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\gridDiskDistances(origin := input_origin; k := input_k; out := input_out; distances := input_distances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:290](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L290)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1ac80c3058d483a"></a>
## `gridDiskDistancesSafe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |
| `distances` | `int *` | Параметр исходного C-объявления. |

```c
H3Error gridDiskDistancesSafe ( H3Index origin , int k , H3Index * out , int * distances )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\gridDiskDistancesSafe(origin := input_origin; k := input_k; out := input_out; distances := input_distances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:273](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L273)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f19d7530c33aa03"></a>
## `gridDiskDistancesUnsafe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |
| `distances` | `int *` | Параметр исходного C-объявления. |

```c
H3Error gridDiskDistancesUnsafe ( H3Index origin , int k , H3Index * out , int * distances )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\gridDiskDistancesUnsafe(origin := input_origin; k := input_k; out := input_out; distances := input_distances)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:267](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L267)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f739fc4c8ebe7ee0"></a>
## `gridDiskUnsafe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error gridDiskUnsafe ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\gridDiskUnsafe(origin := input_origin; k := input_k; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:262](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L262)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_575e3033f7fd3a21"></a>
## `gridDisksUnsafe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h3Set` | `H3Index *` | Параметр исходного C-объявления. |
| `length` | `int` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error gridDisksUnsafe ( H3Index * h3Set , int length , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\gridDisksUnsafe(h3Set := input_h3Set; length := input_length; k := input_k; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:277](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5baf05c450c4bb59"></a>
## `gridDistance`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `h3` | `H3Index` | Параметр исходного C-объявления. |
| `distance` | `int64_t *` | Параметр исходного C-объявления. |

```c
H3Error gridDistance ( H3Index origin , H3Index h3 , int64_t * distance )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\gridDistance(origin := input_origin; h3 := input_h3; distance := input_distance)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:831](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L831) · [distance.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/distance.c#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dd0aafced9f18e7d"></a>
## `gridPathCells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `start` | `H3Index` | Параметр исходного C-объявления. |
| `end` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error gridPathCells ( H3Index start , H3Index end , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\gridPathCells(start := input_start; end := input_end; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:844](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L844)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c4d276507f722f1"></a>
## `gridPathCellsSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `start` | `H3Index` | Параметр исходного C-объявления. |
| `end` | `H3Index` | Параметр исходного C-объявления. |
| `size` | `int64_t *` | Параметр исходного C-объявления. |

```c
H3Error gridPathCellsSize ( H3Index start , H3Index end , int64_t * size )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\gridPathCellsSize(start := input_start; end := input_end; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:840](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L840)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_432ac1b89b76b0b2"></a>
## `gridRing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error gridRing ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\gridRing(origin := input_origin; k := input_k; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:305](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L305)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68e10bdd4d951359"></a>
## `gridRingUnsafe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error gridRingUnsafe ( H3Index origin , int k , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\gridRingUnsafe(origin := input_origin; k := input_k; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:302](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40e67fe347553716"></a>
## `h3ToString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |
| `str` | `char *` | Параметр исходного C-объявления. |
| `sz` | `size_t` | Параметр исходного C-объявления. |

```c
H3Error h3ToString ( H3Index h , char * str , size_t sz )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\h3ToString(h := input_h; str := input_str; sz := input_sz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:562](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L562)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b10655bafa20744c"></a>
## `isPentagon`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |

```c
int isPentagon ( H3Index h )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\h3\isPentagon(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:680](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L680)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_610d238030215e20"></a>
## `isResClassIII`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |

```c
int isResClassIII ( H3Index h )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\h3\isResClassIII(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:672](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L672)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0aeaebae5977e899"></a>
## `isValidCell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |

```c
int isValidCell ( H3Index h )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\h3\isValidCell(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:572](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L572)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca90ebd573a554e3"></a>
## `isValidDirectedEdge`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `edge` | `H3Index` | Параметр исходного C-объявления. |

```c
int isValidDirectedEdge ( H3Index edge )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\h3\isValidDirectedEdge(edge := input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:719](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L719)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db4208d0f2ad0004"></a>
## `isValidIndex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `H3Index` | Параметр исходного C-объявления. |

```c
int isValidIndex ( H3Index h )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\h3\isValidIndex(h := input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:583](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L583)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_503af3039c6f7c7a"></a>
## `isValidVertex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vertex` | `H3Index` | Параметр исходного C-объявления. |

```c
int isValidVertex ( H3Index vertex )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\h3\isValidVertex(vertex := input_vertex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:823](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L823)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d81ed50642d3e02d"></a>
## `latLngToCell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `g` | `const LatLng *` | Параметр исходного C-объявления. |
| `res` | `int` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error latLngToCell ( const LatLng * g , int res , H3Index * out )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\latLngToCell(g := input_g; res := input_res; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:234](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L234) · [index.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/index.c#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf491c4731dbb942"></a>
## `localIjToCell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `ij` | `const CoordIJ *` | Параметр исходного C-объявления. |
| `mode` | `uint32_t` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error localIjToCell ( H3Index origin , const CoordIJ * ij , uint32_t mode , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\localIjToCell(origin := input_origin; ij := input_ij; mode := input_mode; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:862](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L862)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7856ce16ab390a59"></a>
## `maxFaceCount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h3` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `int *` | Параметр исходного C-объявления. |

```c
H3Error maxFaceCount ( H3Index h3 , int * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\maxFaceCount(h3 := input_h3; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:688](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L688)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd976581dc68084a"></a>
## `maxGridDiskSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `out` | `int64_t *` | Параметр исходного C-объявления. |

```c
H3Error maxGridDiskSize ( int k , int64_t * out )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\maxGridDiskSize(k := input_k; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:259](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L259) · [neighbors.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/neighbors.c#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e3d0bbfc419643b"></a>
## `maxGridRingSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `k` | `int` | Параметр исходного C-объявления. |
| `out` | `int64_t *` | Параметр исходного C-объявления. |

```c
H3Error maxGridRingSize ( int k , int64_t * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\maxGridRingSize(k := input_k; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:299](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L299)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_184917989a2e6a8e"></a>
## `maxPolygonToCellsSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `geoPolygon` | `const GeoPolygon *` | Параметр исходного C-объявления. |
| `res` | `int` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |
| `out` | `int64_t *` | Параметр исходного C-объявления. |

```c
H3Error maxPolygonToCellsSize ( const GeoPolygon * geoPolygon , int res , uint32_t flags , int64_t * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\maxPolygonToCellsSize(geoPolygon := input_geoPolygon; res := input_res; flags := input_flags; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:313](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L313)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c219833ef68684a4"></a>
## `maxPolygonToCellsSizeExperimental`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `polygon` | `const GeoPolygon *` | Параметр исходного C-объявления. |
| `res` | `int` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |
| `out` | `int64_t *` | Параметр исходного C-объявления. |

```c
H3Error maxPolygonToCellsSizeExperimental ( const GeoPolygon * polygon , int res , uint32_t flags , int64_t * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\maxPolygonToCellsSizeExperimental(polygon := input_polygon; res := input_res; flags := input_flags; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:329](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L329)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0a76693bbd8bf53"></a>
## `originToDirectedEdges`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `origin` | `H3Index` | Параметр исходного C-объявления. |
| `edges` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error originToDirectedEdges ( H3Index origin , H3Index * edges )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\originToDirectedEdges(origin := input_origin; edges := input_edges)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:761](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L761)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5117897b2caca08"></a>
## `pentagonCount`

### Аргументы

Без аргументов.

```c
int pentagonCount ( void )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\h3\pentagonCount()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [h3api.h.in:501](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L501)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e050cc2764f77753"></a>
## `polygonToCells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `geoPolygon` | `const GeoPolygon *` | Параметр исходного C-объявления. |
| `res` | `int` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error polygonToCells ( const GeoPolygon * geoPolygon , int res , uint32_t flags , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\polygonToCells(geoPolygon := input_geoPolygon; res := input_res; flags := input_flags; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:318](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L318)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1db77bd830cba99e"></a>
## `polygonToCellsExperimental`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `polygon` | `const GeoPolygon *` | Параметр исходного C-объявления. |
| `res` | `int` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |
| `size` | `int64_t` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error polygonToCellsExperimental ( const GeoPolygon * polygon , int res , uint32_t flags , int64_t size , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\polygonToCellsExperimental(polygon := input_polygon; res := input_res; flags := input_flags; size := input_size; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:333](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L333)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18a4a69943cea89d"></a>
## `radsToDegs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `radians` | `double` | Параметр исходного C-объявления. |

```c
double radsToDegs ( double radians )
```

**Native result:** `double`.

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

**Форма вызова:**

```lm2
geo\h3\radsToDegs(radians := input_radians)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:364](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L364) · [edge.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/edge.c#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb5557d3d9934e9a"></a>
## `res0CellCount`

### Аргументы

Без аргументов.

```c
int res0CellCount ( void )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\h3\res0CellCount()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [h3api.h.in:490](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L490)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc3faceedced63bf"></a>
## `reverseDirectedEdge`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `edge` | `H3Index` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error reverseDirectedEdge ( H3Index edge , H3Index * out )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\reverseDirectedEdge(edge := input_edge; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:780](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L780)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e0c6888c45e6c9a"></a>
## `stringToH3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `out` | `H3Index *` | Параметр исходного C-объявления. |

```c
H3Error stringToH3 ( const char * str , H3Index * out )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\stringToH3(str := input_str; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:554](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L554) · [distance.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/distance.c#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2dc53834cea3e3c3"></a>
## `uncompactCells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compactedSet` | `const H3Index *` | Параметр исходного C-объявления. |
| `numCompacted` | `const int64_t` | Параметр исходного C-объявления. |
| `outSet` | `H3Index *` | Параметр исходного C-объявления. |
| `numOut` | `const int64_t` | Параметр исходного C-объявления. |
| `res` | `const int` | Параметр исходного C-объявления. |

```c
H3Error uncompactCells ( const H3Index * compactedSet , const int64_t numCompacted , H3Index * outSet , const int64_t numOut , const int res )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\uncompactCells(compactedSet := input_compactedSet; numCompacted := input_numCompacted; outSet := input_outSet; numOut := input_numOut; res := input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:661](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L661) · [compactCells.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24aa6b1d4314f7e9"></a>
## `uncompactCellsSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compactedSet` | `const H3Index *` | Параметр исходного C-объявления. |
| `numCompacted` | `const int64_t` | Параметр исходного C-объявления. |
| `res` | `const int` | Параметр исходного C-объявления. |
| `out` | `int64_t *` | Параметр исходного C-объявления. |

```c
H3Error uncompactCellsSize ( const H3Index * compactedSet , const int64_t numCompacted , const int res , int64_t * out )
```

**Native result:** `H3Error`.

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

**Форма вызова:**

```lm2
geo\h3\uncompactCellsSize(compactedSet := input_compactedSet; numCompacted := input_numCompacted; res := input_res; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:656](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L656) · [compactCells.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/h3/examples/compactCells.c#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f918e1cda055832"></a>
## `vertexToLatLng`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `vertex` | `H3Index` | Параметр исходного C-объявления. |
| `point` | `LatLng *` | Параметр исходного C-объявления. |

```c
H3Error vertexToLatLng ( H3Index vertex , LatLng * point )
```

**Native result:** `H3Error`.

**Форма вызова:**

```lm2
geo\h3\vertexToLatLng(vertex := input_vertex; point := input_point)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [h3api.h.in:815](https://github.com/uber/h3/blob/33ec62807261311a26eb59f8a1c95163c988efff/src/h3lib/include/h3api.h.in#L815)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
