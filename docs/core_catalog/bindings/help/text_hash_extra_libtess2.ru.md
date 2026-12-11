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
| `pointer` | `const_void_ptr` | Pointer на первую coordinate первого vertex в array. |
| `stride` | `int` | Offset в bytes между последовательными vertices. |
| `count` | `int` | Число vertices в contour. |

```c
void tessAddContour ( TESStesselator * tess , int size , const void * pointer , int stride , int count )
```

**Нативный результат:** `void`.

**Форма вызова [`tessAddContour`](../geo.lm2#L5543):**

```lm2
geo\tessellation\libtess2\tessAddContour(input_tess input_size input_pointer input_stride input_count)
```

**Реализация C:** [tess.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-927)

Источник: [tesselator.h:200](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L200) · [tesselator.h:208](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208) · [tesselator.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L207) · [tesselator.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L205) · [tesselator.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L204) · [tesselator.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L206) · [tesselator.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L203)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessAddContour](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L208)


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

**Форма вызова [`tessDeleteTess`](../geo.lm2#L5661):**

```lm2
geo\tessellation\libtess2\tessDeleteTess(input_tess)
```

**Реализация C:** [tess.c:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-665)

Источник: [tesselator.h:195](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L195) · [tesselator.h:198](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198) · [tesselator.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L197)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessDeleteTess](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L198)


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

**Форма вызова [`tessGetElementCount`](../geo.lm2#L5618):**

```lm2
geo\tessellation\libtess2\tessGetElementCount(input_tess)
```

**Реализация C:** [tess.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1119)

Источник: [tesselator.h:241](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L241) · [tesselator.h:242](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetElementCount](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L242)


<a id="method-capi_79947d17440aa25a"></a>
## `tessGetElements`

tessGetElements() — возвращает pointer на первый элемент.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции. † |

**Тип результата LMX:** `@const_TESSindex`.

```c
const TESSindex * tessGetElements ( TESStesselator * tess )
```

**Нативный результат:** `const TESSindex *`.

**Форма вызова [`tessGetElements`](../geo.lm2#L5634):**

```lm2
geo\tessellation\libtess2\tessGetElements(input_tess)
```

**Реализация C:** [tess.c:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1124)

Источник: [tesselator.h:244](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L244) · [tesselator.h:245](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetElements](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L245)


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

**Форма вызова [`tessGetStatus`](../geo.lm2#L5608):**

```lm2
geo\tessellation\libtess2\tessGetStatus(input_tess)
```

**Реализация C:** [tess.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1129)

Источник: [tesselator.h:253](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L253) · [tesselator.h:257](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetStatus](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L257)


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

**Форма вызова [`tessGetVertexCount`](../geo.lm2#L5624):**

```lm2
geo\tessellation\libtess2\tessGetVertexCount(input_tess)
```

<a id="worked-capi_26428dc780dcabde"></a>
**Пример на LMX · `tessGetVertexCount`**

Сравним результат `tessGetVertexCount` с порогом 16, включая саму границу.

```lm2
int: measured geo\tessellation\libtess2\tessGetVertexCount(tess)
int: atLeast16 measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [tess.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1104)

Источник: [tesselator.h:229](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L229) · [tesselator.h:230](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetVertexCount](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L230)


<a id="method-capi_23b1ed6ae05fe9de"></a>
## `tessGetVertexIndices`

tessGetVertexIndices() — возвращает pointer на index первой vertex. index vertex можно использовать для сопоставления сгенерированных vertex с исходными vertex. Каждая точка, добавленная с помощью tessAddContour(), получит новый index, начинающийся с 0. Новым vertex, сгенерированным на пересечениях отрезков, присваивается значение TESS_UNDEF.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции. † |

**Тип результата LMX:** `@const_TESSindex`.

```c
const TESSindex * tessGetVertexIndices ( TESStesselator * tess )
```

**Нативный результат:** `const TESSindex *`.

**Форма вызова [`tessGetVertexIndices`](../geo.lm2#L5642):**

```lm2
geo\tessellation\libtess2\tessGetVertexIndices(input_tess)
```

**Реализация C:** [tess.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1114)

Источник: [tesselator.h:235](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L235) · [tesselator.h:239](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetVertexIndices](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L239)


<a id="method-capi_837d0492d29616a5"></a>
## `tessGetVertices`

tessGetVertices() — Возвращает pointer на первую координату первой vertex.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tess` | `@TESStesselator` | Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции. † |

**Тип результата LMX:** `@const_TESSreal`.

```c
const TESSreal * tessGetVertices ( TESStesselator * tess )
```

**Нативный результат:** `const TESSreal *`.

**Форма вызова [`tessGetVertices`](../geo.lm2#L5652):**

```lm2
geo\tessellation\libtess2\tessGetVertices(input_tess)
```

**Реализация C:** [tess.c:1109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1109)

Источник: [tesselator.h:232](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L232) · [tesselator.h:233](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessGetVertices](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L233)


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

**Форма вызова [`tessNewTess`](../geo.lm2#L5595):**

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

Источник: [tesselator.h:180](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L180) · [tesselator.h:193](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193) · [tesselator.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L190)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessNewTess](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L193)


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

**Форма вызова [`tessSetOption`](../geo.lm2#L5558):**

```lm2
geo\tessellation\libtess2\tessSetOption(input_tess input_option input_value)
```

**Реализация C:** [tess.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-999)

Источник: [tesselator.h:210](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L210) · [tesselator.h:214](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214) · [tesselator.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L212) · [tesselator.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L213)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessSetOption](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L214)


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
| `normal` | `@const_TESSreal` | Normal входных contours; при null normal вычисляется автоматически. |

**Тип результата LMX:** `int`.

```c
int tessTesselate ( TESStesselator * tess , int windingRule , int elementType , int polySize , int vertexSize , const TESSreal * normal )
```

**Результат:** 1 в случае успеха, 0 в случае неудачи (tessGetStatus можно использовать после, чтобы получить более конкретный статус ошибки)

**Форма вызова [`tessTesselate`](../geo.lm2#L5583):**

```lm2
geo\tessellation\libtess2\tessTesselate(input_tess input_windingRule input_elementType input_polySize input_vertexSize input_normal)
```

<details>
<summary>Подробности из документации библиотеки</summary>

tessTesselate() — мозаичные контуры. parameter: tess — pointer на object тесселятора. windingRule — правила намотки, используемые для тесселяции, должны быть одним из TessWindingRule. elementType — определяет type элемента результата тесселяции, должен быть одним из TessElementType. polySize — определяет максимальное количество vertex на полигоны, если выходные данные представляют собой полигоны. vertexSize - определяет количество координат в vertex результата тесселяции, должно быть 2 или 3. нормальный - определяет нормаль входных контуров, при нулевом значении нормаль рассчитывается автоматически.

</details>

**Реализация C:** [tess.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtess2%2FSource%2Ftess.c&lang=ru#line-1013)

Источник: [tesselator.h:216](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L216) · [tesselator.h:227](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227) · [tesselator.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L220) · [tesselator.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L223) · [tesselator.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L221) · [tesselator.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L218) · [tesselator.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L222) · [tesselator.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L219)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Задача о триангуляции многоугольника](https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B4%D0%B0%D1%87%D0%B0_%D0%BE_%D1%82%D1%80%D0%B8%D0%B0%D0%BD%D0%B3%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D0%B8_%D0%BC%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtess2: tessTesselate](https://github.com/memononen/libtess2/blob/8dbd6483e920311a58c9af10a10beb278efebc36/Include/tesselator.h#L227)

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
        [8]float: contour [0, 0, 2, 0, 2, 2, 0, 2]
        @geo\tessellation\libtess2\TESStesselator: tess geo\tessellation\tessNewTess(0)
        Standard\assert(tess != 0)
        geo\tessellation\tessAddContour(tess 2 @contour[0] 2 * sizeof(float) 4)
        Standard\assert(geo\tessellation\tessTesselate(tess LibTess2Native\oddWinding() LibTess2Native\polygonElements() 3 2 0))
        int: count geo\tessellation\tessGetElementCount(tess)
        Standard\assert(count = 2)
        const_float_ptr: vertices geo\tessellation\tessGetVertices(tess)
        const_int_ptr: indices geo\tessellation\tessGetElements(tess)
        double: area 0
        int: i 0
        while: i < count
            int: a indices[3 * i]
            int: b indices[3 * i + 1]
            int: third indices[3 * i + 2]
            Standard\assert(a != LibTess2Native\undefinedIndex() && b != LibTess2Native\undefinedIndex() && third != LibTess2Native\undefinedIndex())
            double: ux vertices[2 * b] - vertices[2 * a]
            double: uy vertices[2 * b + 1] - vertices[2 * a + 1]
            double: vx vertices[2 * third] - vertices[2 * a]
            double: vy vertices[2 * third + 1] - vertices[2 * a + 1]
            area := area + 0.5 * math\fabs(ux * vy - uy * vx)
            i := i + 1
        Standard\assert(math\fabs(area - 4) < 1e-6)
        geo\tessellation\tessDeleteTess(tess)
        Standard\puts("square triangulation = 2 triangles; total area = 4")
        return: 0
```

Получаем два треугольника. По их вершинам независимо вычисляем площади и проверяем, что сумма равна 4; затем освобождаем тесселятор.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_triangulation.lm3&lang=ru&ref=main#line-1)
