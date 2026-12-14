# bundles_extra:cute_c2 — справка по методам

Закреплённая версия исходников: `1.10`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

<a id="example"></a>
## Пример на LMX · `c2CircletoCircle`

Два круга радиуса 1 имеют центры (0, 0) и (1, 0). Проверим, пересекаются ли они.

```lm2
OverlappingDiscs:
    first :geo\collision\cute_c2\c2Circle
    second :geo\collision\cute_c2\c2Circle
    return: int
    run:
        return: geo\collision\cute_c2\c2CircletoCircle(first second)
```

Расстояние между центрами равно 1, сумма радиусов равна 2. Результат 1 подтверждает пересечение.

[`c2CircletoCircle`](#method-capi_c7c06695b6a0cf60)

## Практические примеры

- [Найти глубину пересечения двух кругов](#scenario-more_systems_circle_contact)

## Примеры вызовов

[`c2CircletoCapsule`](#worked-capi_c819d89ca70b8a41) · [`c2Dot`](#worked-capi_88ea02d6ebf2df28) · [`c2Project`](#worked-capi_6ae29fa33ad71b6d)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_1f7619bffab42ace"></a>
## `c2AABBtoAABB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2AABB` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2AABB` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2AABBtoAABB ( c2AABB A , c2AABB B )
```

**Нативный результат:** `int`.

**Форма вызова [`c2AABBtoAABB`](../geo.lm2#L173):**

```lm2
geo\collision\cute_c2\c2AABBtoAABB(input_A input_B)
```

**Реализация в заголовке:** [cute_c2.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1376) · [Адаптер LMX: geo.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-166)

Источник: [cute_c2.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-289) · [Адаптер LMX: geo.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-166)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f7c8f917aa244f58"></a>
## `c2AABBtoAABBManifold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2AABB` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2AABB` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2AABBtoAABBManifold ( c2AABB A , c2AABB B , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2AABBtoAABBManifold`](../geo.lm2#L430):**

```lm2
geo\collision\cute_c2\c2AABBtoAABBManifold(input_A input_B input_m)
```

**Реализация в заголовке:** [cute_c2.h:1784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1784) · [Адаптер LMX: geo.lm2:422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-422)

Источник: [cute_c2.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-314) · [Адаптер LMX: geo.lm2:422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-422)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_caac0f126563c0df"></a>
## `c2AABBtoCapsule`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2AABB` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2Capsule` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2AABBtoCapsule ( c2AABB A , c2Capsule B )
```

**Нативный результат:** `int`.

**Форма вызова [`c2AABBtoCapsule`](../geo.lm2#L443):**

```lm2
geo\collision\cute_c2\c2AABBtoCapsule(input_A input_B)
```

**Реализация в заголовке:** [cute_c2.h:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1429) · [Адаптер LMX: geo.lm2:435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-435)

Источник: [cute_c2.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-290) · [Адаптер LMX: geo.lm2:435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-435)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2164ef3867deaa90"></a>
## `c2AABBtoCapsuleManifold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2AABB` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2Capsule` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2AABBtoCapsuleManifold ( c2AABB A , c2Capsule B , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2AABBtoCapsuleManifold`](../geo.lm2#L457):**

```lm2
geo\collision\cute_c2\c2AABBtoCapsuleManifold(input_A input_B input_m)
```

**Реализация в заголовке:** [cute_c2.h:1841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1841) · [Адаптер LMX: geo.lm2:448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-448)

Источник: [cute_c2.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-315) · [Адаптер LMX: geo.lm2:448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-448)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_e19f2804269d45a0"></a>
## `c2AABBtoPoly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2AABB` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `const: @c2Poly` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2AABBtoPoly ( c2AABB A , const c2Poly * B , const c2x * bx )
```

**Нативный результат:** `int`.

**Форма вызова [`c2AABBtoPoly`](../geo.lm2#L474):**

```lm2
geo\collision\cute_c2\c2AABBtoPoly(input_A input_B input_bx)
```

**Реализация в заголовке:** [cute_c2.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1447) · [Адаптер LMX: geo.lm2:462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-462)

Источник: [cute_c2.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-293) · [Адаптер LMX: geo.lm2:462](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-462)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_05fcbf54452de098"></a>
## `c2AABBtoPolyManifold`

Формирует c2Poly и использует c2PolytoPolyManifold.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2AABB` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `const: @c2Poly` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2AABBtoPolyManifold ( c2AABB A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2AABBtoPolyManifold`](../geo.lm2#L493):**

```lm2
geo\collision\cute_c2\c2AABBtoPolyManifold(input_A input_B input_bx input_m)
```

**Реализация в заголовке:** [cute_c2.h:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1932) · [Адаптер LMX: geo.lm2:479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-479)

Источник: [cute_c2.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1931) · [Адаптер LMX: geo.lm2:479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-479) · [cute_c2.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-318) · [Адаптер LMX: geo.lm2:479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-479)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b9a7de0b6dac141a"></a>
## `c2Absv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для преобразования, нормализации либо свёртки выбранной операцией. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Absv ( c2v a )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Absv`](../geo.lm2#L269):**

```lm2
geo\collision\cute_c2\c2Absv(input_a)
```

**Реализация в заголовке:** [cute_c2.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-474) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

Источник: [cute_c2.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-474) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ca799efe0a30c69f"></a>
## `c2Add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Первый двумерный векторный операнд. † |
| `b` | `c2v` | Второй двумерный векторный операнд. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Add ( c2v a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Add`](../geo.lm2#L334):**

```lm2
geo\collision\cute_c2\c2Add(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-462) · [Адаптер LMX: geo.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-328)

Источник: [cute_c2.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-462) · [Адаптер LMX: geo.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-328)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1b7869f7eba89ded"></a>
## `c2BBVerts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@c2v` | Буфер для четырёх угловых вершин прямоугольника с осями, параллельными координатным. † |
| `bb` | `@c2AABB` | Прямоугольник с осями, параллельными координатным, заданный минимальным и максимальным углами. † |

```c
C2_INLINE void c2BBVerts ( c2v * out , c2AABB * bb )
```

**Нативный результат:** `C2_INLINE void`.

**Форма вызова [`c2BBVerts`](../geo.lm2#L1065):**

```lm2
geo\collision\cute_c2\c2BBVerts(input_out input_bb)
```

**Реализация в заголовке:** [cute_c2.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-521) · [Адаптер LMX: geo.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1059)

Источник: [cute_c2.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-521) · [Адаптер LMX: geo.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1059)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_be2125befcecddff"></a>
## `c2CCW90`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для преобразования, нормализации либо свёртки выбранной операцией. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2CCW90 ( c2v a )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2CCW90`](../geo.lm2#L274):**

```lm2
geo\collision\cute_c2\c2CCW90(input_a)
```

**Реализация в заголовке:** [cute_c2.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-469) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

Источник: [cute_c2.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-469) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_52b77997513b0e97"></a>
## `c2CapsuletoCapsule`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Capsule` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2Capsule` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2CapsuletoCapsule ( c2Capsule A , c2Capsule B )
```

**Нативный результат:** `int`.

**Форма вызова [`c2CapsuletoCapsule`](../geo.lm2#L185):**

```lm2
geo\collision\cute_c2\c2CapsuletoCapsule(input_A input_B)
```

**Реализация в заголовке:** [cute_c2.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1435) · [Адаптер LMX: geo.lm2:178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-178)

Источник: [cute_c2.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-291) · [Адаптер LMX: geo.lm2:178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-178)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_576e713c2fcbef54"></a>
## `c2CapsuletoCapsuleManifold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Capsule` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2Capsule` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2CapsuletoCapsuleManifold ( c2Capsule A , c2Capsule B , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2CapsuletoCapsuleManifold`](../geo.lm2#L506):**

```lm2
geo\collision\cute_c2\c2CapsuletoCapsuleManifold(input_A input_B input_m)
```

**Реализация в заголовке:** [cute_c2.h:1852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1852) · [Адаптер LMX: geo.lm2:498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-498)

Источник: [cute_c2.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-316) · [Адаптер LMX: geo.lm2:498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-498)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1b96a912e50f5a2c"></a>
## `c2CapsuletoPoly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Capsule` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `const: @c2Poly` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2CapsuletoPoly ( c2Capsule A , const c2Poly * B , const c2x * bx )
```

**Нативный результат:** `int`.

**Форма вызова [`c2CapsuletoPoly`](../geo.lm2#L523):**

```lm2
geo\collision\cute_c2\c2CapsuletoPoly(input_A input_B input_bx)
```

**Реализация в заголовке:** [cute_c2.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1453) · [Адаптер LMX: geo.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-511)

Источник: [cute_c2.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-294) · [Адаптер LMX: geo.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-511)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_e243a2dbb850e17d"></a>
## `c2CapsuletoPolyManifold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Capsule` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `const: @c2Poly` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2CapsuletoPolyManifold ( c2Capsule A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2CapsuletoPolyManifold`](../geo.lm2#L541):**

```lm2
geo\collision\cute_c2\c2CapsuletoPolyManifold(input_A input_B input_bx input_m)
```

**Реализация в заголовке:** [cute_c2.h:2052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2052) · [Адаптер LMX: geo.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-528)

Источник: [cute_c2.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-319) · [Адаптер LMX: geo.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-528)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_055bc5d59d206cf4"></a>
## `c2CastRay`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Ray` | Луч с началом, направлением и максимальным параметром продвижения. † |
| `B` | `const: @` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательное преобразование многоугольника B из локальных координат в мировые; для прямоугольников, окружностей и капсул игнорируется, ноль выбирает тождественное преобразование. † |
| `typeB` | `C2_TYPE` | Признак вида фигуры, определяющий интерпретацию указателя B. † |
| `out` | `@c2Raycast` | Принимает параметр расстояния попадания луча и единичную нормаль поверхности в месте контакта. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2CastRay ( c2Ray A , const void * B , const c2x * bx , C2_TYPE typeB , c2Raycast * out )
```

**Нативный результат:** `int`.

**Форма вызова [`c2CastRay`](../geo.lm2#L710):**

```lm2
geo\collision\cute_c2\c2CastRay(input_A input_B input_bx input_typeB input_out)
```

**Реализация в заголовке:** [cute_c2.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-637) · [Адаптер LMX: geo.lm2:696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-696)

Источник: [cute_c2.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-429) · [Адаптер LMX: geo.lm2:696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-696)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1894ad112fcaaf21"></a>
## `c2CircletoAABB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Circle` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2AABB` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2CircletoAABB ( c2Circle A , c2AABB B )
```

**Нативный результат:** `int`.

**Форма вызова [`c2CircletoAABB`](../geo.lm2#L554):**

```lm2
geo\collision\cute_c2\c2CircletoAABB(input_A input_B)
```

**Реализация в заголовке:** [cute_c2.h:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1367) · [Адаптер LMX: geo.lm2:546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-546)

Источник: [cute_c2.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-287) · [Адаптер LMX: geo.lm2:546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-546)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_be428887cfa981cd"></a>
## `c2CircletoAABBManifold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Circle` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2AABB` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2CircletoAABBManifold ( c2Circle A , c2AABB B , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2CircletoAABBManifold`](../geo.lm2#L568):**

```lm2
geo\collision\cute_c2\c2CircletoAABBManifold(input_A input_B input_m)
```

**Реализация в заголовке:** [cute_c2.h:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1708) · [Адаптер LMX: geo.lm2:559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-559)

Источник: [cute_c2.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-312) · [Адаптер LMX: geo.lm2:559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-559)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c819d89ca70b8a41"></a>
## `c2CircletoCapsule`

См.: https://randygaul.github.io/math/collision-detection/2014/07/01/Distance-Point-to-Line-Segment.html.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Circle` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2Capsule` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2CircletoCapsule ( c2Circle A , c2Capsule B )
```

**Нативный результат:** `int`.

**Форма вызова [`c2CircletoCapsule`](../geo.lm2#L582):**

```lm2
geo\collision\cute_c2\c2CircletoCapsule(input_A input_B)
```

<a id="worked-capi_c819d89ca70b8a41"></a>
**Пример на LMX · `c2CircletoCapsule`**

Сверим ответ `c2CircletoCapsule` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := geo\collision\cute_c2\c2CircletoCapsule(A B)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация в заголовке:** [cute_c2.h:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1402) · [Адаптер LMX: geo.lm2:573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-573)

Источник: [cute_c2.h:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1401) · [Адаптер LMX: geo.lm2:573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-573) · [cute_c2.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-288) · [Адаптер LMX: geo.lm2:573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-573)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9906dc148100cb9c"></a>
## `c2CircletoCapsuleManifold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Circle` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2Capsule` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2CircletoCapsuleManifold ( c2Circle A , c2Capsule B , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2CircletoCapsuleManifold`](../geo.lm2#L596):**

```lm2
geo\collision\cute_c2\c2CircletoCapsuleManifold(input_A input_B input_m)
```

**Реализация в заголовке:** [cute_c2.h:1765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1765) · [Адаптер LMX: geo.lm2:587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-587)

Источник: [cute_c2.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-313) · [Адаптер LMX: geo.lm2:587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-587)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c7c06695b6a0cf60"></a>
## `c2CircletoCircle`

boolean обнаружение столкновений, эти версии работают быстрее, чем версии коллектора, но дают только результат YES/нет результата.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Circle` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2Circle` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2CircletoCircle ( c2Circle A , c2Circle B )
```

**Нативный результат:** `int`.

**Форма вызова [`c2CircletoCircle`](../geo.lm2#L198):**

```lm2
geo\collision\cute_c2\c2CircletoCircle(input_A input_B)
```

**Реализация в заголовке:** [cute_c2.h:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1358) · [Адаптер LMX: geo.lm2:190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-190)

Источник: [cute_c2.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-284) · [Адаптер LMX: geo.lm2:190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-190) · [cute_c2.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-286) · [Адаптер LMX: geo.lm2:190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-190)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)

<a id="scenario-more_systems_circle_contact"></a>
**Найти глубину пересечения двух кругов**

Два круга радиуса 1 стоят на расстоянии 1,5. Проверим пересечение и получим контакт: нормаль указывает направление раздвижения, глубина — величину наложения.

```lm3
include: "../bindings/geo.lm2"
include: "../bindings/standard.lm2"

MoreSystemsCircleContact:
    return: int
    run:
        geo\collision\cute_c2\c2Circle: a b
        contact :geo\collision\cute_c2\c2Manifold
        a\p\x := 0
        a\p\y := 0
        a\r := 1
        b\p\x := 1.5
        b\p\y := 0
        b\r := 1
        Standard\assert(geo\collision\cute_c2\c2CircletoCircle(a b))
        geo\collision\cute_c2\c2CircletoCircleManifold(a b @contact)
        Standard\assert(contact\count = 1 && contact\depths[0] > 0.49999 && contact\depths[0] < 0.50001)
        Standard\assert(contact\n\x > 0.99999 && contact\n\x < 1.00001 && contact\n\y = 0)
        b\p\x := 3
        Standard\assert(geo\collision\cute_c2\c2CircletoCircle(a b) = 0)
        Standard\puts("circle penetration = 0.5; moved circles are disjoint")
        return: 0
```

Глубина равна 0,5. После переноса второго центра в точку (3, 0) круги больше не пересекаются.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_circle_contact.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_circle_contact.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_61ba49f01970b4b9"></a>
## `c2CircletoCircleManifold`

создание многообразия. Эти function (обычно) медленнее, чем boolean версии, но вычисляют одну или две точки, представляющие плоскость контакта. Эта информация обычно необходима для разрешения и предотвращения столкновений фигур. Если конфликта не произошло, элемент счетчика структуры коллектора устанавливается на 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Circle` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `c2Circle` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2CircletoCircleManifold ( c2Circle A , c2Circle B , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2CircletoCircleManifold`](../geo.lm2#L612):**

```lm2
geo\collision\cute_c2\c2CircletoCircleManifold(input_A input_B input_m)
```

**Реализация в заголовке:** [cute_c2.h:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1691) · [Адаптер LMX: geo.lm2:601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-601)

Источник: [cute_c2.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-306) · [Адаптер LMX: geo.lm2:601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-601) · [cute_c2.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-311) · [Адаптер LMX: geo.lm2:601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-601)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7919335e68a0564b"></a>
## `c2CircletoPoly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Circle` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `const: @c2Poly` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2CircletoPoly ( c2Circle A , const c2Poly * B , const c2x * bx )
```

**Нативный результат:** `int`.

**Форма вызова [`c2CircletoPoly`](../geo.lm2#L629):**

```lm2
geo\collision\cute_c2\c2CircletoPoly(input_A input_B input_bx)
```

**Реализация в заголовке:** [cute_c2.h:1441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1441) · [Адаптер LMX: geo.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-617)

Источник: [cute_c2.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-292) · [Адаптер LMX: geo.lm2:617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-617)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4448a7849196aca6"></a>
## `c2CircletoPolyManifold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Circle` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `B` | `const: @c2Poly` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2CircletoPolyManifold ( c2Circle A , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2CircletoPolyManifold`](../geo.lm2#L647):**

```lm2
geo\collision\cute_c2\c2CircletoPolyManifold(input_A input_B input_bx input_m)
```

**Реализация в заголовке:** [cute_c2.h:1879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1879) · [Адаптер LMX: geo.lm2:634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-634)

Источник: [cute_c2.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-317) · [Адаптер LMX: geo.lm2:634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-634)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_bbeb0aef16e7b22b"></a>
## `c2Clampv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Вектор, координаты которого ограничиваются независимо. † |
| `lo` | `c2v` | Покомпонентные нижние границы разрешённого диапазона вектора. † |
| `hi` | `c2v` | Покомпонентные верхние границы разрешённого диапазона вектора. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Clampv ( c2v a , c2v lo , c2v hi )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Clampv`](../geo.lm2#L305):**

```lm2
geo\collision\cute_c2\c2Clampv(input_a input_lo input_hi)
```

**Реализация в заголовке:** [cute_c2.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-473) · [Адаптер LMX: geo.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-298)

Источник: [cute_c2.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-473) · [Адаптер LMX: geo.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-298)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4d9fc477aaf8834d"></a>
## `c2Collide`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `const: @` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `ax` | `const: @c2x` | Необязательное преобразование многоугольника A из локальных координат в мировые; для прямоугольников, окружностей и капсул игнорируется, ноль выбирает тождественное преобразование. † |
| `typeA` | `C2_TYPE` | Признак вида фигуры, определяющий интерпретацию указателя A. † |
| `B` | `const: @` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательное преобразование многоугольника B из локальных координат в мировые; для прямоугольников, окружностей и капсул игнорируется, ноль выбирает тождественное преобразование. † |
| `typeB` | `C2_TYPE` | Признак вида фигуры, определяющий интерпретацию указателя B. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2Collide ( const void * A , const c2x * ax , C2_TYPE typeA , const void * B , const c2x * bx , C2_TYPE typeB , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2Collide`](../geo.lm2#L987):**

```lm2
geo\collision\cute_c2\c2Collide(input_A input_ax input_typeA input_B input_bx input_typeB input_m)
```

**Реализация в заголовке:** [cute_c2.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-589) · [Адаптер LMX: geo.lm2:968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-968)

Источник: [cute_c2.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-428) · [Адаптер LMX: geo.lm2:968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-968)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2a2e753ef9aa55f9"></a>
## `c2Collided`

Общие процедуры обнаружения коллизий, полезные для игр, которые хотят использовать некоторый полиморфизм для написания более общего кода. Внутренне вызывает различные вышеуказанные function. Для AABB/кругов/капсул ax и bx игнорируются. Для полигонов ax и bx могут определять трансформации модели в мир (только для полигонов) или быть NULL для тождественных преобразований.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `const: @` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `ax` | `const: @c2x` | Необязательное преобразование многоугольника A из локальных координат в мировые; для прямоугольников, окружностей и капсул игнорируется, ноль выбирает тождественное преобразование. † |
| `typeA` | `C2_TYPE` | Признак вида фигуры, определяющий интерпретацию указателя A. † |
| `B` | `const: @` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательное преобразование многоугольника B из локальных координат в мировые; для прямоугольников, окружностей и капсул игнорируется, ноль выбирает тождественное преобразование. † |
| `typeB` | `C2_TYPE` | Признак вида фигуры, определяющий интерпретацию указателя B. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2Collided ( const void * A , const c2x * ax , C2_TYPE typeA , const void * B , const c2x * bx , C2_TYPE typeB )
```

**Нативный результат:** `int`.

**Форма вызова [`c2Collided`](../geo.lm2#L1014):**

```lm2
geo\collision\cute_c2\c2Collided(input_A input_ax input_typeA input_B input_bx input_typeB)
```

**Реализация в заголовке:** [cute_c2.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-536) · [Адаптер LMX: geo.lm2:992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-992)

Источник: [cute_c2.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-423) · [Адаптер LMX: geo.lm2:992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-992) · [cute_c2.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-427) · [Адаптер LMX: geo.lm2:992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-992)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ac7997858a16472"></a>
## `c2Det2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Первый двумерный векторный операнд. † |
| `b` | `c2v` | Второй двумерный векторный операнд. † |

**Тип результата LMX:** `float`.

```c
C2_INLINE float c2Det2 ( c2v a , c2v b )
```

**Нативный результат:** `C2_INLINE float`.

**Форма вызова [`c2Det2`](../geo.lm2#L368):**

```lm2
geo\collision\cute_c2\c2Det2(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-470) · [Адаптер LMX: geo.lm2:362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-362)

Источник: [cute_c2.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-470) · [Адаптер LMX: geo.lm2:362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-362)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_12ddcb4e56d43fc9"></a>
## `c2Dist`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `c2h` | Граница полуплоскости, заданная нормалью и знаковым смещением от начала координат. † |
| `p` | `c2v` | Точка для расчёта знакового расстояния либо проекции на границу. † |

**Тип результата LMX:** `float`.

```c
C2_INLINE float c2Dist ( c2h h , c2v p )
```

**Нативный результат:** `C2_INLINE float`.

**Форма вызова [`c2Dist`](../geo.lm2#L751):**

```lm2
geo\collision\cute_c2\c2Dist(input_h input_p)
```

**Реализация в заголовке:** [cute_c2.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-515) · [Адаптер LMX: geo.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-744)

Источник: [cute_c2.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-515) · [Адаптер LMX: geo.lm2:744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-744)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c81faf46273d02a5"></a>
## `c2Div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для деления либо умножения на скаляр. † |
| `b` | `float` | Скалярный делитель обеих координат вектора. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Div ( c2v a , float b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Div`](../geo.lm2#L840):**

```lm2
geo\collision\cute_c2\c2Div(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-467) · [Адаптер LMX: geo.lm2:833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-833)

Источник: [cute_c2.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-467) · [Адаптер LMX: geo.lm2:833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-833)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_88ea02d6ebf2df28"></a>
## `c2Dot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Первый двумерный векторный операнд. † |
| `b` | `c2v` | Второй двумерный векторный операнд. † |

**Тип результата LMX:** `float`.

```c
C2_INLINE float c2Dot ( c2v a , c2v b )
```

**Нативный результат:** `C2_INLINE float`.

**Форма вызова [`c2Dot`](../geo.lm2#L374):**

```lm2
geo\collision\cute_c2\c2Dot(input_a input_b)
```

<a id="worked-capi_88ea02d6ebf2df28"></a>
**Пример на LMX · `c2Dot`**

Измерим отклонение результата `c2Dot` от опорного значения `reference`.

```lm2
float: observed := geo\collision\cute_c2\c2Dot(a b), difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация в заголовке:** [cute_c2.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-464) · [Адаптер LMX: geo.lm2:362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-362)

Источник: [cute_c2.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-464) · [Адаптер LMX: geo.lm2:362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-362)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ceb1872dc84d7b0"></a>
## `c2GJK`

Это расширенная function, предназначенная для людей, которые знают, что делают.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `const: @` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `typeA` | `C2_TYPE` | Признак вида фигуры, определяющий интерпретацию указателя A. † |
| `ax_ptr` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры A в общее пространство проверки столкновений. † |
| `B` | `const: @` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `typeB` | `C2_TYPE` | Признак вида фигуры, определяющий интерпретацию указателя B. † |
| `bx_ptr` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |
| `outA` | `@c2v` | Необязательная цель для ближайшей точки фигуры A. † |
| `outB` | `@c2v` | Необязательная цель для ближайшей точки фигуры B. † |
| `use_radius` | `int` | Ненулевое значение учитывает радиус окружностей и капсул при расчёте расстояния либо контакта. † |
| `iterations` | `@int` | Необязательная цель для числа выполненных итераций GJK. † |
| `cache` | `@c2GJKCache` | Входной и выходной кеш симплекса с индексами опорных точек и метриками для повторных запросов расстояния. † |

**Тип результата LMX:** `float`.

```c
CUTE_C2_API float c2GJK ( const void * A , C2_TYPE typeA , const c2x * ax_ptr , const void * B , C2_TYPE typeB , const c2x * bx_ptr , c2v * outA , c2v * outB , int use_radius , int * iterations , c2GJKCache * cache )
```

**Нативный результат:** `float`.

**Форма вызова [`c2GJK`](../geo.lm2#L963):**

```lm2
geo\collision\cute_c2\c2GJK(input_A input_typeA input_ax_ptr input_B input_typeB input_bx_ptr input_outA input_outB input_use_radius input_iterations input_cache)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Запускает алгоритм GJK для поиска ближайших точек, возвращает расстояние между ближайшими точками.
outA и outB могут быть NULL, в этом случае возвращается только расстояние. ax_ptr и bx_ptr могут быть NULL и представлять локальные преобразования мира для фигур A и B соответственно.
use_radius будет применять радиусы для капсул и кругов (если установлено значение false, сферы рассматриваются как точки, а капсулы — как сегменты линий, т. е. лучи). parameter cache
должен быть NULL, так как он предназначен только для расширенного использования (если вы не знаете, что делаете, используйте его). итерации — необязательный parameter.

важное замечание:
function GJK чувствительна к крупным фигурам, поскольку внутри нее вычисляются значения площади со знаком. `c2GJK` в cute c2 называется по-разному, поэтому постарайтесь убедиться, что все ваши формы столкновений не являются гигантскими. Например, постарайтесь, чтобы объем всех ваших фигур был меньше 100.0f. Если вам нужны большие формы, вам следует использовать крошечную геометрию столкновений для всех симпатичных function c2 и просто отображать геометрию на экране больше, увеличивая ее масштаб.

</details>

**Реализация в заголовке:** [cute_c2.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-901) · [Адаптер LMX: geo.lm2:933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-933)

Источник: [cute_c2.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-342) · [Адаптер LMX: geo.lm2:933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-933) · [cute_c2.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-358) · [Адаптер LMX: geo.lm2:933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-933)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b2f7e81014b74b83"></a>
## `c2Hmax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для преобразования, нормализации либо свёртки выбранной операцией. † |

**Тип результата LMX:** `float`.

```c
C2_INLINE float c2Hmax ( c2v a )
```

**Нативный результат:** `C2_INLINE float`.

**Форма вызова [`c2Hmax`](../geo.lm2#L314):**

```lm2
geo\collision\cute_c2\c2Hmax(input_a)
```

**Реализация в заголовке:** [cute_c2.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-476) · [Адаптер LMX: geo.lm2:309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-309)

Источник: [cute_c2.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-476) · [Адаптер LMX: geo.lm2:309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-309)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c6cde31c783ab631"></a>
## `c2Hmin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для преобразования, нормализации либо свёртки выбранной операцией. † |

**Тип результата LMX:** `float`.

```c
C2_INLINE float c2Hmin ( c2v a )
```

**Нативный результат:** `C2_INLINE float`.

**Форма вызова [`c2Hmin`](../geo.lm2#L319):**

```lm2
geo\collision\cute_c2\c2Hmin(input_a)
```

**Реализация в заголовке:** [cute_c2.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-475) · [Адаптер LMX: geo.lm2:309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-309)

Источник: [cute_c2.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-475) · [Адаптер LMX: geo.lm2:309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-309)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3e522ed6e3d77237"></a>
## `c2Hull`

Вычисляет двумерную выпуклую оболочку. Ничего не будет делать, если подано менее двух вертов. Если указано более C2_MAX_POLYGON_VERTS, дополнительные параметры игнорируются.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `verts` | `@c2v` | Входной и выходной массив вершин, переставляемый для представления выпуклой оболочки. † |
| `count` | `int` | Число вершин в переданном массиве многоугольника. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2Hull ( c2v * verts , int count )
```

**Нативный результат:** `int`.

**Форма вызова [`c2Hull`](../geo.lm2#L1054):**

```lm2
geo\collision\cute_c2\c2Hull(input_verts input_count)
```

**Реализация в заголовке:** [cute_c2.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1195) · [Адаптер LMX: geo.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1045)

Источник: [cute_c2.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-415) · [Адаптер LMX: geo.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1045) · [cute_c2.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-417) · [Адаптер LMX: geo.lm2:1045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1045)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_eadfeede3e68a243"></a>
## `c2Inflate`

Надувание формы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `shape` | `@` | Изменяемая фигура столкновения для увеличения либо уменьшения. † |
| `type` | `C2_TYPE` | Признак вида фигуры, выбирающий способ увеличения. † |
| `skin_factor` | `float` | Знаковое расстояние, добавляемое к радиусу либо опорным границам фигуры. † |

```c
CUTE_C2_API void c2Inflate ( void * shape , C2_TYPE type , float skin_factor )
```

**Нативный результат:** `void`.

**Форма вызова [`c2Inflate`](../geo.lm2#L1040):**

```lm2
geo\collision\cute_c2\c2Inflate(input_shape input_type input_skin_factor)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это полезно для численного увеличения или уменьшения многогранника. Например, при вызове function времени воздействия может быть полезно использовать фигуру немного меньшего размера. Затем, как только обе формы будут перемещены в момент удара, можно создать многообразие столкновений из немного больших (и теперь перекрывающихся) фигур.

Важное примечание. Раздувание фигуры с острыми углами может привести к резкому смещению этих углов.
Сдувание фигуры позволяет избежать этой проблемы, но сдувание очень маленькой фигуры может перевернуть ее.
плоскости и в результате получается нечто, что больше не является выпуклым. Обязательно выберите подходящий скин-фактор, например 1.0e-6f.

</details>

**Реализация в заголовке:** [cute_c2.h:1326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1326) · [Адаптер LMX: geo.lm2:1031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1031)

Источник: [cute_c2.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-401) · [Адаптер LMX: geo.lm2:1031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1031) · [cute_c2.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-413) · [Адаптер LMX: geo.lm2:1031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1031)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b021649bf645ab0c"></a>
## `c2Intersect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Один конец отрезка, пересекающего границу отсечения. † |
| `b` | `c2v` | Один конец отрезка, пересекающего границу отсечения. † |
| `da` | `float` | Знаковое расстояние конца a до границы. † |
| `db` | `float` | Знаковое расстояние конца b до границы. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Intersect ( c2v a , c2v b , float da , float db )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Intersect`](../geo.lm2#L828):**

```lm2
geo\collision\cute_c2\c2Intersect(input_a input_b input_da input_db)
```

**Реализация в заголовке:** [cute_c2.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-519) · [Адаптер LMX: geo.lm2:819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-819)

Источник: [cute_c2.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-519) · [Адаптер LMX: geo.lm2:819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-819)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5ba1c9535dcd7c18"></a>
## `c2Len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для преобразования, нормализации либо свёртки выбранной операцией. † |

**Тип результата LMX:** `float`.

```c
C2_INLINE float c2Len ( c2v a )
```

**Нативный результат:** `C2_INLINE float`.

**Форма вызова [`c2Len`](../geo.lm2#L324):**

```lm2
geo\collision\cute_c2\c2Len(input_a)
```

**Реализация в заголовке:** [cute_c2.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-477) · [Адаптер LMX: geo.lm2:309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-309)

Источник: [cute_c2.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-477) · [Адаптер LMX: geo.lm2:309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-309)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_49359d19b3e9c8d1"></a>
## `c2Lerp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Первый двумерный векторный операнд. † |
| `b` | `c2v` | Второй двумерный векторный операнд. † |
| `t` | `float` | Доля интерполяции: 0 выбирает a, 1 выбирает b. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Lerp ( c2v a , c2v b , float t )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Lerp`](../geo.lm2#L814):**

```lm2
geo\collision\cute_c2\c2Lerp(input_a input_b input_t)
```

**Реализация в заголовке:** [cute_c2.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-481) · [Адаптер LMX: geo.lm2:806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-806)

Источник: [cute_c2.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-481) · [Адаптер LMX: geo.lm2:806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-806)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0905d734027bce8c"></a>
## `c2MakePoly`

запускает c2Hull и c2Norms, предполагает, что для p->verts и p->count установлены действительные значения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@c2Poly` | Входной и выходной многоугольник, переданные вершины которого преобразуются в выпуклую оболочку с нормалями рёбер. † |

```c
CUTE_C2_API void c2MakePoly ( c2Poly * p )
```

**Нативный результат:** `void`.

**Форма вызова [`c2MakePoly`](../geo.lm2#L1150):**

```lm2
geo\collision\cute_c2\c2MakePoly(input_p)
```

**Реализация в заголовке:** [cute_c2.h:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1261) · [Адаптер LMX: geo.lm2:1145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1145)

Источник: [cute_c2.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-420) · [Адаптер LMX: geo.lm2:1145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1145) · [cute_c2.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-421) · [Адаптер LMX: geo.lm2:1145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1145)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_870fb96f32e3cd08"></a>
## `c2Maxv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Первый двумерный векторный операнд. † |
| `b` | `c2v` | Второй двумерный векторный операнд. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Maxv ( c2v a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Maxv`](../geo.lm2#L340):**

```lm2
geo\collision\cute_c2\c2Maxv(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-472) · [Адаптер LMX: geo.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-328)

Источник: [cute_c2.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-472) · [Адаптер LMX: geo.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-328)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_cdc81af6b117d57a"></a>
## `c2Minv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Первый двумерный векторный операнд. † |
| `b` | `c2v` | Второй двумерный векторный операнд. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Minv ( c2v a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Minv`](../geo.lm2#L346):**

```lm2
geo\collision\cute_c2\c2Minv(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-471) · [Адаптер LMX: geo.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-328)

Источник: [cute_c2.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-471) · [Адаптер LMX: geo.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-328)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b0e6e39224bd9ad0"></a>
## `c2Mulmm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2m` | матрица 2×2; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2m` | Правый матричный множитель. † |

**Тип результата LMX:** `c2m`.

```c
C2_INLINE c2m c2Mulmm ( c2m a , c2m b )
```

**Нативный результат:** `C2_INLINE c2m`.

**Форма вызова [`c2Mulmm`](../geo.lm2#L220):**

```lm2
geo\collision\cute_c2\c2Mulmm(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-502) · [Адаптер LMX: geo.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-214)

Источник: [cute_c2.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-502) · [Адаптер LMX: geo.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-214)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_17a42b77ed2e75aa"></a>
## `c2MulmmT`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2m` | матрица 2×2; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2m` | Правый матричный множитель. † |

**Тип результата LMX:** `c2m`.

```c
C2_INLINE c2m c2MulmmT ( c2m a , c2m b )
```

**Нативный результат:** `C2_INLINE c2m`.

**Форма вызова [`c2MulmmT`](../geo.lm2#L226):**

```lm2
geo\collision\cute_c2\c2MulmmT(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-503) · [Адаптер LMX: geo.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-214)

Источник: [cute_c2.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-503) · [Адаптер LMX: geo.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-214)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_306c0ae98c8c896a"></a>
## `c2Mulmv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2m` | матрица 2×2; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2v` | Преобразуемый вектор. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Mulmv ( c2m a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Mulmv`](../geo.lm2#L763):**

```lm2
geo\collision\cute_c2\c2Mulmv(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-500) · [Адаптер LMX: geo.lm2:756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-756)

Источник: [cute_c2.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-500) · [Адаптер LMX: geo.lm2:756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-756)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_cc3917f65799ab84"></a>
## `c2MulmvT`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2m` | матрица 2×2; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2v` | Преобразуемый вектор. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2MulmvT ( c2m a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2MulmvT`](../geo.lm2#L769):**

```lm2
geo\collision\cute_c2\c2MulmvT(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-501) · [Адаптер LMX: geo.lm2:756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-756)

Источник: [cute_c2.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-501) · [Адаптер LMX: geo.lm2:756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-756)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3bea752901c588eb"></a>
## `c2Mulrr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2r` | Поворот, представленный синусом и косинусом; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2r` | Правый множитель поворота. † |

**Тип результата LMX:** `c2r`.

```c
C2_INLINE c2r c2Mulrr ( c2r a , c2r b )
```

**Нативный результат:** `C2_INLINE c2r`.

**Форма вызова [`c2Mulrr`](../geo.lm2#L238):**

```lm2
geo\collision\cute_c2\c2Mulrr(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-497) · [Адаптер LMX: geo.lm2:231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-231)

Источник: [cute_c2.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-497) · [Адаптер LMX: geo.lm2:231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-231)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_641d7d6099c28a85"></a>
## `c2MulrrT`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2r` | Поворот, представленный синусом и косинусом; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2r` | Правый множитель поворота. † |

**Тип результата LMX:** `c2r`.

```c
C2_INLINE c2r c2MulrrT ( c2r a , c2r b )
```

**Нативный результат:** `C2_INLINE c2r`.

**Форма вызова [`c2MulrrT`](../geo.lm2#L245):**

```lm2
geo\collision\cute_c2\c2MulrrT(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-498) · [Адаптер LMX: geo.lm2:231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-231)

Источник: [cute_c2.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-498) · [Адаптер LMX: geo.lm2:231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-231)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_316a29dcf84e3ee7"></a>
## `c2Mulrv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2r` | Поворот, представленный синусом и косинусом; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2v` | Преобразуемый вектор. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Mulrv ( c2r a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Mulrv`](../geo.lm2#L782):**

```lm2
geo\collision\cute_c2\c2Mulrv(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-495) · [Адаптер LMX: geo.lm2:774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-774)

Источник: [cute_c2.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-495) · [Адаптер LMX: geo.lm2:774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-774)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3eaeb4232e4f10c3"></a>
## `c2MulrvT`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2r` | Поворот, представленный синусом и косинусом; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2v` | Преобразуемый вектор. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2MulrvT ( c2r a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2MulrvT`](../geo.lm2#L789):**

```lm2
geo\collision\cute_c2\c2MulrvT(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-496) · [Адаптер LMX: geo.lm2:774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-774)

Источник: [cute_c2.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-496) · [Адаптер LMX: geo.lm2:774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-774)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_131a5aea0bf81ac8"></a>
## `c2Mulvs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для деления либо умножения на скаляр. † |
| `b` | `float` | Скалярный множитель обеих координат вектора. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Mulvs ( c2v a , float b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Mulvs`](../geo.lm2#L846):**

```lm2
geo\collision\cute_c2\c2Mulvs(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-465) · [Адаптер LMX: geo.lm2:833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-833)

Источник: [cute_c2.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-465) · [Адаптер LMX: geo.lm2:833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-833)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0ea98f9859ae4f14"></a>
## `c2Mulvv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Первый двумерный векторный операнд. † |
| `b` | `c2v` | Второй двумерный векторный операнд. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Mulvv ( c2v a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Mulvv`](../geo.lm2#L352):**

```lm2
geo\collision\cute_c2\c2Mulvv(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-466) · [Адаптер LMX: geo.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-328)

Источник: [cute_c2.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-466) · [Адаптер LMX: geo.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-328)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f865084132de49d5"></a>
## `c2Mulxh`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2x` | Жёсткое преобразование с поворотом и переносом; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2h` | Преобразуемая граница полуплоскости. † |

**Тип результата LMX:** `c2h`.

```c
C2_INLINE c2h c2Mulxh ( c2x a , c2h b )
```

**Нативный результат:** `C2_INLINE c2h`.

**Форма вызова [`c2Mulxh`](../geo.lm2#L870):**

```lm2
geo\collision\cute_c2\c2Mulxh(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-517) · [Адаптер LMX: geo.lm2:862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-862)

Источник: [cute_c2.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-517) · [Адаптер LMX: geo.lm2:862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-862)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_26270bc9116224df"></a>
## `c2MulxhT`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2x` | Жёсткое преобразование с поворотом и переносом; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2h` | Преобразуемая граница полуплоскости. † |

**Тип результата LMX:** `c2h`.

```c
C2_INLINE c2h c2MulxhT ( c2x a , c2h b )
```

**Нативный результат:** `C2_INLINE c2h`.

**Форма вызова [`c2MulxhT`](../geo.lm2#L877):**

```lm2
geo\collision\cute_c2\c2MulxhT(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-518) · [Адаптер LMX: geo.lm2:862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-862)

Источник: [cute_c2.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-518) · [Адаптер LMX: geo.lm2:862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-862)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_be6ea5534d175035"></a>
## `c2Mulxv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2x` | Жёсткое преобразование с поворотом и переносом; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2v` | Преобразуемый вектор. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Mulxv ( c2x a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Mulxv`](../geo.lm2#L890):**

```lm2
geo\collision\cute_c2\c2Mulxv(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-507) · [Адаптер LMX: geo.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-882)

Источник: [cute_c2.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-507) · [Адаптер LMX: geo.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-882)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_cd7217af35070468"></a>
## `c2MulxvT`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2x` | Жёсткое преобразование с поворотом и переносом; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2v` | Преобразуемый вектор. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2MulxvT ( c2x a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2MulxvT`](../geo.lm2#L897):**

```lm2
geo\collision\cute_c2\c2MulxvT(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-508) · [Адаптер LMX: geo.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-882)

Источник: [cute_c2.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-508) · [Адаптер LMX: geo.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-882)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f3fdfcd919f841f5"></a>
## `c2Mulxx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2x` | Жёсткое преобразование с поворотом и переносом; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2x` | Правый множитель жёсткого преобразования. † |

**Тип результата LMX:** `c2x`.

```c
C2_INLINE c2x c2Mulxx ( c2x a , c2x b )
```

**Нативный результат:** `C2_INLINE c2x`.

**Форма вызова [`c2Mulxx`](../geo.lm2#L386):**

```lm2
geo\collision\cute_c2\c2Mulxx(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-509) · [Адаптер LMX: geo.lm2:379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-379)

Источник: [cute_c2.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-509) · [Адаптер LMX: geo.lm2:379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-379)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5b04858576c94dd6"></a>
## `c2MulxxT`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2x` | Жёсткое преобразование с поворотом и переносом; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T. † |
| `b` | `c2x` | Правый множитель жёсткого преобразования. † |

**Тип результата LMX:** `c2x`.

```c
C2_INLINE c2x c2MulxxT ( c2x a , c2x b )
```

**Нативный результат:** `C2_INLINE c2x`.

**Форма вызова [`c2MulxxT`](../geo.lm2#L393):**

```lm2
geo\collision\cute_c2\c2MulxxT(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-510) · [Адаптер LMX: geo.lm2:379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-379)

Источник: [cute_c2.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-510) · [Адаптер LMX: geo.lm2:379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-379)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d3e4b43f5bf1ba24"></a>
## `c2Neg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для преобразования, нормализации либо свёртки выбранной операцией. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Neg ( c2v a )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Neg`](../geo.lm2#L279):**

```lm2
geo\collision\cute_c2\c2Neg(input_a)
```

**Реализация в заголовке:** [cute_c2.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-480) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

Источник: [cute_c2.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-480) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1179e64d6de84967"></a>
## `c2Norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для преобразования, нормализации либо свёртки выбранной операцией. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Norm ( c2v a )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Norm`](../geo.lm2#L284):**

```lm2
geo\collision\cute_c2\c2Norm(input_a)
```

**Реализация в заголовке:** [cute_c2.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-478) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

Источник: [cute_c2.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-478) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3cca7066ae2f56b0"></a>
## `c2Norms`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `verts` | `@c2v` | Упорядоченные вершины многоугольника для расчёта нормалей рёбер. † |
| `norms` | `@c2v` | Выходной массив для одной нормали на ребро многоугольника. † |
| `count` | `int` | Число вершин в переданном массиве многоугольника. † |

```c
CUTE_C2_API void c2Norms ( c2v * verts , c2v * norms , int count )
```

**Нативный результат:** `void`.

**Форма вызова [`c2Norms`](../geo.lm2#L1077):**

```lm2
geo\collision\cute_c2\c2Norms(input_verts input_norms input_count)
```

**Реализация в заголовке:** [cute_c2.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1250) · [Адаптер LMX: geo.lm2:1070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1070)

Источник: [cute_c2.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-418) · [Адаптер LMX: geo.lm2:1070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1070)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1d00b18f9f17d0a9"></a>
## `c2Origin`

полупространственные операции

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `c2h` | Граница полуплоскости, заданная нормалью и знаковым смещением от начала координат. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Origin ( c2h h )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Origin`](../geo.lm2#L209):**

```lm2
geo\collision\cute_c2\c2Origin(input_h)
```

**Реализация в заголовке:** [cute_c2.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-514) · [Адаптер LMX: geo.lm2:203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-203)

Источник: [cute_c2.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-513) · [Адаптер LMX: geo.lm2:203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-203) · [cute_c2.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-514) · [Адаптер LMX: geo.lm2:203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-203)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a050842712e1f701"></a>
## `c2Parallel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Первый двумерный векторный операнд. † |
| `b` | `c2v` | Второй двумерный векторный операнд. † |
| `kTol` | `float` | Покомпонентный допуск после приведения векторов к одинаковой длине. † |

**Тип результата LMX:** `int`.

```c
C2_INLINE int c2Parallel ( c2v a , c2v b , float kTol )
```

**Нативный результат:** `C2_INLINE int`.

**Форма вызова [`c2Parallel`](../geo.lm2#L802):**

```lm2
geo\collision\cute_c2\c2Parallel(input_a input_b input_kTol)
```

**Реализация в заголовке:** [cute_c2.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-482) · [Адаптер LMX: geo.lm2:794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-794)

Источник: [cute_c2.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-482) · [Адаптер LMX: geo.lm2:794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-794)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a3a0c33938ca43e7"></a>
## `c2PolytoPoly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `const: @c2Poly` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `ax` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры A в общее пространство проверки столкновений. † |
| `B` | `const: @c2Poly` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2PolytoPoly ( const c2Poly * A , const c2x * ax , const c2Poly * B , const c2x * bx )
```

**Нативный результат:** `int`.

**Форма вызова [`c2PolytoPoly`](../geo.lm2#L1097):**

```lm2
geo\collision\cute_c2\c2PolytoPoly(input_A input_ax input_B input_bx)
```

**Реализация в заголовке:** [cute_c2.h:1459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1459) · [Адаптер LMX: geo.lm2:1082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1082)

Источник: [cute_c2.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-295) · [Адаптер LMX: geo.lm2:1082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1082)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a31968e15b3df06d"></a>
## `c2PolytoPolyManifold`

Полный обзор алгоритма см. в лекции Дирка Грегориуса 2013 GDC  по теореме о разделяющей оси. Краткое описание: Испытание A на гранях B, испытание B на гранях A. Определить опорную и инцидентную формы (обозначенные r и i соответственно). Определить опорную грань как ось минимального проникновения. Найти падающую грань, которая наиболее антинормальна. Обрезать инцидентную грань по боковым плоскостям эталонной грани. Сохранять все точки позади эталонной грани.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `const: @c2Poly` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `ax` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры A в общее пространство проверки столкновений. † |
| `B` | `const: @c2Poly` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |
| `m` | `@c2Manifold` | Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B. † |

```c
CUTE_C2_API void c2PolytoPolyManifold ( const c2Poly * A , const c2x * ax , const c2Poly * B , const c2x * bx , c2Manifold * m )
```

**Нативный результат:** `void`.

**Форма вызова [`c2PolytoPolyManifold`](../geo.lm2#L1122):**

```lm2
geo\collision\cute_c2\c2PolytoPolyManifold(input_A input_ax input_B input_bx input_m)
```

**Реализация в заголовке:** [cute_c2.h:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2195) · [Адаптер LMX: geo.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1102)

Источник: [cute_c2.h:2187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-2187) · [Адаптер LMX: geo.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1102) · [cute_c2.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-320) · [Адаптер LMX: geo.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1102)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6ae29fa33ad71b6d"></a>
## `c2Project`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h` | `c2h` | Граница полуплоскости, заданная нормалью и знаковым смещением от начала координат. † |
| `p` | `c2v` | Точка для расчёта знакового расстояния либо проекции на границу. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Project ( c2h h , c2v p )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Project`](../geo.lm2#L740):**

```lm2
geo\collision\cute_c2\c2Project(input_h input_p)
```

<a id="worked-capi_6ae29fa33ad71b6d"></a>
**Пример на LMX · `c2Project`**

Соберём входные данные для `c2Project` в одном описании метода.

```lm2
ReadC2Project:
    h :geo\collision\cute_c2\c2h
    p :geo\collision\cute_c2\c2v
    return: geo\collision\cute_c2\c2v
    run:
        return: geo\collision\cute_c2\c2Project(h p)
```

При вызове `run` получим значение типа `c2v`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [cute_c2.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-516) · [Адаптер LMX: geo.lm2:733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-733)

Источник: [cute_c2.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-516) · [Адаптер LMX: geo.lm2:733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-733)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_47d8caef8e09a0e3"></a>
## `c2RaytoAABB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Ray` | Луч с началом, направлением и максимальным параметром продвижения. † |
| `B` | `c2AABB` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `out` | `@c2Raycast` | Принимает параметр расстояния попадания луча и единичную нормаль поверхности в месте контакта. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2RaytoAABB ( c2Ray A , c2AABB B , c2Raycast * out )
```

**Нативный результат:** `int`.

**Форма вызова [`c2RaytoAABB`](../geo.lm2#L661):**

```lm2
geo\collision\cute_c2\c2RaytoAABB(input_A input_B input_out)
```

**Реализация в заголовке:** [cute_c2.h:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1502) · [Адаптер LMX: geo.lm2:652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-652)

Источник: [cute_c2.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-302) · [Адаптер LMX: geo.lm2:652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-652)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_22e87aaee1258a76"></a>
## `c2RaytoCapsule`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Ray` | Луч с началом, направлением и максимальным параметром продвижения. † |
| `B` | `c2Capsule` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `out` | `@c2Raycast` | Принимает параметр расстояния попадания луча и единичную нормаль поверхности в месте контакта. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2RaytoCapsule ( c2Ray A , c2Capsule B , c2Raycast * out )
```

**Нативный результат:** `int`.

**Форма вызова [`c2RaytoCapsule`](../geo.lm2#L675):**

```lm2
geo\collision\cute_c2\c2RaytoCapsule(input_A input_B input_out)
```

**Реализация в заголовке:** [cute_c2.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1581) · [Адаптер LMX: geo.lm2:666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-666)

Источник: [cute_c2.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-303) · [Адаптер LMX: geo.lm2:666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-666)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6e06e5206151a291"></a>
## `c2RaytoCircle`

Вывод операций с лучами помещается в структуру c2Raycast, которая представляет местоположение попадания луча. параметр out не содержит значимой информации, если эти функции возвращают 0

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Ray` | Луч с началом, направлением и максимальным параметром продвижения. † |
| `B` | `c2Circle` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `out` | `@c2Raycast` | Принимает параметр расстояния попадания луча и единичную нормаль поверхности в месте контакта. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2RaytoCircle ( c2Ray A , c2Circle B , c2Raycast * out )
```

**Нативный результат:** `int`.

**Форма вызова [`c2RaytoCircle`](../geo.lm2#L691):**

```lm2
geo\collision\cute_c2\c2RaytoCircle(input_A input_B input_out)
```

**Реализация в заголовке:** [cute_c2.h:1465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1465) · [Адаптер LMX: geo.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-680)

Источник: [cute_c2.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-297) · [Адаптер LMX: geo.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-680) · [cute_c2.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-301) · [Адаптер LMX: geo.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-680)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_734348796b887bfd"></a>
## `c2RaytoPoly`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `c2Ray` | Луч с началом, направлением и максимальным параметром продвижения. † |
| `B` | `const: @c2Poly` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `bx_ptr` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |
| `out` | `@c2Raycast` | Принимает параметр расстояния попадания луча и единичную нормаль поверхности в месте контакта. † |

**Тип результата LMX:** `int`.

```c
CUTE_C2_API int c2RaytoPoly ( c2Ray A , const c2Poly * B , const c2x * bx_ptr , c2Raycast * out )
```

**Нативный результат:** `int`.

**Форма вызова [`c2RaytoPoly`](../geo.lm2#L728):**

```lm2
geo\collision\cute_c2\c2RaytoPoly(input_A input_B input_bx_ptr input_out)
```

**Реализация в заголовке:** [cute_c2.h:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1654) · [Адаптер LMX: geo.lm2:715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-715)

Источник: [cute_c2.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-304) · [Адаптер LMX: geo.lm2:715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-715)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c8d948d0d4b2b826"></a>
## `c2Rot`

ротация

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `radians` | `float` | Угол поворота, измеренный в радианах. † |

**Тип результата LMX:** `c2r`.

```c
C2_INLINE c2r c2Rot ( float radians )
```

**Нативный результат:** `C2_INLINE c2r`.

**Форма вызова [`c2Rot`](../geo.lm2#L404):**

```lm2
geo\collision\cute_c2\c2Rot(input_radians)
```

**Реализация в заголовке:** [cute_c2.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-491) · [Адаптер LMX: geo.lm2:398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-398)

Источник: [cute_c2.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-490) · [Адаптер LMX: geo.lm2:398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-398) · [cute_c2.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-491) · [Адаптер LMX: geo.lm2:398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-398)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_63e02f002374c80d"></a>
## `c2RotIdentity`

### Аргументы

Без аргументов.

**Тип результата LMX:** `c2r`.

```c
C2_INLINE c2r c2RotIdentity ( void )
```

**Нативный результат:** `C2_INLINE c2r`.

**Форма вызова [`c2RotIdentity`](../geo.lm2#L1131):**

```lm2
geo\collision\cute_c2\c2RotIdentity()
```

**Реализация в заголовке:** [cute_c2.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-492) · [Адаптер LMX: geo.lm2:1126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1126)

Источник: [cute_c2.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-492) · [Адаптер LMX: geo.lm2:1126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1126)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d7e47d1318d6199b"></a>
## `c2RotX`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c2r` | Поворот, представленный синусом и косинусом. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2RotX ( c2r r )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2RotX`](../geo.lm2#L254):**

```lm2
geo\collision\cute_c2\c2RotX(input_r)
```

**Реализация в заголовке:** [cute_c2.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-493) · [Адаптер LMX: geo.lm2:249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-249)

Источник: [cute_c2.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-493) · [Адаптер LMX: geo.lm2:249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-249)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ffd0c710f631085c"></a>
## `c2RotY`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `c2r` | Поворот, представленный синусом и косинусом. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2RotY ( c2r r )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2RotY`](../geo.lm2#L259):**

```lm2
geo\collision\cute_c2\c2RotY(input_r)
```

**Реализация в заголовке:** [cute_c2.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-494) · [Адаптер LMX: geo.lm2:249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-249)

Источник: [cute_c2.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-494) · [Адаптер LMX: geo.lm2:249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-249)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_521b2a5c55901219"></a>
## `c2SafeNorm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для преобразования, нормализации либо свёртки выбранной операцией. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2SafeNorm ( c2v a )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2SafeNorm`](../geo.lm2#L289):**

```lm2
geo\collision\cute_c2\c2SafeNorm(input_a)
```

**Реализация в заголовке:** [cute_c2.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-479) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

Источник: [cute_c2.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-479) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_208a01a5937e2dae"></a>
## `c2SinCos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `radians` | `float` | Угол поворота, измеренный в радианах. † |
| `s` | `@float` | Принимает синус переданного угла. † |
| `c` | `@float` | Принимает косинус переданного угла. † |

```c
C2_INLINE void c2SinCos ( float radians , float * s , float * c )
```

**Нативный результат:** `C2_INLINE void`.

**Форма вызова [`c2SinCos`](../geo.lm2#L1026):**

```lm2
geo\collision\cute_c2\c2SinCos(input_radians input_s input_c)
```

**Реализация в заголовке:** [cute_c2.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-447) · [Адаптер LMX: geo.lm2:1019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1019)

Источник: [cute_c2.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-447) · [Адаптер LMX: geo.lm2:1019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1019)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_ca6aa26a754ed7ef"></a>
## `c2Skew`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Двумерный вектор для преобразования, нормализации либо свёртки выбранной операцией. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Skew ( c2v a )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Skew`](../geo.lm2#L294):**

```lm2
geo\collision\cute_c2\c2Skew(input_a)
```

**Реализация в заголовке:** [cute_c2.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-468) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

Источник: [cute_c2.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-468) · [Адаптер LMX: geo.lm2:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-264)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2b4562bc06015fea"></a>
## `c2Sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c2v` | Первый двумерный векторный операнд. † |
| `b` | `c2v` | Второй двумерный векторный операнд. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2Sub ( c2v a , c2v b )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2Sub`](../geo.lm2#L358):**

```lm2
geo\collision\cute_c2\c2Sub(input_a input_b)
```

**Реализация в заголовке:** [cute_c2.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-463) · [Адаптер LMX: geo.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-328)

Источник: [cute_c2.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-463) · [Адаптер LMX: geo.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-328)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4702357cd5335eb2"></a>
## `c2TOI`

Это расширенная function, предназначенная для людей, которые знают, что делают.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `A` | `const: @` | Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника. † |
| `typeA` | `C2_TYPE` | Признак вида фигуры, определяющий интерпретацию указателя A. † |
| `ax_ptr` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры A в общее пространство проверки столкновений. † |
| `vA` | `c2v` | Линейное перемещение фигуры A за нормированный интервал движения. † |
| `B` | `const: @` | Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры. † |
| `typeB` | `C2_TYPE` | Признак вида фигуры, определяющий интерпретацию указателя B. † |
| `bx_ptr` | `const: @c2x` | Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений. † |
| `vB` | `c2v` | Линейное перемещение фигуры B за нормированный интервал движения. † |
| `use_radius` | `int` | Ненулевое значение учитывает радиус окружностей и капсул при расчёте расстояния либо контакта. † |

**Тип результата LMX:** `c2TOIResult`.

```c
CUTE_C2_API c2TOIResult c2TOI ( const void * A , C2_TYPE typeA , const c2x * ax_ptr , c2v vA , const void * B , C2_TYPE typeB , const c2x * bx_ptr , c2v vB , int use_radius )
```

**Нативный результат:** `c2TOIResult`.

**Форма вызова [`c2TOI`](../geo.lm2#L928):**

```lm2
geo\collision\cute_c2\c2TOI(input_A input_typeA input_ax_ptr input_vA input_B input_typeB input_bx_ptr input_vB input_use_radius)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычисляет время удара формы A и формы B. Скорость каждой формы определяется vA и vB соответственно. Фигурам *не* разрешено вращаться с течением времени.

Предполагается, что скорость представляет собой изменение движения с момента времени 0 до времени 1, поэтому return value будет числом от 0 до 1. Чтобы переместить каждую фигуру в конфликтующую конфигурацию, умножьте vA и vB на return value. ax_ptr и bx_ptr являются дополнительными parameter для преобразования каждой фигуры и обычно используются для многоугольных фигур для преобразования из модели в мировое пространство.

Установите для них значение NULL, чтобы представить преобразования идентичности. итерации — необязательный parameter. use_radius будет применять радиусы для капсул и кругов (если установлено значение false, сферы рассматриваются как точки, а капсулы — как сегменты линий, т. е. лучи).

важное замечание:
function c2TOI можно использовать для реализации "swept character controller", но сделать это может быть сложно. Допустим, мы вычисляем время удара с помощью `c2TOI`, перемещаем фигуры к моменту удара и корректируем скорость, обнуляя скорость вдоль нормали к поверхности.
Если мы затем снова вызовем `c2TOI`, это потерпит неудачу, поскольку будет считаться, что фигуры начинаются с конфликтующей конфигурации. Существует множество приемов, позволяющих обойти эту проблему, и
все они предполагают предоставление передышки следующему вызову `c2TOI`. Рекомендуется использовать некоторые варианты следующего алгоритма:

1. Позвоните в c2TOI.
2. Переместите фигуры в TOI.
3. . Слегка увеличьте размер одной или обеих фигур, чтобы они пересекались.
Цель состоит в том, чтобы сделать фигуры пересекающимися численно, но не визуально.
Другой вариант — вызвать c2TOI со слегка спущенными формами.
Дополнительную информацию см. в function `c2Inflate`.
4. Вычислите коллектор столкновений между завышенными фигурами (например, используйте c2PolytoPolyManifold).
5. Аккуратно раздвиньте фигуры. Это даст следующему вызову c2TOI некоторую передышку.

</details>

**Реализация в заголовке:** [cute_c2.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-1088) · [Адаптер LMX: geo.lm2:902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-902)

Источник: [cute_c2.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-370) · [Адаптер LMX: geo.lm2:902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-902) · [cute_c2.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-399) · [Адаптер LMX: geo.lm2:902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-902)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_a57e3a1f847aca53"></a>
## `c2Transform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `c2v` | Вектор переноса создаваемого жёсткого преобразования. † |
| `radians` | `float` | Угол поворота, измеренный в радианах. † |

**Тип результата LMX:** `c2x`.

```c
C2_INLINE c2x c2Transform ( c2v p , float radians )
```

**Нативный результат:** `C2_INLINE c2x`.

**Форма вызова [`c2Transform`](../geo.lm2#L857):**

```lm2
geo\collision\cute_c2\c2Transform(input_p input_radians)
```

**Реализация в заголовке:** [cute_c2.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-511) · [Адаптер LMX: geo.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-850)

Источник: [cute_c2.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-511) · [Адаптер LMX: geo.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-850)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c53f564f8928f7a7"></a>
## `c2V`

Остальные function в части, содержащей только заголовок, предназначены для внутреннего использования и используют личные соглашения об именах автора. Рекомендуется использовать собственную математическую библиотеку вместо встроенной в cute_c2, но для тех, кому интересно или интересно попробовать ее, вот подробности:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | Горизонтальная координата создаваемого вектора. † |
| `y` | `float` | Вертикальная координата создаваемого вектора. † |

**Тип результата LMX:** `c2v`.

```c
C2_INLINE c2v c2V ( float x , float y )
```

**Нативный результат:** `C2_INLINE c2v`.

**Форма вызова [`c2V`](../geo.lm2#L417):**

```lm2
geo\collision\cute_c2\c2V(input_x input_y)
```

<details>
<summary>Подробности из документации библиотеки</summary>

function Mul используются для выполнения умножения. x означает преобразование, v означает вектор, s означает скаляр, r означает вращение, h означает полупространство, а T означает транспонирование. Например, c2MulxvT означает «умножить преобразование на вектор и транспонировать преобразование».

векторные операции

</details>

**Реализация в заголовке:** [cute_c2.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-461) · [Адаптер LMX: geo.lm2:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-408)

Источник: [cute_c2.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-450) · [Адаптер LMX: geo.lm2:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-408) · [cute_c2.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-461) · [Адаптер LMX: geo.lm2:408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-408)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_114e3c20083ecd0c"></a>
## `c2xIdentity`

трансформировать операции

### Аргументы

Без аргументов.

**Тип результата LMX:** `c2x`.

```c
C2_INLINE c2x c2xIdentity ( void )
```

**Нативный результат:** `C2_INLINE c2x`.

**Форма вызова [`c2xIdentity`](../geo.lm2#L1140):**

```lm2
geo\collision\cute_c2\c2xIdentity()
```

**Реализация в заголовке:** [cute_c2.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-506) · [Адаптер LMX: geo.lm2:1134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1134)

Источник: [cute_c2.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-505) · [Адаптер LMX: geo.lm2:1134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1134) · [cute_c2.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=ru#line-506) · [Адаптер LMX: geo.lm2:1134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1134)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: cute_c2](https://github.com/RandyGaul/cute_headers)
