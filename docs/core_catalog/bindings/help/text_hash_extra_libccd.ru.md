# text_hash_extra:libccd — справка по методам

Закреплённая версия исходников: `2.0 in upstream CMake; pinned upstream commit`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `ccdGJKIntersect`

Два куба со стороной 2 имеют центры (0, 0, 0) и (3, 0, 0). Их грани параллельны координатным плоскостям. В `geometry` зададим функции, находящие крайнюю точку каждого куба в нужном направлении.

```lm2
IntersectingCubes:
    const: @: first
    const: @: second
    const: @geo\collision\libccd\ccd_t: geometry
    return: int
    run:
        return: geo\collision\libccd\ccdGJKIntersect(first second geometry)
```

Между кубами зазор 1 вдоль первой оси. Проверка пересечения вернёт 0.

[`ccdGJKIntersect`](#method-capi_6bc0a889cada71cd)

## Практические примеры

- [Расстояние от точки до отрезка](#scenario-more_science_point_segment_clearance)

## Примеры вызовов

[`ccdGJKSeparate`](#worked-capi_0eed090aaae55860) · [`ccdQuatLen2`](#worked-capi_e203008ee5d99d0c)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_18caf5ebfbf9e9b5"></a>
## `ccdEq`

Возвращает true, если a и b равны. *

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `ccd_real_t` | Вещественные значения, сравниваемые с допуском библиотеки. † |
| `b` | `ccd_real_t` | Вещественные значения, сравниваемые с допуском библиотеки. † |

**Тип результата LMX:** `ccd_inline_int`.

```c
_ccd_inline int ccdEq ( ccd_real_t a , ccd_real_t b )
```

**Нативный результат:** `_ccd_inline int`.

**Форма вызова [`ccdEq`](../geo.lm2#L1375):**

```lm2
geo\collision\libccd\ccdEq(input_a input_b)
```

**Реализация в заголовке:** [vec3.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-221) · [Адаптер LMX: geo.lm2:1367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1367)

Источник: [vec3.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-109) · [Адаптер LMX: geo.lm2:1367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1367) · [vec3.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-110) · [Адаптер LMX: geo.lm2:1367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1367)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:110 (libccd: ccdEq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-110) · [Адаптер LMX: geo.lm2:1367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1367)


<a id="method-capi_918d28002d0c9ea3"></a>
## `ccdFirstDirDefault`

Первое направление по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `o1` | `const: @` | Объектные аргументы callback начального направления; реализация по умолчанию их игнорирует. † |
| `o2` | `const: @` | Объектные аргументы callback начального направления; реализация по умолчанию их игнорирует. † |
| `dir` | `@ccd_vec3_t` | Место для записи начального направления поиска по умолчанию. † |

```c
CCD_EXPORT void ccdFirstDirDefault ( const void * o1 , const void * o2 , ccd_vec3_t * dir )
```

**Нативный результат:** `void`.

**Форма вызова [`ccdFirstDirDefault`](../geo.lm2#L1427):**

```lm2
geo\collision\libccd\ccdFirstDirDefault(input_o1 input_o2 input_dir)
```

**Реализация C:** [ccd.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-86)

Источник: [ccd.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-72) · [Адаптер LMX: geo.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1416) · [ccd.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-75) · [Адаптер LMX: geo.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1416)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:75 (libccd: ccdFirstDirDefault)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-75) · [Адаптер LMX: geo.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1416)


<a id="method-capi_6bc0a889cada71cd"></a>
## `ccdGJKIntersect`

Возвращает true, если интересуют два заданных object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj1` | `const: @` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `obj2` | `const: @` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `ccd` | `const: @ccd_t` | Конфигурация поиска столкновения: callbacks опорных точек и центров, начальное направление, предел итераций и геометрические допуски. † |

**Тип результата LMX:** `int`.

```c
CCD_EXPORT int ccdGJKIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

**Нативный результат:** `int`.

**Форма вызова [`ccdGJKIntersect`](../geo.lm2#L1443):**

```lm2
geo\collision\libccd\ccdGJKIntersect(input_obj1 input_obj2 input_ccd)
```

**Реализация C:** [ccd.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-91)

Источник: [ccd.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-93) · [Адаптер LMX: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432) · [ccd.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-96) · [Адаптер LMX: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:96 (libccd: ccdGJKIntersect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-96) · [Адаптер LMX: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432)


<a id="method-capi_644b2984617de276"></a>
## `ccdGJKPenetration`

Вычисляет проникновение obj2 в obj1. Возвращается глубина проникновения, направление и положение. Это значит, что если obj2 переводится на глубину расстояния в направлении dir, то object будут иметь соприкасающийся контакт, pos должна быть позицией в глобальных координатах, где должна иметь место сила.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj1` | `const: @` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `obj2` | `const: @` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `ccd` | `const: @ccd_t` | Конфигурация поиска столкновения: callbacks опорных точек и центров, начальное направление, предел итераций и геометрические допуски. † |
| `depth` | `@ccd_real_t` | Выходная глубина проникновения для перемещения obj2 до касания с obj1. † |
| `dir` | `@ccd_vec3_t` | Выходное направление перемещения obj2 на depth до касания. † |
| `pos` | `@ccd_vec3_t` | Выходная позиция контакта в глобальных координатах. † |

**Тип результата LMX:** `int`.

```c
CCD_EXPORT int ccdGJKPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

**Нативный результат:** `int`.

**Форма вызова [`ccdGJKPenetration`](../geo.lm2#L1476):**

```lm2
geo\collision\libccd\ccdGJKPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используется CCD+EPA алгоритм.

Возвращает 0, если obj1 и obj2 пересекаются, а глубина, dir и pos заполняются, если заданы pointer, отличные от NULL.
Если obj1 и obj2 не пересекаются, возвращается -1.
Если memory allocation не удалось, возвращается -2.

</details>

**Реализация C:** [ccd.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-175)

Источник: [ccd.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-110) · [Адаптер LMX: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457) · [ccd.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-124) · [Адаптер LMX: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:124 (libccd: ccdGJKPenetration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-124) · [Адаптер LMX: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457)


<a id="method-capi_0eed090aaae55860"></a>
## `ccdGJKSeparate`

Эта function вычисляет вектор разделения двух object. Вектор разделения — это минимальный перевод obj2 для разделения obj1 и obj2 (без пересечения). Возвращает 0, если obj1 и obj2 пересекаются и sep заполнен вектором перевода. Если obj1 и obj2 не пересекаются, возвращается -1. Если memory allocation не удалось, возвращается -2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj1` | `const: @` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `obj2` | `const: @` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `ccd` | `const: @ccd_t` | Конфигурация поиска столкновения: callbacks опорных точек и центров, начальное направление, предел итераций и геометрические допуски. † |
| `sep` | `@ccd_vec3_t` | Выходной вектор минимального перемещения, разделяющего obj2 и obj1. † |

**Тип результата LMX:** `int`.

```c
CCD_EXPORT int ccdGJKSeparate ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_vec3_t * sep )
```

**Нативный результат:** `int`.

**Форма вызова [`ccdGJKSeparate`](../geo.lm2#L1510):**

```lm2
geo\collision\libccd\ccdGJKSeparate(input_obj1 input_obj2 input_ccd input_sep)
```

<a id="worked-capi_0eed090aaae55860"></a>
**Пример на LMX · `ccdGJKSeparate`**

Для двух тел проверим, нужно ли сдвинуть второе, чтобы они перестали пересекаться.

```lm2
int: status := geo\collision\libccd\ccdGJKSeparate(first second settings displacement)
int: hasDisplacement := status = 0
```

При нулевом коде в `displacement` записан вектор сдвига. Код −1 означает, что пересечения нет, а −2 сообщает о нехватке памяти.

**Реализация C:** [ccd.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-97)

Источник: [ccd.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-99) · [Адаптер LMX: geo.lm2:1495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1495) · [ccd.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-107) · [Адаптер LMX: geo.lm2:1495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1495)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:107 (libccd: ccdGJKSeparate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-107) · [Адаптер LMX: geo.lm2:1495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1495)


<a id="method-capi_ffea12cdf4f1104c"></a>
## `ccdIsZero`

Возвращает true, если val равно нулю. *

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `val` | `ccd_real_t` | Вещественное число для проверки близости к нулю либо определения знака. † |

**Тип результата LMX:** `ccd_inline_int`.

```c
_ccd_inline int ccdIsZero ( ccd_real_t val )
```

**Нативный результат:** `_ccd_inline int`.

**Форма вызова [`ccdIsZero`](../geo.lm2#L1385):**

```lm2
geo\collision\libccd\ccdIsZero(input_val)
```

**Реализация в заголовке:** [vec3.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-216) · [Адаптер LMX: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)

Источник: [vec3.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-107) · [Адаптер LMX: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379) · [vec3.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-108) · [Адаптер LMX: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:108 (libccd: ccdIsZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-108) · [Адаптер LMX: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)


<a id="method-capi_ebb31df8d0febb52"></a>
## `ccdMPRIntersect`

Возвращает true, если два заданных object пересекаются — используется алгоритм MPR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj1` | `const: @` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `obj2` | `const: @` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `ccd` | `const: @ccd_t` | Конфигурация поиска столкновения: callbacks опорных точек и центров, начальное направление, предел итераций и геометрические допуски. † |

**Тип результата LMX:** `int`.

```c
CCD_EXPORT int ccdMPRIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

**Нативный результат:** `int`.

**Форма вызова [`ccdMPRIntersect`](../geo.lm2#L1452):**

```lm2
geo\collision\libccd\ccdMPRIntersect(input_obj1 input_obj2 input_ccd)
```

**Реализация C:** [mpr.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=ru#line-99)

Источник: [ccd.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-128) · [Адаптер LMX: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432) · [ccd.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:131 (libccd: ccdMPRIntersect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1432)


<a id="method-capi_4c3090e68d08eb34"></a>
## `ccdMPRPenetration`

Вычисляет проникновение obj2 в obj1. Возвращаются глубина проникновения, направление и положение, т. е. если obj2 перемещается по вычисленной глубине в результирующем направлении, obj1 и obj2 будут иметь соприкасающийся контакт. Позиция — это точка в глобальных координатах, где должна иметь место сила.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj1` | `const: @` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `obj2` | `const: @` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `ccd` | `const: @ccd_t` | Конфигурация поиска столкновения: callbacks опорных точек и центров, начальное направление, предел итераций и геометрические допуски. † |
| `depth` | `@ccd_real_t` | Выходная глубина проникновения для перемещения obj2 до касания с obj1. † |
| `dir` | `@ccd_vec3_t` | Выходное направление перемещения obj2 на depth до касания. † |
| `pos` | `@ccd_vec3_t` | Выходная позиция контакта в глобальных координатах. † |

**Тип результата LMX:** `int`.

```c
CCD_EXPORT int ccdMPRPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

**Нативный результат:** `int`.

**Форма вызова [`ccdMPRPenetration`](../geo.lm2#L1490):**

```lm2
geo\collision\libccd\ccdMPRPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используется алгоритм уточнения портала Минковского (MPR, он же XenoCollide, см. Game Programming Gem 7).

Возвращает 0, если obj1 и obj2 пересекаются, в противном случае возвращается -1.

</details>

**Реализация C:** [mpr.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=ru#line-117)

Источник: [ccd.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-134) · [Адаптер LMX: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457) · [ccd.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-146) · [Адаптер LMX: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: ccd.h:146 (libccd: ccdMPRPenetration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=ru#line-146) · [Адаптер LMX: geo.lm2:1457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1457)


<a id="method-capi_2c9f763769c345de"></a>
## `ccdQuatCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@ccd_quat_t` | Целевое хранилище результата операции. † |
| `src` | `const: @ccd_quat_t` | Исходные данные операции. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatCopy ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatCopy`](../geo.lm2#L1580):**

```lm2
geo\collision\libccd\ccdQuatCopy(input_dest input_src)
```

**Реализация в заголовке:** [quat.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-100) · [Адаптер LMX: geo.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1573)

Источник: [quat.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-40) · [Адаптер LMX: geo.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1573)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:40 (libccd: ccdQuatCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-40) · [Адаптер LMX: geo.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1573)


<a id="method-capi_7b9683dbd9ca0f47"></a>
## `ccdQuatInvert`

Инвертирует кватернион. В случае успеха возвращает 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@ccd_quat_t` | Кватернион, изменяемый на месте обращением, нормированием, масштабированием либо умножением справа на q2. † |

**Тип результата LMX:** `ccd_inline_int`.

```c
_ccd_inline int ccdQuatInvert ( ccd_quat_t * q )
```

**Нативный результат:** `_ccd_inline int`.

**Форма вызова [`ccdQuatInvert`](../geo.lm2#L1759):**

```lm2
geo\collision\libccd\ccdQuatInvert(input_q)
```

**Реализация в заголовке:** [quat.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-179) · [Адаптер LMX: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)

Источник: [quat.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-60) · [Адаптер LMX: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752) · [quat.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-64) · [Адаптер LMX: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:64 (libccd: ccdQuatInvert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-64) · [Адаптер LMX: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)


<a id="method-capi_054c48d1ee8a64c6"></a>
## `ccdQuatInvert2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@ccd_quat_t` | Кватернион для записи обратного src. † |
| `src` | `const: @ccd_quat_t` | Исходный кватернион для обращения. † |

**Тип результата LMX:** `ccd_inline_int`.

```c
_ccd_inline int ccdQuatInvert2 ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Нативный результат:** `_ccd_inline int`.

**Форма вызова [`ccdQuatInvert2`](../geo.lm2#L1569):**

```lm2
geo\collision\libccd\ccdQuatInvert2(input_dest input_src)
```

**Реализация в заголовке:** [quat.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-194) · [Адаптер LMX: geo.lm2:1562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1562)

Источник: [quat.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-65) · [Адаптер LMX: geo.lm2:1562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1562)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:65 (libccd: ccdQuatInvert2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-65) · [Адаптер LMX: geo.lm2:1562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1562)


<a id="method-capi_c79d0e55fd6915da"></a>
## `ccdQuatLen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: @ccd_quat_t` | Входной кватернион для измерения нормы либо поворота v. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdQuatLen ( const ccd_quat_t * q )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdQuatLen`](../geo.lm2#L1786):**

```lm2
geo\collision\libccd\ccdQuatLen(input_q)
```

**Реализация в заголовке:** [quat.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-87) · [Адаптер LMX: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)

Источник: [quat.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-37) · [Адаптер LMX: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:37 (libccd: ccdQuatLen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-37) · [Адаптер LMX: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)


<a id="method-capi_e203008ee5d99d0c"></a>
## `ccdQuatLen2`

* INLINES ***

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `const: @ccd_quat_t` | Входной кватернион для измерения нормы либо поворота v. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdQuatLen2 ( const ccd_quat_t * q )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdQuatLen2`](../geo.lm2#L1792):**

```lm2
geo\collision\libccd\ccdQuatLen2(input_q)
```

<a id="worked-capi_e203008ee5d99d0c"></a>
**Пример на LMX · `ccdQuatLen2`**

Соберём входные данные для `ccdQuatLen2` в одном описании метода.

```lm2
ReadCcdQuatLen2:
    const: @geo\collision\libccd\ccd_quat_t: q
    return: geo\collision\libccd\ccd_inline_ccd_real_t
    run:
        return: geo\collision\libccd\ccdQuatLen2(q)
```

При вызове `run` получим значение типа `ccd_inline_ccd_real_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [quat.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-75) · [Адаптер LMX: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)

Источник: [quat.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-74) · [Адаптер LMX: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781) · [quat.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-36) · [Адаптер LMX: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:36 (libccd: ccdQuatLen2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-36) · [Адаптер LMX: geo.lm2:1781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1781)


<a id="method-capi_f253d37051c5c50e"></a>
## `ccdQuatMul`

q = q * q2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@ccd_quat_t` | Кватернион, изменяемый на месте обращением, нормированием, масштабированием либо умножением справа на q2. † |
| `q2` | `const: @ccd_quat_t` | Правый кватернионный множитель в q = q*q2. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatMul ( ccd_quat_t * q , const ccd_quat_t * q2 )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatMul`](../geo.lm2#L1593):**

```lm2
geo\collision\libccd\ccdQuatMul(input_q input_q2)
```

**Реализация в заголовке:** [quat.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-151) · [Адаптер LMX: geo.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1584)

Источник: [quat.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-49) · [Адаптер LMX: geo.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1584) · [quat.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-52) · [Адаптер LMX: geo.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1584)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:52 (libccd: ccdQuatMul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-52) · [Адаптер LMX: geo.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1584)


<a id="method-capi_42616380d128f77b"></a>
## `ccdQuatMul2`

д = а * б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@ccd_quat_t` | Кватернион для записи заданных компонент, поворота по оси и углу либо произведения a*b. † |
| `a` | `const: @ccd_quat_t` | Левый (a) или правый (b) множитель кватернионного произведения a*b. † |
| `b` | `const: @ccd_quat_t` | Левый (a) или правый (b) множитель кватернионного произведения a*b. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatMul2 ( ccd_quat_t * q , const ccd_quat_t * a , const ccd_quat_t * b )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatMul2`](../geo.lm2#L1609):**

```lm2
geo\collision\libccd\ccdQuatMul2(input_q input_a input_b)
```

**Реализация в заголовке:** [quat.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-158) · [Адаптер LMX: geo.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598)

Источник: [quat.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-54) · [Адаптер LMX: geo.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598) · [quat.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-57) · [Адаптер LMX: geo.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:57 (libccd: ccdQuatMul2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-57) · [Адаптер LMX: geo.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1598)


<a id="method-capi_042eaebb961b52b5"></a>
## `ccdQuatNormalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@ccd_quat_t` | Кватернион, изменяемый на месте обращением, нормированием, масштабированием либо умножением справа на q2. † |

**Тип результата LMX:** `ccd_inline_int`.

```c
_ccd_inline int ccdQuatNormalize ( ccd_quat_t * q )
```

**Нативный результат:** `_ccd_inline int`.

**Форма вызова [`ccdQuatNormalize`](../geo.lm2#L1765):**

```lm2
geo\collision\libccd\ccdQuatNormalize(input_q)
```

**Реализация в заголовке:** [quat.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-106) · [Адаптер LMX: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)

Источник: [quat.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-42) · [Адаптер LMX: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:42 (libccd: ccdQuatNormalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-42) · [Адаптер LMX: geo.lm2:1752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1752)


<a id="method-capi_8bc38776e0e76ce2"></a>
## `ccdQuatRotVec`

Поворот вектора v на кватернион q.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@ccd_vec3_t` | Вектор, поворачиваемый на месте кватернионом q. † |
| `q` | `const: @ccd_quat_t` | Входной кватернион для измерения нормы либо поворота v. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatRotVec ( ccd_vec3_t * v , const ccd_quat_t * q )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatRotVec`](../geo.lm2#L1651):**

```lm2
geo\collision\libccd\ccdQuatRotVec(input_v input_q)
```

**Реализация в заголовке:** [quat.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-200) · [Адаптер LMX: geo.lm2:1643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643)

Источник: [quat.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-68) · [Адаптер LMX: geo.lm2:1643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643) · [quat.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-71) · [Адаптер LMX: geo.lm2:1643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:71 (libccd: ccdQuatRotVec)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-71) · [Адаптер LMX: geo.lm2:1643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1643)


<a id="method-capi_ff68009124284565"></a>
## `ccdQuatScale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@ccd_quat_t` | Кватернион, изменяемый на месте обращением, нормированием, масштабированием либо умножением справа на q2. † |
| `k` | `ccd_real_t` | Скалярный множитель каждой компоненты. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatScale ( ccd_quat_t * q , ccd_real_t k )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatScale`](../geo.lm2#L1523):**

```lm2
geo\collision\libccd\ccdQuatScale(input_q input_k)
```

**Реализация в заголовке:** [quat.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-144) · [Адаптер LMX: geo.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1515)

Источник: [quat.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-47) · [Адаптер LMX: geo.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1515)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:47 (libccd: ccdQuatScale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-47) · [Адаптер LMX: geo.lm2:1515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1515)


<a id="method-capi_41007660bc3a0e29"></a>
## `ccdQuatSet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@ccd_quat_t` | Кватернион для записи заданных компонент, поворота по оси и углу либо произведения a*b. † |
| `x` | `ccd_real_t` | Соответствующая явно заданная декартова или кватернионная компонента. † |
| `y` | `ccd_real_t` | Соответствующая явно заданная декартова или кватернионная компонента. † |
| `z` | `ccd_real_t` | Соответствующая явно заданная декартова или кватернионная компонента. † |
| `w` | `ccd_real_t` | Соответствующая явно заданная декартова или кватернионная компонента. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatSet ( ccd_quat_t * q , ccd_real_t x , ccd_real_t y , ccd_real_t z , ccd_real_t w )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatSet`](../geo.lm2#L1542):**

```lm2
geo\collision\libccd\ccdQuatSet(input_q input_x input_y input_z input_w)
```

**Реализация в заголовке:** [quat.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-92) · [Адаптер LMX: geo.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1528)

Источник: [quat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-39) · [Адаптер LMX: geo.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1528)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:39 (libccd: ccdQuatSet)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-39) · [Адаптер LMX: geo.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1528)


<a id="method-capi_93240ac296a61c3b"></a>
## `ccdQuatSetAngleAxis`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@ccd_quat_t` | Кватернион для записи заданных компонент, поворота по оси и углу либо произведения a*b. † |
| `angle` | `ccd_real_t` | Угол вращения в радианах. † |
| `axis` | `const: @ccd_vec3_t` | Вектор оси вращения. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatSetAngleAxis ( ccd_quat_t * q , ccd_real_t angle , const ccd_vec3_t * axis )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatSetAngleAxis`](../geo.lm2#L1557):**

```lm2
geo\collision\libccd\ccdQuatSetAngleAxis(input_q input_angle input_axis)
```

**Реализация в заголовке:** [quat.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-116) · [Адаптер LMX: geo.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1547)

Источник: [quat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-44) · [Адаптер LMX: geo.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1547)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: quat.h:44 (libccd: ccdQuatSetAngleAxis)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-44) · [Адаптер LMX: geo.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1547)


<a id="method-capi_2c82d3cdedfa1202"></a>
## `ccdSign`

Возвращает знак значения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `val` | `ccd_real_t` | Вещественное число для проверки близости к нулю либо определения знака. † |

**Тип результата LMX:** `ccd_inline_int`.

```c
_ccd_inline int ccdSign ( ccd_real_t val )
```

**Нативный результат:** `_ccd_inline int`.

**Форма вызова [`ccdSign`](../geo.lm2#L1391):**

```lm2
geo\collision\libccd\ccdSign(input_val)
```

**Реализация в заголовке:** [vec3.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-206) · [Адаптер LMX: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)

Источник: [vec3.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-105) · [Адаптер LMX: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379) · [vec3.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-106) · [Адаптер LMX: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:106 (libccd: ccdSign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-106) · [Адаптер LMX: geo.lm2:1379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1379)


<a id="method-capi_65a3968744a01d79"></a>
## `ccdVec3Add`

Добавляет координаты вектора w к вектору v. v = v + w

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@ccd_vec3_t` | Вектор, обновляемый сложением с w, вычитанием w либо копированием w соответственно. † |
| `w` | `const: @ccd_vec3_t` | Исходный вектор, используемый как слагаемое, вычитаемое или копируемое значение. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Add ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Add`](../geo.lm2#L1664):**

```lm2
geo\collision\libccd\ccdVec3Add(input_v input_w)
```

**Реализация в заголовке:** [vec3.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-299) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

Источник: [vec3.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-151) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656) · [vec3.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-154) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:154 (libccd: ccdVec3Add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-154) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)


<a id="method-capi_61e04c44a0b49cee"></a>
## `ccdVec3Copy`

v = ш

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@ccd_vec3_t` | Вектор, обновляемый сложением с w, вычитанием w либо копированием w соответственно. † |
| `w` | `const: @ccd_vec3_t` | Исходный вектор, используемый как слагаемое, вычитаемое или копируемое значение. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Copy ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Copy`](../geo.lm2#L1671):**

```lm2
geo\collision\libccd\ccdVec3Copy(input_v input_w)
```

**Реализация в заголовке:** [vec3.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-281) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

Источник: [vec3.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-141) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656) · [vec3.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-144) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:144 (libccd: ccdVec3Copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-144) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)


<a id="method-capi_c4ca968e6236c1df"></a>
## `ccdVec3Cross`

Перекрестное произведение: d = a x b.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@ccd_vec3_t` | Вектор для записи векторного произведения a на b. † |
| `a` | `const: @ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |
| `b` | `const: @ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Cross ( ccd_vec3_t * d , const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Cross`](../geo.lm2#L1695):**

```lm2
geo\collision\libccd\ccdVec3Cross(input_d input_a input_b)
```

**Реализация в заголовке:** [vec3.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-329) · [Адаптер LMX: geo.lm2:1683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1683)

Источник: [vec3.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-177) · [Адаптер LMX: geo.lm2:1683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1683) · [vec3.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-180) · [Адаптер LMX: geo.lm2:1683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1683)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:180 (libccd: ccdVec3Cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-180) · [Адаптер LMX: geo.lm2:1683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1683)


<a id="method-capi_327f50326bad13d0"></a>
## `ccdVec3Dist2`

Возвращает расстояние между a и b.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |
| `b` | `const: @ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Dist2 ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3Dist2`](../geo.lm2#L1807):**

```lm2
geo\collision\libccd\ccdVec3Dist2(input_a input_b)
```

**Реализация в заголовке:** [vec3.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-267) · [Адаптер LMX: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)

Источник: [vec3.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-133) · [Адаптер LMX: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797) · [vec3.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-136) · [Адаптер LMX: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:136 (libccd: ccdVec3Dist2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-136) · [Адаптер LMX: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)


<a id="method-capi_9ba547e077fffd17"></a>
## `ccdVec3Dot`

Скалярное произведение двух векторов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |
| `b` | `const: @ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Dot ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3Dot`](../geo.lm2#L1816):**

```lm2
geo\collision\libccd\ccdVec3Dot(input_a input_b)
```

**Реализация в заголовке:** [vec3.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-319) · [Адаптер LMX: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)

Источник: [vec3.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-172) · [Адаптер LMX: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797) · [vec3.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-175) · [Адаптер LMX: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:175 (libccd: ccdVec3Dot)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-175) · [Адаптер LMX: geo.lm2:1797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1797)


<a id="method-capi_9fc95c637d97b8f2"></a>
## `ccdVec3Eq`

Возвращает true, если a и b равны.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |
| `b` | `const: @ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |

**Тип результата LMX:** `ccd_inline_int`.

```c
_ccd_inline int ccdVec3Eq ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Нативный результат:** `_ccd_inline int`.

**Форма вызова [`ccdVec3Eq`](../geo.lm2#L1830):**

```lm2
geo\collision\libccd\ccdVec3Eq(input_a input_b)
```

**Реализация в заголовке:** [vec3.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-255) · [Адаптер LMX: geo.lm2:1820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1820)

Источник: [vec3.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-123) · [Адаптер LMX: geo.lm2:1820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1820) · [vec3.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-126) · [Адаптер LMX: geo.lm2:1820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1820)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:126 (libccd: ccdVec3Eq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-126) · [Адаптер LMX: geo.lm2:1820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1820)


<a id="method-capi_5109b193bd6148bd"></a>
## `ccdVec3Len2`

Возвращает квадрат длины вектора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: @ccd_vec3_t` | Трёхкомпонентный вектор, у которого читается выбранная координата или квадрат нормы. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Len2 ( const ccd_vec3_t * v )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3Len2`](../geo.lm2#L1840):**

```lm2
geo\collision\libccd\ccdVec3Len2(input_v)
```

**Реализация в заголовке:** [vec3.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-262) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

Источник: [vec3.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-128) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834) · [vec3.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:131 (libccd: ccdVec3Len2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-131) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)


<a id="method-capi_37658ec0b8f4e19a"></a>
## `ccdVec3Normalize`

Нормализует заданный вектор к единичной длине.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@ccd_vec3_t` | Вектор для масштабирования на месте либо нормирования до единичной длины. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Normalize ( ccd_vec3_t * d )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Normalize`](../geo.lm2#L1776):**

```lm2
geo\collision\libccd\ccdVec3Normalize(input_d)
```

**Реализация в заголовке:** [vec3.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-313) · [Адаптер LMX: geo.lm2:1770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1770)

Источник: [vec3.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-166) · [Адаптер LMX: geo.lm2:1770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1770) · [vec3.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-169) · [Адаптер LMX: geo.lm2:1770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1770)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:169 (libccd: ccdVec3Normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-169) · [Адаптер LMX: geo.lm2:1770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1770)


<a id="method-capi_3a8687f038a297c4"></a>
## `ccdVec3PointSegmentDist2`

Возвращает расстояние^2 от точки P до сегмента ab. Если свидетель не NULL, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `P` | `const: @ccd_vec3_t` | Точка, квадрат расстояния от которой до отрезка или треугольника вычисляется. † |
| `a` | `const: @ccd_vec3_t` | Конец отрезка или вершина треугольника для вычисления расстояния. † |
| `b` | `const: @ccd_vec3_t` | Конец отрезка или вершина треугольника для вычисления расстояния. † |
| `witness` | `@ccd_vec3_t` | Место для записи ближайшей точки отрезка или треугольника. † |

**Тип результата LMX:** `ccd_real_t`.

```c
CCD_EXPORT ccd_real_t ccdVec3PointSegmentDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , ccd_vec3_t * witness )
```

**Нативный результат:** `ccd_real_t`.

**Форма вызова [`ccdVec3PointSegmentDist2`](../geo.lm2#L1747):**

```lm2
geo\collision\libccd\ccdVec3PointSegmentDist2(input_P input_a input_b input_witness)
```

**Реализация C:** [vec3.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=ru#line-130)

Источник: [vec3.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-183) · [Адаптер LMX: geo.lm2:1734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1734) · [vec3.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-188) · [Адаптер LMX: geo.lm2:1734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1734)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:188 (libccd: ccdVec3PointSegmentDist2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-188) · [Адаптер LMX: geo.lm2:1734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1734)

<a id="scenario-more_science_point_segment_clearance"></a>
**Расстояние от точки до отрезка**

Найдём ближайшую точку отрезка от (0,0,0) до (4,0,0) для точки (2,3,0). Функция возвращает квадрат расстояния и саму ближайшую точку.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/geo.lm2"
include: "../bindings/math.lm2"

PointSegmentClearance:
    return: int
    run:
        geo\collision\libccd\ccd_vec3_t: a
        geo\collision\libccd\ccd_vec3_t: b
        geo\collision\libccd\ccd_vec3_t: point
        geo\collision\libccd\ccd_vec3_t: nearest
        geo\collision\ccdVec3Set(@a 0 0 0)
        geo\collision\ccdVec3Set(@b 4 0 0)
        geo\collision\ccdVec3Set(@point 2 3 0)
        double: squared := geo\collision\ccdVec3PointSegmentDist2(@point @a @b @nearest)
        Standard\assert(math\fabs(squared - 9) < 1e-12)
        Standard\assert(math\fabs(geo\collision\ccdVec3X(@nearest) - 2) < 1e-12)
        Standard\assert(geo\collision\ccdVec3Y(@nearest) = 0 && geo\collision\ccdVec3Z(@nearest) = 0)
        Standard\puts("nearest point = (2, 0, 0); squared clearance = 9")
        return: 0
```

Ближайшая точка равна (2,0,0), квадрат расстояния — 9, то есть зазор равен 3. Проверяем геометрический результат без вычисления лишнего квадратного корня.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_point_segment_clearance.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_point_segment_clearance.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_ebb5b32ca7e38679"></a>
## `ccdVec3PointTriDist2`

Возвращает расстояние^2 точки P от треугольника, образованного тройкой a, b, c. Если указан вектор-свидетель, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `P` | `const: @ccd_vec3_t` | Точка, квадрат расстояния от которой до отрезка или треугольника вычисляется. † |
| `a` | `const: @ccd_vec3_t` | Конец отрезка или вершина треугольника для вычисления расстояния. † |
| `b` | `const: @ccd_vec3_t` | Конец отрезка или вершина треугольника для вычисления расстояния. † |
| `c` | `const: @ccd_vec3_t` | Конец отрезка или вершина треугольника для вычисления расстояния. † |
| `witness` | `@ccd_vec3_t` | Место для записи ближайшей точки отрезка или треугольника. † |

**Тип результата LMX:** `ccd_real_t`.

```c
CCD_EXPORT ccd_real_t ccdVec3PointTriDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , const ccd_vec3_t * c , ccd_vec3_t * witness )
```

**Нативный результат:** `ccd_real_t`.

**Форма вызова [`ccdVec3PointTriDist2`](../geo.lm2#L1729):**

```lm2
geo\collision\libccd\ccdVec3PointTriDist2(input_P input_a input_b input_c input_witness)
```

**Реализация C:** [vec3.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=ru#line-137)

Источник: [vec3.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-193) · [Адаптер LMX: geo.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1714) · [vec3.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-198) · [Адаптер LMX: geo.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1714)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:198 (libccd: ccdVec3PointTriDist2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-198) · [Адаптер LMX: geo.lm2:1714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1714)


<a id="method-capi_01c6a315019a2b31"></a>
## `ccdVec3Scale`

д = д*к;

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@ccd_vec3_t` | Вектор для масштабирования на месте либо нормирования до единичной длины. † |
| `k` | `ccd_real_t` | Скалярный множитель каждой компоненты. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Scale ( ccd_vec3_t * d , ccd_real_t k )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Scale`](../geo.lm2#L1622):**

```lm2
geo\collision\libccd\ccdVec3Scale(input_d input_k)
```

**Реализация в заголовке:** [vec3.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-306) · [Адаптер LMX: geo.lm2:1614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1614)

Источник: [vec3.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-161) · [Адаптер LMX: geo.lm2:1614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1614) · [vec3.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-164) · [Адаптер LMX: geo.lm2:1614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1614)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:164 (libccd: ccdVec3Scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-164) · [Адаптер LMX: geo.lm2:1614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1614)


<a id="method-capi_114136701cd97310"></a>
## `ccdVec3Set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@ccd_vec3_t` | Вектор для записи заданных компонент x, y и z. † |
| `x` | `ccd_real_t` | Соответствующая явно заданная декартова или кватернионная компонента. † |
| `y` | `ccd_real_t` | Соответствующая явно заданная декартова или кватернионная компонента. † |
| `z` | `ccd_real_t` | Соответствующая явно заданная декартова или кватернионная компонента. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Set ( ccd_vec3_t * v , ccd_real_t x , ccd_real_t y , ccd_real_t z )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Set`](../geo.lm2#L1638):**

```lm2
geo\collision\libccd\ccdVec3Set(input_v input_x input_y input_z)
```

**Реализация в заголовке:** [vec3.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-274) · [Адаптер LMX: geo.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1627)

Источник: [vec3.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-139) · [Адаптер LMX: geo.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1627)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:139 (libccd: ccdVec3Set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-139) · [Адаптер LMX: geo.lm2:1627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1627)


<a id="method-capi_4bbf79f8cdcee0c5"></a>
## `ccdVec3Sub`

Вычитает координаты вектора w из вектора v. v = v - w

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@ccd_vec3_t` | Вектор, обновляемый сложением с w, вычитанием w либо копированием w соответственно. † |
| `w` | `const: @ccd_vec3_t` | Исходный вектор, используемый как слагаемое, вычитаемое или копируемое значение. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Sub ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Sub`](../geo.lm2#L1678):**

```lm2
geo\collision\libccd\ccdVec3Sub(input_v input_w)
```

**Реализация в заголовке:** [vec3.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-286) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

Источник: [vec3.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-146) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656) · [vec3.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-149) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:149 (libccd: ccdVec3Sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-149) · [Адаптер LMX: geo.lm2:1656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1656)


<a id="method-capi_f885b45c72994398"></a>
## `ccdVec3Sub2`

д = v - ш

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@ccd_vec3_t` | Вектор для записи разности v минус w. † |
| `v` | `const: @ccd_vec3_t` | Уменьшаемый вектор в v минус w. † |
| `w` | `const: @ccd_vec3_t` | Исходный вектор, используемый как слагаемое, вычитаемое или копируемое значение. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Sub2 ( ccd_vec3_t * d , const ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Sub2`](../geo.lm2#L1709):**

```lm2
geo\collision\libccd\ccdVec3Sub2(input_d input_v input_w)
```

**Реализация в заголовке:** [vec3.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-292) · [Адаптер LMX: geo.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1699)

Источник: [vec3.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-156) · [Адаптер LMX: geo.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1699) · [vec3.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-159) · [Адаптер LMX: geo.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1699)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:159 (libccd: ccdVec3Sub2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-159) · [Адаптер LMX: geo.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1699)


<a id="method-capi_d58b5c578838b73b"></a>
## `ccdVec3X`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: @ccd_vec3_t` | Трёхкомпонентный вектор, у которого читается выбранная координата или квадрат нормы. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3X ( const ccd_vec3_t * v )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3X`](../geo.lm2#L1845):**

```lm2
geo\collision\libccd\ccdVec3X(input_v)
```

**Реализация в заголовке:** [vec3.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-240) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

Источник: [vec3.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-119) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:119 (libccd: ccdVec3X)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-119) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)


<a id="method-capi_a95d6466c4e2de16"></a>
## `ccdVec3Y`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: @ccd_vec3_t` | Трёхкомпонентный вектор, у которого читается выбранная координата или квадрат нормы. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Y ( const ccd_vec3_t * v )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3Y`](../geo.lm2#L1850):**

```lm2
geo\collision\libccd\ccdVec3Y(input_v)
```

**Реализация в заголовке:** [vec3.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-245) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

Источник: [vec3.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-120) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:120 (libccd: ccdVec3Y)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-120) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)


<a id="method-capi_c6ff774bbae17ca2"></a>
## `ccdVec3Z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: @ccd_vec3_t` | Трёхкомпонентный вектор, у которого читается выбранная координата или квадрат нормы. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Z ( const ccd_vec3_t * v )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3Z`](../geo.lm2#L1855):**

```lm2
geo\collision\libccd\ccdVec3Z(input_v)
```

**Реализация в заголовке:** [vec3.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-250) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

Источник: [vec3.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-121) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: vec3.h:121 (libccd: ccdVec3Z)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-121) · [Адаптер LMX: geo.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=ru#line-1834)
