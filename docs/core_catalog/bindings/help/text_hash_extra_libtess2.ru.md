# text_hash_extra:libtess2 — справка по методам

Закреплённая версия исходников: `1.0.3; pinned upstream commit`. Лицензия: SGI-B-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_978eb2430789b8f5"></a>
## `tessAddContour`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tess` | `TESStesselator *` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |
| `pointer` | `const void *` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |

```c
void tessAddContour ( TESStesselator * tess , int size , const void * pointer , int stride , int count )
```

tessAddContour() — добавляет контур для мозаики. type координат vertex предполагается TESSreal. parameter: tess — pointer на object тесселятора. размер - количество координат на vertex. Должен быть 2 или 3. pointer - pointer на первую координату первой vertex array. stride — определяет offset в byte между последовательными vertex. count - количество vertex в контуре.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessAddContour(tess := input_tess; size := input_size; pointer := input_pointer; stride := input_stride; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:200](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L200) · [tesselator.h:208](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208)


<a id="method-capi_5e43d201f0e80eea"></a>
## `tessDeleteTess`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tess` | `TESStesselator *` | Параметр исходного C-объявления. |

```c
void tessDeleteTess ( TESStesselator * tess )
```

tessDeleteTess() — удаляет тесселятор. parameter: tess - pointer на удаляемый object тесселятора.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessDeleteTess(tess := input_tess)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:195](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L195) · [tesselator.h:198](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198)


<a id="method-capi_91d3e09bf582cb8b"></a>
## `tessGetElementCount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tess` | `TESStesselator *` | Параметр исходного C-объявления. |

```c
int tessGetElementCount ( TESStesselator * tess )
```

tessGetElementCount() — возвращает количество элементов в мозаичном выводе.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessGetElementCount(tess := input_tess)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:241](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L241) · [tesselator.h:242](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)


<a id="method-capi_79947d17440aa25a"></a>
## `tessGetElements`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tess` | `TESStesselator *` | Параметр исходного C-объявления. |

```c
const TESSindex * tessGetElements ( TESStesselator * tess )
```

tessGetElements() — возвращает pointer на первый элемент.

**Native result:** `const TESSindex *`.

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessGetElements(tess := input_tess)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:244](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L244) · [tesselator.h:245](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)


<a id="method-capi_491fe1e976dbd214"></a>
## `tessGetStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tess` | `TESStesselator *` | Параметр исходного C-объявления. |

```c
TESSstatus tessGetStatus ( TESStesselator * tess )
```

Верните статус успеха или неудачи. Если tessTesselate дает сбой (или произойдет сбой, например, после передачи неверных данных в tessAddContour), это может более конкретно указать причину. Его также можно проверить после tessAddContour, чтобы узнать, нужно ли выходить из системы досрочно.

**Native result:** `TESSstatus`.

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessGetStatus(tess := input_tess)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:253](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L253) · [tesselator.h:257](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)


<a id="method-capi_26428dc780dcabde"></a>
## `tessGetVertexCount`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tess` | `TESStesselator *` | Параметр исходного C-объявления. |

```c
int tessGetVertexCount ( TESStesselator * tess )
```

tessGetVertexCount() — возвращает количество vertex в мозаичном выводе.

**Native result:** `int`.

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessGetVertexCount(tess := input_tess)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:229](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L229) · [tesselator.h:230](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)


<a id="method-capi_23b1ed6ae05fe9de"></a>
## `tessGetVertexIndices`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tess` | `TESStesselator *` | Параметр исходного C-объявления. |

```c
const TESSindex * tessGetVertexIndices ( TESStesselator * tess )
```

tessGetVertexIndices() — возвращает pointer на index первой vertex. index vertex можно использовать для сопоставления сгенерированных vertex с исходными vertex. Каждая точка, добавленная с помощью tessAddContour(), получит новый index, начинающийся с 0. Новым vertex, сгенерированным на пересечениях отрезков, присваивается значение TESS_UNDEF.

**Native result:** `const TESSindex *`.

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessGetVertexIndices(tess := input_tess)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:235](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L235) · [tesselator.h:239](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)


<a id="method-capi_837d0492d29616a5"></a>
## `tessGetVertices`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tess` | `TESStesselator *` | Параметр исходного C-объявления. |

```c
const TESSreal * tessGetVertices ( TESStesselator * tess )
```

tessGetVertices() — Возвращает pointer на первую координату первой vertex.

**Native result:** `const TESSreal *`.

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessGetVertices(tess := input_tess)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:232](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L232) · [tesselator.h:233](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)


<a id="method-capi_0523c7767eee8e2b"></a>
## `tessNewTess`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `alloc` | `TESSalloc *` | Параметр исходного C-объявления. |

```c
TESStesselator * tessNewTess ( TESSalloc * alloc )
```

Пример использования:

tessNewTess() — Создает новый тесселатор.
Используйте tessDeleteTess(), чтобы удалить тесселятор.
parameter:
alloc — pointer на заполненную структуру TESSalloc или NULL для использования allocator на основе malloc по умолчанию.

**Результат:** новый object тесселятора.

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessNewTess(alloc := input_alloc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:180](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L180) · [tesselator.h:193](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193)


<a id="method-capi_62ed488404da0ee2"></a>
## `tessSetOption`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tess` | `TESStesselator *` | Параметр исходного C-объявления. |
| `option` | `int` | Параметр исходного C-объявления. |
| `value` | `int` | Параметр исходного C-объявления. |

```c
void tessSetOption ( TESStesselator * tess , int option , int value )
```

tessSetOption() — переключает дополнительные parameter тесселяции. parameter: option — одно из значений TessOption — 1, если включено, 0, если отключено.

**Native result:** `void`.

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessSetOption(tess := input_tess; option := input_option; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:210](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L210) · [tesselator.h:214](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214)


<a id="method-capi_c8e1f5868b0f5b0f"></a>
## `tessTesselate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tess` | `TESStesselator *` | Параметр исходного C-объявления. |
| `windingRule` | `int` | Параметр исходного C-объявления. |
| `elementType` | `int` | Параметр исходного C-объявления. |
| `polySize` | `int` | Параметр исходного C-объявления. |
| `vertexSize` | `int` | Параметр исходного C-объявления. |
| `normal` | `const TESSreal *` | Параметр исходного C-объявления. |

```c
int tessTesselate ( TESStesselator * tess , int windingRule , int elementType , int polySize , int vertexSize , const TESSreal * normal )
```

tessTesselate() — мозаичные контуры. parameter: tess — pointer на object тесселятора. windingRule — правила намотки, используемые для тесселяции, должны быть одним из TessWindingRule. elementType — определяет type элемента результата тесселяции, должен быть одним из TessElementType. polySize — определяет максимальное количество vertex на полигоны, если выходные данные представляют собой полигоны. vertexSize - определяет количество координат в vertex результата тесселяции, должно быть 2 или 3. нормальный - определяет нормаль входных контуров, при нулевом значении нормаль рассчитывается автоматически.

**Результат:** 1 в случае успеха, 0 в случае неудачи (tessGetStatus можно использовать после, чтобы получить более конкретный статус ошибки)

**Форма вызова:**

```lm2
geo\tessellation\libtess2\tessTesselate(tess := input_tess; windingRule := input_windingRule; elementType := input_elementType; polySize := input_polySize; vertexSize := input_vertexSize; normal := input_normal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tesselator.h:216](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L216) · [tesselator.h:227](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227)
