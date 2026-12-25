# text_hash_extra:libtess2 — справка по методам

Закреплённая версия исходников: `1.0.3; pinned upstream commit`. Лицензия: SGI-B-2.0.

<a id="example"></a>
## Пример на LMX · `tessGetElementCount`

Зададим контур из вершин (0, 0), (1, 0), (0, 1). После успешного разбиения `tessTesselate` на многоугольники по три вершины узнаем число элементов.

```lm2
TriangleCount:
    mesh :@geo.tessellation\libtess2\TESStesselator
    return: int
    run:
        return: geo.tessellation\libtess2\tessGetElementCount(mesh)
```

Контур сам является треугольником. В результате один элемент, хотя вершин три.

[`tessGetElementCount`](#method-capi_91d3e09bf582cb8b)

## Практические примеры

- [Разбиение квадрата на треугольники](#scenario-more_science_square_triangulation)

## Примеры вызовов

[`tessGetVertexCount`](#worked-capi_26428dc780dcabde)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_978eb2430789b8f5"></a>
## `tessAddContour`

tessAddContour() — добавляет контур для мозаики. type координат vertex предполагается TESSreal. parameter: tess — pointer на object тесселятора. размер - количество координат на vertex. Должен быть 2 или 3. pointer - pointer на первую координату первой vertex array. stride — определяет offset в byte между последовательными vertex. count - количество vertex в контуре.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Pointer на tessellator object. |
| `size` | `int` | Число coordinates на vertex; должно быть 2 или 3. |
| `pointer` | `const: @` | Pointer на первую coordinate первого vertex в array. |
| `stride` | `int` | Offset в bytes между последовательными vertices. |
| `count` | `int` | Число vertices в contour. |

```c
void tessAddContour ( TESStesselator * tess , int size , const void * pointer , int stride , int count )
```

**Нативный результат:** `void`.

**Форма вызова [`tessAddContour`](../geo.lm2#L5353):**

```lm2
geo.tessellation\libtess2\tessAddContour(input_tess input_size input_pointer input_stride input_count)
```

**Реализация C:** [tess.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-927)

Источник: [tesselator.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-200) · [LMX adapter: geo.lm2:5338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5338) · [tesselator.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-208) · [LMX adapter: geo.lm2:5338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5338) · [tesselator.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-207) · [LMX adapter: geo.lm2:5338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5338) · [tesselator.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-205) · [LMX adapter: geo.lm2:5338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5338) · [tesselator.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-204) · [LMX adapter: geo.lm2:5338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5338) · [tesselator.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-206) · [LMX adapter: geo.lm2:5338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5338) · [tesselator.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-203) · [LMX adapter: geo.lm2:5338](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5338)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)


<a id="method-capi_5e43d201f0e80eea"></a>
## `tessDeleteTess`

tessDeleteTess() — удаляет тесселятор. parameter: tess - pointer на удаляемый object тесселятора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Pointer на удаляемый tessellator object. |

```c
void tessDeleteTess ( TESStesselator * tess )
```

**Нативный результат:** `void`.

**Форма вызова [`tessDeleteTess`](../geo.lm2#L5474):**

```lm2
geo.tessellation\libtess2\tessDeleteTess(input_tess)
```

**Реализация C:** [tess.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-665)

Источник: [tesselator.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-195) · [LMX adapter: geo.lm2:5469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5469) · [tesselator.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-198) · [LMX adapter: geo.lm2:5469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5469) · [tesselator.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-197) · [LMX adapter: geo.lm2:5469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5469)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)


<a id="method-capi_91d3e09bf582cb8b"></a>
## `tessGetElementCount`

tessGetElementCount() — возвращает количество элементов в мозаичном выводе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции. † |

**Тип результата LMX:** `int`.

```c
int tessGetElementCount ( TESStesselator * tess )
```

**Нативный результат:** `int`.

**Форма вызова [`tessGetElementCount`](../geo.lm2#L5427):**

```lm2
geo.tessellation\libtess2\tessGetElementCount(input_tess)
```

**Реализация C:** [tess.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1119)

Источник: [tesselator.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-241) · [LMX adapter: geo.lm2:5420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5420) · [tesselator.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-242) · [LMX adapter: geo.lm2:5420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5420)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)


<a id="method-capi_79947d17440aa25a"></a>
## `tessGetElements`

tessGetElements() — возвращает pointer на первый элемент.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции. † |

**Тип результата LMX:** `const: @TESSindex`.

```c
const TESSindex * tessGetElements ( TESStesselator * tess )
```

**Нативный результат:** `const TESSindex *`.

**Форма вызова [`tessGetElements`](../geo.lm2#L5445):**

```lm2
geo.tessellation\libtess2\tessGetElements(input_tess)
```

**Реализация C:** [tess.c:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1124)

Источник: [tesselator.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-244) · [LMX adapter: geo.lm2:5438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5438) · [tesselator.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-245) · [LMX adapter: geo.lm2:5438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5438)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)


<a id="method-capi_491fe1e976dbd214"></a>
## `tessGetStatus`

Верните статус успеха или неудачи. Если tessTesselate дает сбой (или произойдет сбой, например, после передачи неверных данных в tessAddContour), это может более конкретно указать причину. Его также можно проверить после tessAddContour, чтобы узнать, нужно ли выходить из системы досрочно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции. † |

**Тип результата LMX:** `TESSstatus`.

```c
TESSstatus tessGetStatus ( TESStesselator * tess )
```

**Нативный результат:** `TESSstatus`.

**Форма вызова [`tessGetStatus`](../geo.lm2#L5416):**

```lm2
geo.tessellation\libtess2\tessGetStatus(input_tess)
```

**Реализация C:** [tess.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1129)

Источник: [tesselator.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-253) · [LMX adapter: geo.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5407) · [tesselator.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-257) · [LMX adapter: geo.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5407)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)


<a id="method-capi_26428dc780dcabde"></a>
## `tessGetVertexCount`

tessGetVertexCount() — возвращает количество vertex в мозаичном выводе.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции. † |

**Тип результата LMX:** `int`.

```c
int tessGetVertexCount ( TESStesselator * tess )
```

**Нативный результат:** `int`.

**Форма вызова [`tessGetVertexCount`](../geo.lm2#L5434):**

```lm2
geo.tessellation\libtess2\tessGetVertexCount(input_tess)
```

<a id="worked-capi_26428dc780dcabde"></a>
**Пример на LMX · `tessGetVertexCount`**

Сравним результат `tessGetVertexCount` с порогом 16, включая саму границу.

```lm2
int:
    measured := geo.tessellation\libtess2\tessGetVertexCount(tess)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [tess.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1104)

Источник: [tesselator.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-229) · [LMX adapter: geo.lm2:5420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5420) · [tesselator.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-230) · [LMX adapter: geo.lm2:5420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5420)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)


<a id="method-capi_23b1ed6ae05fe9de"></a>
## `tessGetVertexIndices`

tessGetVertexIndices() — возвращает pointer на index первой vertex. index vertex можно использовать для сопоставления сгенерированных vertex с исходными vertex. Каждая точка, добавленная с помощью tessAddContour(), получит новый index, начинающийся с 0. Новым vertex, сгенерированным на пересечениях отрезков, присваивается значение TESS_UNDEF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции. † |

**Тип результата LMX:** `const: @TESSindex`.

```c
const TESSindex * tessGetVertexIndices ( TESStesselator * tess )
```

**Нативный результат:** `const TESSindex *`.

**Форма вызова [`tessGetVertexIndices`](../geo.lm2#L5454):**

```lm2
geo.tessellation\libtess2\tessGetVertexIndices(input_tess)
```

**Реализация C:** [tess.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1114)

Источник: [tesselator.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-235) · [LMX adapter: geo.lm2:5438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5438) · [tesselator.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-239) · [LMX adapter: geo.lm2:5438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5438)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)


<a id="method-capi_837d0492d29616a5"></a>
## `tessGetVertices`

tessGetVertices() — Возвращает pointer на первую координату первой vertex.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции. † |

**Тип результата LMX:** `const: @TESSreal`.

```c
const TESSreal * tessGetVertices ( TESStesselator * tess )
```

**Нативный результат:** `const TESSreal *`.

**Форма вызова [`tessGetVertices`](../geo.lm2#L5465):**

```lm2
geo.tessellation\libtess2\tessGetVertices(input_tess)
```

**Реализация C:** [tess.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1109)

Источник: [tesselator.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-232) · [LMX adapter: geo.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5458) · [tesselator.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-233) · [LMX adapter: geo.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5458)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)


<a id="method-capi_0523c7767eee8e2b"></a>
## `tessNewTess`

Пример использования:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alloc` | `@TESSalloc` | Pointer на заполненную struct TESSalloc либо NULL для default allocator на основе malloc. |

**Тип результата LMX:** `@TESStesselator`.

```c
TESStesselator * tessNewTess ( TESSalloc * alloc )
```

**Результат:** новый object тесселятора.

**Форма вызова [`tessNewTess`](../geo.lm2#L5402):**

```lm2
geo.tessellation\libtess2\tessNewTess(input_alloc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

tessNewTess() — Создает новый тесселатор.
Используйте tessDeleteTess(), чтобы удалить тесселятор.
parameter:
alloc — pointer на заполненную структуру TESSalloc или NULL для использования allocator на основе malloc по умолчанию.

</details>

**Реализация C:** [tess.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-601)

Источник: [tesselator.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-180) · [LMX adapter: geo.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5395) · [tesselator.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-193) · [LMX adapter: geo.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5395) · [tesselator.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-190) · [LMX adapter: geo.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5395)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)


<a id="method-capi_62ed488404da0ee2"></a>
## `tessSetOption`

tessSetOption() — переключает дополнительные parameter тесселяции. parameter: option — одно из значений TessOption — 1, если включено, 0, если отключено.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции. † |
| `option` | `int` | Одно из значений TessOption. |
| `value` | `int` | 1 — включено, 0 — выключено. |

```c
void tessSetOption ( TESStesselator * tess , int option , int value )
```

**Нативный результат:** `void`.

**Форма вызова [`tessSetOption`](../geo.lm2#L5368):**

```lm2
geo.tessellation\libtess2\tessSetOption(input_tess input_option input_value)
```

**Реализация C:** [tess.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-999)

Источник: [tesselator.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-210) · [LMX adapter: geo.lm2:5358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5358) · [tesselator.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-214) · [LMX adapter: geo.lm2:5358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5358) · [tesselator.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-212) · [LMX adapter: geo.lm2:5358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5358) · [tesselator.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-213) · [LMX adapter: geo.lm2:5358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5358)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)


<a id="method-capi_c8e1f5868b0f5b0f"></a>
## `tessTesselate`

tessTesselate() — мозаичные контуры. parameter: tess — pointer на object тесселятора. windingRule — правила намотки, используемые для тесселяции, должны быть одним из TessWindingRule. elementType — определяет type элемента результата тесселяции, должен быть одним из TessElementType. polySize — определяет максимальное количество vertex на полигоны, если выходные данные представляют собой полигоны. vertexSize - определяет количество координат в vertex результата тесселяции, должно быть 2 или 3. нормальный - определяет нормаль входных контуров, при нулевом значении нормаль рассчитывается автоматически.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Pointer на tessellator object. |
| `windingRule` | `int` | Winding rule для tessellation; одно из значений TessWindingRule. |
| `elementType` | `int` | Тип элемента результата tessellation; одно из значений TessElementType. |
| `polySize` | `int` | Максимальное число vertices на polygon, если output состоит из polygons. |
| `vertexSize` | `int` | Число coordinates в vertex результата tessellation; должно быть 2 или 3. |
| `normal` | `const: @TESSreal` | Normal входных contours; при null normal вычисляется автоматически. |

**Тип результата LMX:** `int`.

```c
int tessTesselate ( TESStesselator * tess , int windingRule , int elementType , int polySize , int vertexSize , const TESSreal * normal )
```

**Результат:** 1 в случае успеха, 0 в случае неудачи (tessGetStatus можно использовать после, чтобы получить более конкретный статус ошибки)

**Форма вызова [`tessTesselate`](../geo.lm2#L5390):**

```lm2
geo.tessellation\libtess2\tessTesselate(input_tess input_windingRule input_elementType input_polySize input_vertexSize input_normal)
```

<details>
<summary>Подробности из документации библиотеки</summary>

tessTesselate() — мозаичные контуры. parameter: tess — pointer на object тесселятора. windingRule — правила намотки, используемые для тесселяции, должны быть одним из TessWindingRule. elementType — определяет type элемента результата тесселяции, должен быть одним из TessElementType. polySize — определяет максимальное количество vertex на полигоны, если выходные данные представляют собой полигоны. vertexSize - определяет количество координат в vertex результата тесселяции, должно быть 2 или 3. нормальный - определяет нормаль входных контуров, при нулевом значении нормаль рассчитывается автоматически.

</details>

**Реализация C:** [tess.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1013)

Источник: [tesselator.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-216) · [LMX adapter: geo.lm2:5373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5373) · [tesselator.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-227) · [LMX adapter: geo.lm2:5373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5373) · [tesselator.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-220) · [LMX adapter: geo.lm2:5373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5373) · [tesselator.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-223) · [LMX adapter: geo.lm2:5373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5373) · [tesselator.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-221) · [LMX adapter: geo.lm2:5373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5373) · [tesselator.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-218) · [LMX adapter: geo.lm2:5373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5373) · [tesselator.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-222) · [LMX adapter: geo.lm2:5373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5373) · [tesselator.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-219) · [LMX adapter: geo.lm2:5373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5373)

[По теме: Как collision detection находит пересечения, а triangulation делит контуры](../../../../html/read.html?doc=html/reading/collisions.ru.md&lang=ru)

<a id="scenario-more_science_square_triangulation"></a>
**Разбиение квадрата на треугольники**

Передадим контур квадрата площадью 4 тесселятору и запросим треугольники. Тесселяция превращает контур в набор простых граней для рисования или расчётов.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"
include: "../bindings/extensions/text_hash_extra_libtess2.lm2"

SquareTriangulation:
    return: int
    run:
        contour :[8]float [0, 0, 2, 0, 2, 2, 0, 2]
        tess :@geo.tessellation\libtess2\TESStesselator geo.tessellation\tessNewTess(0)
        standard.assert(tess != 0)
        geo.tessellation\tessAddContour(tess 2 @contour[0] 2 * sizeof(float) 4)
        standard.assert(geo.tessellation\tessTesselate(tess text_hash_extra_libtess2.oddWinding() text_hash_extra_libtess2.polygonElements() 3 2 0))
        count :int geo.tessellation\tessGetElementCount(tess)
        standard.assert(count = 2)
        const: vertices :@float geo.tessellation\tessGetVertices(tess)
        const: indices :@int geo.tessellation\tessGetElements(tess)
        area :double 0
        i :int 0
        while: i < count
            int:
                a := indices[3 * i]
                b := indices[3 * i + 1]
                third := indices[3 * i + 2]
            standard.assert(a != text_hash_extra_libtess2.undefinedIndex() && b != text_hash_extra_libtess2.undefinedIndex() && third != text_hash_extra_libtess2.undefinedIndex())
            double:
                ux := vertices[2 * b] - vertices[2 * a]
                uy := vertices[2 * b + 1] - vertices[2 * a + 1]
                vx := vertices[2 * third] - vertices[2 * a]
                vy := vertices[2 * third + 1] - vertices[2 * a + 1]
            area := area + 0.5 * math.fabs(ux * vy - uy * vx)
            i := i + 1
        standard.assert(math.fabs(area - 4) < 1e-6)
        geo.tessellation\tessDeleteTess(tess)
        standard.puts("square triangulation = 2 triangles; total area = 4")
        return: 0
```

Получаем два треугольника. По их вершинам независимо вычисляем площади и проверяем, что сумма равна 4; затем освобождаем тесселятор.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.lm3&lang=ru&ref=main#line-1)
