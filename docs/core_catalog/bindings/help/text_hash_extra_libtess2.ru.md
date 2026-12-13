# text_hash_extra:libtess2 — справка по методам

Закреплённая версия исходников: `1.0.3; pinned upstream commit`. Лицензия: SGI-B-2.0.

<a id="example"></a>
## Пример на LMX · `tessGetElementCount`

Зададим контур из вершин (0, 0), (1, 0), (0, 1). После успешного разбиения `tessTesselate` на многоугольники по три вершины узнаем число элементов.

```lm2
TriangleCount:
    @geo\tessellation\libtess2\TESStesselator: mesh
    return: int
    run:
        return: geo\tessellation\libtess2\tessGetElementCount(mesh)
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

**Форма вызова [`tessAddContour`](../geo.lm2#L5528):**

```lm2
geo\tessellation\libtess2\tessAddContour(input_tess input_size input_pointer input_stride input_count)
```

**Реализация C:** [tess.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-927)

Источник: [tesselator.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-200) · [Адаптер LMX: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5513) · [tesselator.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-208) · [Адаптер LMX: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5513) · [tesselator.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-207) · [Адаптер LMX: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5513) · [tesselator.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-205) · [Адаптер LMX: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5513) · [tesselator.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-204) · [Адаптер LMX: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5513) · [tesselator.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-206) · [Адаптер LMX: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5513) · [tesselator.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-203) · [Адаптер LMX: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5513)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:208 (libtess2: tessAddContour)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-208) · [Адаптер LMX: geo.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5513)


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

**Форма вызова [`tessDeleteTess`](../geo.lm2#L5649):**

```lm2
geo\tessellation\libtess2\tessDeleteTess(input_tess)
```

**Реализация C:** [tess.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-665)

Источник: [tesselator.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-195) · [Адаптер LMX: geo.lm2:5644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5644) · [tesselator.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-198) · [Адаптер LMX: geo.lm2:5644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5644) · [tesselator.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-197) · [Адаптер LMX: geo.lm2:5644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5644)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:198 (libtess2: tessDeleteTess)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-198) · [Адаптер LMX: geo.lm2:5644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5644)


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

**Форма вызова [`tessGetElementCount`](../geo.lm2#L5602):**

```lm2
geo\tessellation\libtess2\tessGetElementCount(input_tess)
```

**Реализация C:** [tess.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1119)

Источник: [tesselator.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-241) · [Адаптер LMX: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5595) · [tesselator.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-242) · [Адаптер LMX: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5595)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:242 (libtess2: tessGetElementCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-242) · [Адаптер LMX: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5595)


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

**Форма вызова [`tessGetElements`](../geo.lm2#L5620):**

```lm2
geo\tessellation\libtess2\tessGetElements(input_tess)
```

**Реализация C:** [tess.c:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1124)

Источник: [tesselator.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-244) · [Адаптер LMX: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5613) · [tesselator.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-245) · [Адаптер LMX: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5613)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:245 (libtess2: tessGetElements)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-245) · [Адаптер LMX: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5613)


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

**Форма вызова [`tessGetStatus`](../geo.lm2#L5591):**

```lm2
geo\tessellation\libtess2\tessGetStatus(input_tess)
```

**Реализация C:** [tess.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1129)

Источник: [tesselator.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-253) · [Адаптер LMX: geo.lm2:5582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5582) · [tesselator.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-257) · [Адаптер LMX: geo.lm2:5582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5582)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:257 (libtess2: tessGetStatus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-257) · [Адаптер LMX: geo.lm2:5582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5582)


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

**Форма вызова [`tessGetVertexCount`](../geo.lm2#L5609):**

```lm2
geo\tessellation\libtess2\tessGetVertexCount(input_tess)
```

<a id="worked-capi_26428dc780dcabde"></a>
**Пример на LMX · `tessGetVertexCount`**

Сравним результат `tessGetVertexCount` с порогом 16, включая саму границу.

```lm2
int:
    measured := geo\tessellation\libtess2\tessGetVertexCount(tess)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [tess.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1104)

Источник: [tesselator.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-229) · [Адаптер LMX: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5595) · [tesselator.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-230) · [Адаптер LMX: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5595)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:230 (libtess2: tessGetVertexCount)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-230) · [Адаптер LMX: geo.lm2:5595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5595)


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

**Форма вызова [`tessGetVertexIndices`](../geo.lm2#L5629):**

```lm2
geo\tessellation\libtess2\tessGetVertexIndices(input_tess)
```

**Реализация C:** [tess.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1114)

Источник: [tesselator.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-235) · [Адаптер LMX: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5613) · [tesselator.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-239) · [Адаптер LMX: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5613)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:239 (libtess2: tessGetVertexIndices)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-239) · [Адаптер LMX: geo.lm2:5613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5613)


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

**Форма вызова [`tessGetVertices`](../geo.lm2#L5640):**

```lm2
geo\tessellation\libtess2\tessGetVertices(input_tess)
```

**Реализация C:** [tess.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1109)

Источник: [tesselator.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-232) · [Адаптер LMX: geo.lm2:5633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5633) · [tesselator.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-233) · [Адаптер LMX: geo.lm2:5633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5633)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:233 (libtess2: tessGetVertices)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-233) · [Адаптер LMX: geo.lm2:5633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5633)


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

**Форма вызова [`tessNewTess`](../geo.lm2#L5577):**

```lm2
geo\tessellation\libtess2\tessNewTess(input_alloc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

tessNewTess() — Создает новый тесселатор.
Используйте tessDeleteTess(), чтобы удалить тесселятор.
parameter:
alloc — pointer на заполненную структуру TESSalloc или NULL для использования allocator на основе malloc по умолчанию.

</details>

**Реализация C:** [tess.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-601)

Источник: [tesselator.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-180) · [Адаптер LMX: geo.lm2:5570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5570) · [tesselator.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-193) · [Адаптер LMX: geo.lm2:5570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5570) · [tesselator.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-190) · [Адаптер LMX: geo.lm2:5570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5570)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:193 (libtess2: tessNewTess)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-193) · [Адаптер LMX: geo.lm2:5570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5570)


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

**Форма вызова [`tessSetOption`](../geo.lm2#L5543):**

```lm2
geo\tessellation\libtess2\tessSetOption(input_tess input_option input_value)
```

**Реализация C:** [tess.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-999)

Источник: [tesselator.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-210) · [Адаптер LMX: geo.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5533) · [tesselator.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-214) · [Адаптер LMX: geo.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5533) · [tesselator.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-212) · [Адаптер LMX: geo.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5533) · [tesselator.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-213) · [Адаптер LMX: geo.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5533)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:214 (libtess2: tessSetOption)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-214) · [Адаптер LMX: geo.lm2:5533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5533)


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

**Форма вызова [`tessTesselate`](../geo.lm2#L5565):**

```lm2
geo\tessellation\libtess2\tessTesselate(input_tess input_windingRule input_elementType input_polySize input_vertexSize input_normal)
```

<details>
<summary>Подробности из документации библиотеки</summary>

tessTesselate() — мозаичные контуры. parameter: tess — pointer на object тесселятора. windingRule — правила намотки, используемые для тесселяции, должны быть одним из TessWindingRule. elementType — определяет type элемента результата тесселяции, должен быть одним из TessElementType. polySize — определяет максимальное количество vertex на полигоны, если выходные данные представляют собой полигоны. vertexSize - определяет количество координат в vertex результата тесселяции, должно быть 2 или 3. нормальный - определяет нормаль входных контуров, при нулевом значении нормаль рассчитывается автоматически.

</details>

**Реализация C:** [tess.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1013)

Источник: [tesselator.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-216) · [Адаптер LMX: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5548) · [tesselator.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-227) · [Адаптер LMX: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5548) · [tesselator.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-220) · [Адаптер LMX: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5548) · [tesselator.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-223) · [Адаптер LMX: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5548) · [tesselator.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-221) · [Адаптер LMX: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5548) · [tesselator.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-218) · [Адаптер LMX: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5548) · [tesselator.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-222) · [Адаптер LMX: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5548) · [tesselator.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-219) · [Адаптер LMX: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5548)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Исходник C: tesselator.h:227 (libtess2: tessTesselate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FInclude%2Ftesselator.h&lang=ru#line-227) · [Адаптер LMX: geo.lm2:5548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-5548)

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
        [8]float: contour := [0, 0, 2, 0, 2, 2, 0, 2]
        @geo\tessellation\libtess2\TESStesselator: tess := geo\tessellation\tessNewTess(0)
        Standard\assert(tess != 0)
        geo\tessellation\tessAddContour(tess 2 @contour[0] 2 * sizeof(float) 4)
        Standard\assert(geo\tessellation\tessTesselate(tess LibTess2Native\oddWinding() LibTess2Native\polygonElements() 3 2 0))
        int: count := geo\tessellation\tessGetElementCount(tess)
        Standard\assert(count = 2)
        const: @float: vertices := geo\tessellation\tessGetVertices(tess)
        const: @int: indices := geo\tessellation\tessGetElements(tess)
        double: area := 0
        int: i := 0
        while: i < count
            int:
                a := indices[3 * i]
                b := indices[3 * i + 1]
                third := indices[3 * i + 2]
            Standard\assert(a != LibTess2Native\undefinedIndex() && b != LibTess2Native\undefinedIndex() && third != LibTess2Native\undefinedIndex())
            double:
                ux := vertices[2 * b] - vertices[2 * a]
                uy := vertices[2 * b + 1] - vertices[2 * a + 1]
                vx := vertices[2 * third] - vertices[2 * a]
                vy := vertices[2 * third + 1] - vertices[2 * a + 1]
            area := area + 0.5 * math\fabs(ux * vy - uy * vx)
            i := i + 1
        Standard\assert(math\fabs(area - 4) < 1e-6)
        geo\tessellation\tessDeleteTess(tess)
        Standard\puts("square triangulation = 2 triangles; total area = 4")
        return: 0
```

Получаем два треугольника. По их вершинам независимо вычисляем площади и проверяем, что сумма равна 4; затем освобождаем тесселятор.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.lm3&lang=ru&ref=main#line-1)
