# Разбиение геометрических фигур

Разбиение геометрических фигур — библиотека libtess2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `geo\tessellation`.

Тесселяция превращает контуры в вершины и индексы элементов. Создайте тесселятор, добавьте контуры, выберите правило обхода и тип результата, затем прочитайте массивы вершин и элементов перед освобождением объекта.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libtess2 | [Справка](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/geo.lm2#L4644) | Тесселяция многоугольников формирует вершины и индексы элементов по выбранному правилу заполнения контуров (winding rule). |

<a id="purpose-projection"></a>
## Контуры и результат тесселяции

`tessAddContour` принимает один контур, `tessTesselate` строит результат, а `tessGetVertices` и `tessGetElements` предоставляют его массивы. Формат элементов зависит от выбранного типа тесселяции.

| Аргументы | Назначение и использование |
| --- | --- |
| `tess`, `alloc` | Состояние тесселятора и необязательные функции выделения памяти. |
| `pointer`, `size`, `stride`, `count` | Вершины входного контура: `size` — 2 или 3 координаты на вершину, `stride` — шаг в байтах, `count` — число вершин. |
| `windingRule`, `elementType`, `polySize` | Правило заполнения, вид результата и максимальное число вершин выходного polygon. |
| `vertexSize`, `normal` | Число координат выходной вершины (2/3) и нормаль плоскости; нулевой указатель позволяет вычислить нормаль. |
| `option`, `value` | Параметр алгоритма и 0/1 для его выключения/включения. |

- [`geo\tessellation\tessAddContour`](../../docs/core_catalog/bindings/geo.lm2#L4663)

  tessAddContour() - Adds a contour to be tesselated. The type of the vertex coordinates is assumed to be TESSreal. Parameters: tess - pointer to tesselator object. size - number of coordinates per vertex. Must be 2 or 3. pointer - pointer to the first coordinate of the first vertex in the array. stride - defines offset in bytes between consecutive vertices. count - number of vertices in contour.

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessAddContour(tess := input_tess; size := input_size; pointer := input_pointer; stride := input_stride; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:200](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L200) · [tesselator.h:208](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_978eb2430789b8f5).

- [`geo\tessellation\tessDeleteTess`](../../docs/core_catalog/bindings/geo.lm2#L4780)

  tessDeleteTess() - Deletes a tesselator. Parameters: tess - pointer to tesselator object to be deleted.

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessDeleteTess(tess := input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:195](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L195) · [tesselator.h:198](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_5e43d201f0e80eea).

- [`geo\tessellation\tessGetElementCount`](../../docs/core_catalog/bindings/geo.lm2#L4765)

  tessGetElementCount() - Returns number of elements in the the tesselated output.

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessGetElementCount(tess := input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:241](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L241) · [tesselator.h:242](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_91d3e09bf582cb8b).

- [`geo\tessellation\tessGetElements`](../../docs/core_catalog/bindings/geo.lm2#L4737)

  tessGetElements() - Returns pointer to the first element.

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessGetElements(tess := input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:244](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L244) · [tesselator.h:245](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_79947d17440aa25a).

- [`geo\tessellation\tessGetStatus`](../../docs/core_catalog/bindings/geo.lm2#L4727)

  Return the success or failure status. If tessTesselate fails (or will fail, e.g. after invalid data is passed to tessAddContour), this can indicate more specifically why. It can also be checked after tessAddContour to see whether to bail out early.

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessGetStatus(tess := input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:253](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L253) · [tesselator.h:257](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_491fe1e976dbd214).

- [`geo\tessellation\tessGetVertexCount`](../../docs/core_catalog/bindings/geo.lm2#L4771)

  tessGetVertexCount() - Returns number of vertices in the tesselated output.

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessGetVertexCount(tess := input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:229](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L229) · [tesselator.h:230](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_26428dc780dcabde).

- [`geo\tessellation\tessGetVertexIndices`](../../docs/core_catalog/bindings/geo.lm2#L4745)

  tessGetVertexIndices() - Returns pointer to first vertex index. Vertex indices can be used to map the generated vertices to the original vertices. Every point added using tessAddContour() will get a new index starting at 0. New vertices generated at the intersections of segments are assigned value TESS_UNDEF.

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessGetVertexIndices(tess := input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:235](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L235) · [tesselator.h:239](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_23b1ed6ae05fe9de).

- [`geo\tessellation\tessGetVertices`](../../docs/core_catalog/bindings/geo.lm2#L4755)

  tessGetVertices() - Returns pointer to first coordinate of first vertex.

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessGetVertices(tess := input_tess)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:232](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L232) · [tesselator.h:233](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_837d0492d29616a5).

- [`geo\tessellation\tessNewTess`](../../docs/core_catalog/bindings/geo.lm2#L4714)

  Example use:

  **Результат:** new tesselator object.

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessNewTess(alloc := input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:180](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L180) · [tesselator.h:193](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_0523c7767eee8e2b).

- [`geo\tessellation\tessSetOption`](../../docs/core_catalog/bindings/geo.lm2#L4678)

  tessSetOption() - Toggles optional tessellation parameters Parameters: option - one of TessOption value - 1 if enabled, 0 if disabled.

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessSetOption(tess := input_tess; option := input_option; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:210](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L210) · [tesselator.h:214](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_62ed488404da0ee2).

- [`geo\tessellation\tessTesselate`](../../docs/core_catalog/bindings/geo.lm2#L4702)

  tessTesselate() - tesselate contours. Parameters: tess - pointer to tesselator object. windingRule - winding rules used for tesselation, must be one of TessWindingRule. elementType - defines the tesselation result element type, must be one of TessElementType. polySize - defines maximum vertices per polygons if output is polygons. vertexSize - defines the number of coordinates in tesselation result vertex, must be 2 or 3. normal - defines the normal of the input contours, of null the normal is calculated automatically.

  **Результат:** 1 if succeed, 0 if failed (tessGetStatus can be used after to get a more
  specific failure status)

  **Форма вызова:**

  ```lm2
  geo\tessellation\libtess2\tessTesselate(tess := input_tess; windingRule := input_windingRule; elementType := input_elementType; polySize := input_polySize; vertexSize := input_vertexSize; normal := input_normal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tesselator.h:216](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L216) · [tesselator.h:227](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.md#method-capi_c8e1f5868b0f5b0f).

<a id="example-capi_91d3e09bf582cb8b"></a>
### Шаблон вызова: `geo\tessellation\tessGetElementCount`

Тесселяция треугольника (0,0), (1,0), (0,1) с получением одного треугольного элемента.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.TESStesselator: tess
        return: int
        run:
            return: geo\tessellation\tessGetElementCount(tess := tess)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `tess` | A live TESStesselator after tessAddContour with the three two-dimensional vertices and a successful tessTesselate using TESS_WINDING_ODD, TESS_POLYGONS, polySize=3 and vertexSize=2. |

Условия этого примера:

- Create the tessellator successfully and check tessTesselate returned 1 before reading output counts. Use the selected TESSreal layout and correct vertex stride.
- The tessellator owns generated vertex and index arrays. Keep it live while reading results and destroy it with tessDeleteTess.

Проверка ожидает нативный результат: `1`.

[Пример LMX](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.
