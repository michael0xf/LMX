# text_hash_extra:libccd — справка по методам

Закреплённая версия исходников: `2.0 in upstream CMake; pinned upstream commit`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `ccdGJKIntersect`

Два куба со стороной 2 имеют центры (0, 0, 0) и (3, 0, 0). Их грани параллельны координатным плоскостям. В `geometry` зададим функции, находящие крайнюю точку каждого куба в нужном направлении.

```lm2
IntersectingCubes:
    const_void_ptr: first
    const_void_ptr: second
    @geo\collision\libccd\const_ccd_t: geometry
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

**Форма вызова [`ccdEq`](../geo.lm2#L1329):**

```lm2
geo\collision\libccd\ccdEq(input_a input_b)
```

**Реализация в заголовке:** [vec3.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-221)

Источник: [vec3.h:109](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L109) · [vec3.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L110)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdEq](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L110)


<a id="method-capi_918d28002d0c9ea3"></a>
## `ccdFirstDirDefault`

Первое направление по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `o1` | `const_void_ptr` | Объектные аргументы callback начального направления; реализация по умолчанию их игнорирует. † |
| `o2` | `const_void_ptr` | Объектные аргументы callback начального направления; реализация по умолчанию их игнорирует. † |
| `dir` | `@ccd_vec3_t` | Место для записи начального направления поиска по умолчанию. † |

```c
CCD_EXPORT void ccdFirstDirDefault ( const void * o1 , const void * o2 , ccd_vec3_t * dir )
```

**Нативный результат:** `void`.

**Форма вызова [`ccdFirstDirDefault`](../geo.lm2#L1399):**

```lm2
geo\collision\libccd\ccdFirstDirDefault(input_o1 input_o2 input_dir)
```

**Реализация C:** [ccd.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-86)

Источник: [ccd.h:72](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L72) · [ccd.h:75](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L75)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdFirstDirDefault](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L75)


<a id="method-capi_6bc0a889cada71cd"></a>
## `ccdGJKIntersect`

Возвращает true, если интересуют два заданных object.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj1` | `const_void_ptr` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `obj2` | `const_void_ptr` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `ccd` | `@const_ccd_t` | Конфигурация поиска столкновения: callbacks опорных точек и центров, начальное направление, предел итераций и геометрические допуски. † |

**Тип результата LMX:** `int`.

```c
CCD_EXPORT int ccdGJKIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

**Нативный результат:** `int`.

**Форма вызова [`ccdGJKIntersect`](../geo.lm2#L1414):**

```lm2
geo\collision\libccd\ccdGJKIntersect(input_obj1 input_obj2 input_ccd)
```

**Реализация C:** [ccd.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-91)

Источник: [ccd.h:93](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L93) · [ccd.h:96](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L96)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdGJKIntersect](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L96)


<a id="method-capi_644b2984617de276"></a>
## `ccdGJKPenetration`

Вычисляет проникновение obj2 в obj1. Возвращается глубина проникновения, направление и положение. Это значит, что если obj2 переводится на глубину расстояния в направлении dir, то object будут иметь соприкасающийся контакт, pos должна быть позицией в глобальных координатах, где должна иметь место сила.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj1` | `const_void_ptr` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `obj2` | `const_void_ptr` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `ccd` | `@const_ccd_t` | Конфигурация поиска столкновения: callbacks опорных точек и центров, начальное направление, предел итераций и геометрические допуски. † |
| `depth` | `@ccd_real_t` | Выходная глубина проникновения для перемещения obj2 до касания с obj1. † |
| `dir` | `@ccd_vec3_t` | Выходное направление перемещения obj2 на depth до касания. † |
| `pos` | `@ccd_vec3_t` | Выходная позиция контакта в глобальных координатах. † |

**Тип результата LMX:** `int`.

```c
CCD_EXPORT int ccdGJKPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

**Нативный результат:** `int`.

**Форма вызова [`ccdGJKPenetration`](../geo.lm2#L1445):**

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

Источник: [ccd.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L110) · [ccd.h:124](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L124)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdGJKPenetration](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L124)


<a id="method-capi_0eed090aaae55860"></a>
## `ccdGJKSeparate`

Эта function вычисляет вектор разделения двух object. Вектор разделения — это минимальный перевод obj2 для разделения obj1 и obj2 (без пересечения). Возвращает 0, если obj1 и obj2 пересекаются и sep заполнен вектором перевода. Если obj1 и obj2 не пересекаются, возвращается -1. Если memory allocation не удалось, возвращается -2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj1` | `const_void_ptr` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `obj2` | `const_void_ptr` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `ccd` | `@const_ccd_t` | Конфигурация поиска столкновения: callbacks опорных точек и центров, начальное направление, предел итераций и геометрические допуски. † |
| `sep` | `@ccd_vec3_t` | Выходной вектор минимального перемещения, разделяющего obj2 и obj1. † |

**Тип результата LMX:** `int`.

```c
CCD_EXPORT int ccdGJKSeparate ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_vec3_t * sep )
```

**Нативный результат:** `int`.

**Форма вызова [`ccdGJKSeparate`](../geo.lm2#L1477):**

```lm2
geo\collision\libccd\ccdGJKSeparate(input_obj1 input_obj2 input_ccd input_sep)
```

<a id="worked-capi_0eed090aaae55860"></a>
**Пример на LMX · `ccdGJKSeparate`**

Для двух тел проверим, нужно ли сдвинуть второе, чтобы они перестали пересекаться.

```lm2
int: status geo\collision\libccd\ccdGJKSeparate(first second settings displacement)
int: hasDisplacement status = 0
```

При нулевом коде в `displacement` записан вектор сдвига. Код −1 означает, что пересечения нет, а −2 сообщает о нехватке памяти.

**Реализация C:** [ccd.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=ru#line-97)

Источник: [ccd.h:99](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L99) · [ccd.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L107)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdGJKSeparate](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L107)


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

**Форма вызова [`ccdIsZero`](../geo.lm2#L1339):**

```lm2
geo\collision\libccd\ccdIsZero(input_val)
```

**Реализация в заголовке:** [vec3.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-216)

Источник: [vec3.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L107) · [vec3.h:108](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L108)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdIsZero](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L108)


<a id="method-capi_ebb31df8d0febb52"></a>
## `ccdMPRIntersect`

Возвращает true, если два заданных object пересекаются — используется алгоритм MPR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj1` | `const_void_ptr` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `obj2` | `const_void_ptr` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `ccd` | `@const_ccd_t` | Конфигурация поиска столкновения: callbacks опорных точек и центров, начальное направление, предел итераций и геометрические допуски. † |

**Тип результата LMX:** `int`.

```c
CCD_EXPORT int ccdMPRIntersect ( const void * obj1 , const void * obj2 , const ccd_t * ccd )
```

**Нативный результат:** `int`.

**Форма вызова [`ccdMPRIntersect`](../geo.lm2#L1422):**

```lm2
geo\collision\libccd\ccdMPRIntersect(input_obj1 input_obj2 input_ccd)
```

**Реализация C:** [mpr.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=ru#line-99)

Источник: [ccd.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L128) · [ccd.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L131)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdMPRIntersect](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L131)


<a id="method-capi_4c3090e68d08eb34"></a>
## `ccdMPRPenetration`

Вычисляет проникновение obj2 в obj1. Возвращаются глубина проникновения, направление и положение, т. е. если obj2 перемещается по вычисленной глубине в результирующем направлении, obj1 и obj2 будут иметь соприкасающийся контакт. Позиция — это точка в глобальных координатах, где должна иметь место сила.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `obj1` | `const_void_ptr` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `obj2` | `const_void_ptr` | Первый или второй выпуклый объект, обрабатываемый callbacks опорных точек и центров из ccd. † |
| `ccd` | `@const_ccd_t` | Конфигурация поиска столкновения: callbacks опорных точек и центров, начальное направление, предел итераций и геометрические допуски. † |
| `depth` | `@ccd_real_t` | Выходная глубина проникновения для перемещения obj2 до касания с obj1. † |
| `dir` | `@ccd_vec3_t` | Выходное направление перемещения obj2 на depth до касания. † |
| `pos` | `@ccd_vec3_t` | Выходная позиция контакта в глобальных координатах. † |

**Тип результата LMX:** `int`.

```c
CCD_EXPORT int ccdMPRPenetration ( const void * obj1 , const void * obj2 , const ccd_t * ccd , ccd_real_t * depth , ccd_vec3_t * dir , ccd_vec3_t * pos )
```

**Нативный результат:** `int`.

**Форма вызова [`ccdMPRPenetration`](../geo.lm2#L1458):**

```lm2
geo\collision\libccd\ccdMPRPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Используется алгоритм уточнения портала Минковского (MPR, он же XenoCollide, см. Game Programming Gem 7).

Возвращает 0, если obj1 и obj2 пересекаются, в противном случае возвращается -1.

</details>

**Реализация C:** [mpr.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=ru#line-117)

Источник: [ccd.h:134](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L134) · [ccd.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L146)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdMPRPenetration](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L146)


<a id="method-capi_2c9f763769c345de"></a>
## `ccdQuatCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@ccd_quat_t` | Целевое хранилище результата операции. † |
| `src` | `@const_ccd_quat_t` | Исходные данные операции. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatCopy ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatCopy`](../geo.lm2#L1544):**

```lm2
geo\collision\libccd\ccdQuatCopy(input_dest input_src)
```

**Реализация в заголовке:** [quat.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-100)

Источник: [quat.h:40](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L40)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatCopy](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L40)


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

**Форма вызова [`ccdQuatInvert`](../geo.lm2#L1718):**

```lm2
geo\collision\libccd\ccdQuatInvert(input_q)
```

**Реализация в заголовке:** [quat.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-179)

Источник: [quat.h:60](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L60) · [quat.h:64](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L64)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatInvert](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L64)


<a id="method-capi_054c48d1ee8a64c6"></a>
## `ccdQuatInvert2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dest` | `@ccd_quat_t` | Кватернион для записи обратного src. † |
| `src` | `@const_ccd_quat_t` | Исходный кватернион для обращения. † |

**Тип результата LMX:** `ccd_inline_int`.

```c
_ccd_inline int ccdQuatInvert2 ( ccd_quat_t * dest , const ccd_quat_t * src )
```

**Нативный результат:** `_ccd_inline int`.

**Форма вызова [`ccdQuatInvert2`](../geo.lm2#L1533):**

```lm2
geo\collision\libccd\ccdQuatInvert2(input_dest input_src)
```

**Реализация в заголовке:** [quat.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-194)

Источник: [quat.h:65](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L65)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatInvert2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L65)


<a id="method-capi_c79d0e55fd6915da"></a>
## `ccdQuatLen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@const_ccd_quat_t` | Входной кватернион для измерения нормы либо поворота v. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdQuatLen ( const ccd_quat_t * q )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdQuatLen`](../geo.lm2#L1744):**

```lm2
geo\collision\libccd\ccdQuatLen(input_q)
```

**Реализация в заголовке:** [quat.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-87)

Источник: [quat.h:37](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L37)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatLen](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L37)


<a id="method-capi_e203008ee5d99d0c"></a>
## `ccdQuatLen2`

* INLINES ***

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@const_ccd_quat_t` | Входной кватернион для измерения нормы либо поворота v. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdQuatLen2 ( const ccd_quat_t * q )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdQuatLen2`](../geo.lm2#L1750):**

```lm2
geo\collision\libccd\ccdQuatLen2(input_q)
```

<a id="worked-capi_e203008ee5d99d0c"></a>
**Пример на LMX · `ccdQuatLen2`**

Соберём входные данные для `ccdQuatLen2` в одном описании метода.

```lm2
ReadCcdQuatLen2:
    @geo\collision\libccd\const_ccd_quat_t: q
    return: geo\collision\libccd\ccd_inline_ccd_real_t
    run:
        return: geo\collision\libccd\ccdQuatLen2(q)
```

При вызове `run` получим значение типа `ccd_inline_ccd_real_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [quat.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-75)

Источник: [quat.h:74](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L74) · [quat.h:36](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L36)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatLen2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L36)


<a id="method-capi_f253d37051c5c50e"></a>
## `ccdQuatMul`

q = q * q2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@ccd_quat_t` | Кватернион, изменяемый на месте обращением, нормированием, масштабированием либо умножением справа на q2. † |
| `q2` | `@const_ccd_quat_t` | Правый кватернионный множитель в q = q*q2. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatMul ( ccd_quat_t * q , const ccd_quat_t * q2 )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatMul`](../geo.lm2#L1556):**

```lm2
geo\collision\libccd\ccdQuatMul(input_q input_q2)
```

**Реализация в заголовке:** [quat.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-151)

Источник: [quat.h:49](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L49) · [quat.h:52](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L52)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatMul](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L52)


<a id="method-capi_42616380d128f77b"></a>
## `ccdQuatMul2`

д = а * б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@ccd_quat_t` | Кватернион для записи заданных компонент, поворота по оси и углу либо произведения a*b. † |
| `a` | `@const_ccd_quat_t` | Левый (a) или правый (b) множитель кватернионного произведения a*b. † |
| `b` | `@const_ccd_quat_t` | Левый (a) или правый (b) множитель кватернионного произведения a*b. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatMul2 ( ccd_quat_t * q , const ccd_quat_t * a , const ccd_quat_t * b )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatMul2`](../geo.lm2#L1571):**

```lm2
geo\collision\libccd\ccdQuatMul2(input_q input_a input_b)
```

**Реализация в заголовке:** [quat.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-158)

Источник: [quat.h:54](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L54) · [quat.h:57](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L57)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatMul2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L57)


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

**Форма вызова [`ccdQuatNormalize`](../geo.lm2#L1723):**

```lm2
geo\collision\libccd\ccdQuatNormalize(input_q)
```

**Реализация в заголовке:** [quat.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-106)

Источник: [quat.h:42](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L42)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatNormalize](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L42)


<a id="method-capi_8bc38776e0e76ce2"></a>
## `ccdQuatRotVec`

Поворот вектора v на кватернион q.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@ccd_vec3_t` | Вектор, поворачиваемый на месте кватернионом q. † |
| `q` | `@const_ccd_quat_t` | Входной кватернион для измерения нормы либо поворота v. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatRotVec ( ccd_vec3_t * v , const ccd_quat_t * q )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatRotVec`](../geo.lm2#L1613):**

```lm2
geo\collision\libccd\ccdQuatRotVec(input_v input_q)
```

**Реализация в заголовке:** [quat.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-200)

Источник: [quat.h:68](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L68) · [quat.h:71](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L71)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatRotVec](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L71)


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

**Форма вызова [`ccdQuatScale`](../geo.lm2#L1489):**

```lm2
geo\collision\libccd\ccdQuatScale(input_q input_k)
```

**Реализация в заголовке:** [quat.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-144)

Источник: [quat.h:47](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L47)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatScale](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L47)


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

**Форма вызова [`ccdQuatSet`](../geo.lm2#L1507):**

```lm2
geo\collision\libccd\ccdQuatSet(input_q input_x input_y input_z input_w)
```

**Реализация в заголовке:** [quat.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-92)

Источник: [quat.h:39](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L39)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatSet](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L39)


<a id="method-capi_93240ac296a61c3b"></a>
## `ccdQuatSetAngleAxis`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@ccd_quat_t` | Кватернион для записи заданных компонент, поворота по оси и углу либо произведения a*b. † |
| `angle` | `ccd_real_t` | Угол вращения в радианах. † |
| `axis` | `@const_ccd_vec3_t` | Вектор оси вращения. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdQuatSetAngleAxis ( ccd_quat_t * q , ccd_real_t angle , const ccd_vec3_t * axis )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdQuatSetAngleAxis`](../geo.lm2#L1521):**

```lm2
geo\collision\libccd\ccdQuatSetAngleAxis(input_q input_angle input_axis)
```

**Реализация в заголовке:** [quat.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=ru#line-116)

Источник: [quat.h:44](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L44)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdQuatSetAngleAxis](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L44)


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

**Форма вызова [`ccdSign`](../geo.lm2#L1345):**

```lm2
geo\collision\libccd\ccdSign(input_val)
```

**Реализация в заголовке:** [vec3.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-206)

Источник: [vec3.h:105](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L105) · [vec3.h:106](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L106)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdSign](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L106)


<a id="method-capi_65a3968744a01d79"></a>
## `ccdVec3Add`

Добавляет координаты вектора w к вектору v. v = v + w

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@ccd_vec3_t` | Вектор, обновляемый сложением с w, вычитанием w либо копированием w соответственно. † |
| `w` | `@const_ccd_vec3_t` | Исходный вектор, используемый как слагаемое, вычитаемое или копируемое значение. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Add ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Add`](../geo.lm2#L1626):**

```lm2
geo\collision\libccd\ccdVec3Add(input_v input_w)
```

**Реализация в заголовке:** [vec3.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-299)

Источник: [vec3.h:151](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L151) · [vec3.h:154](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L154)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Add](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L154)


<a id="method-capi_61e04c44a0b49cee"></a>
## `ccdVec3Copy`

v = ш

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@ccd_vec3_t` | Вектор, обновляемый сложением с w, вычитанием w либо копированием w соответственно. † |
| `w` | `@const_ccd_vec3_t` | Исходный вектор, используемый как слагаемое, вычитаемое или копируемое значение. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Copy ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Copy`](../geo.lm2#L1633):**

```lm2
geo\collision\libccd\ccdVec3Copy(input_v input_w)
```

**Реализация в заголовке:** [vec3.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-281)

Источник: [vec3.h:141](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L141) · [vec3.h:144](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L144)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Copy](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L144)


<a id="method-capi_c4ca968e6236c1df"></a>
## `ccdVec3Cross`

Перекрестное произведение: d = a x b.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@ccd_vec3_t` | Вектор для записи векторного произведения a на b. † |
| `a` | `@const_ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |
| `b` | `@const_ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Cross ( ccd_vec3_t * d , const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Cross`](../geo.lm2#L1655):**

```lm2
geo\collision\libccd\ccdVec3Cross(input_d input_a input_b)
```

**Реализация в заголовке:** [vec3.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-329)

Источник: [vec3.h:177](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L177) · [vec3.h:180](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L180)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Cross](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L180)


<a id="method-capi_327f50326bad13d0"></a>
## `ccdVec3Dist2`

Возвращает расстояние между a и b.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |
| `b` | `@const_ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Dist2 ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3Dist2`](../geo.lm2#L1763):**

```lm2
geo\collision\libccd\ccdVec3Dist2(input_a input_b)
```

**Реализация в заголовке:** [vec3.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-267)

Источник: [vec3.h:133](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L133) · [vec3.h:136](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L136)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Dist2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L136)


<a id="method-capi_9ba547e077fffd17"></a>
## `ccdVec3Dot`

Скалярное произведение двух векторов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |
| `b` | `@const_ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Dot ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3Dot`](../geo.lm2#L1770):**

```lm2
geo\collision\libccd\ccdVec3Dot(input_a input_b)
```

**Реализация в заголовке:** [vec3.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-319)

Источник: [vec3.h:172](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L172) · [vec3.h:175](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L175)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Dot](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L175)


<a id="method-capi_9fc95c637d97b8f2"></a>
## `ccdVec3Eq`

Возвращает true, если a и b равны.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@const_ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |
| `b` | `@const_ccd_vec3_t` | Входные трёхмерные векторы для скалярного произведения, расстояния, сравнения или векторного произведения. † |

**Тип результата LMX:** `ccd_inline_int`.

```c
_ccd_inline int ccdVec3Eq ( const ccd_vec3_t * a , const ccd_vec3_t * b )
```

**Нативный результат:** `_ccd_inline int`.

**Форма вызова [`ccdVec3Eq`](../geo.lm2#L1782):**

```lm2
geo\collision\libccd\ccdVec3Eq(input_a input_b)
```

**Реализация в заголовке:** [vec3.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-255)

Источник: [vec3.h:123](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L123) · [vec3.h:126](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L126)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Eq](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L126)


<a id="method-capi_5109b193bd6148bd"></a>
## `ccdVec3Len2`

Возвращает квадрат длины вектора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@const_ccd_vec3_t` | Трёхкомпонентный вектор, у которого читается выбранная координата или квадрат нормы. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Len2 ( const ccd_vec3_t * v )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3Len2`](../geo.lm2#L1792):**

```lm2
geo\collision\libccd\ccdVec3Len2(input_v)
```

**Реализация в заголовке:** [vec3.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-262)

Источник: [vec3.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L128) · [vec3.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L131)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Len2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L131)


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

**Форма вызова [`ccdVec3Normalize`](../geo.lm2#L1734):**

```lm2
geo\collision\libccd\ccdVec3Normalize(input_d)
```

**Реализация в заголовке:** [vec3.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-313)

Источник: [vec3.h:166](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L166) · [vec3.h:169](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L169)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Normalize](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L169)


<a id="method-capi_3a8687f038a297c4"></a>
## `ccdVec3PointSegmentDist2`

Возвращает расстояние^2 от точки P до сегмента ab. Если свидетель не NULL, он заполняется координатами точки, от которой было вычислено расстояние до точки P.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `P` | `@const_ccd_vec3_t` | Точка, квадрат расстояния от которой до отрезка или треугольника вычисляется. † |
| `a` | `@const_ccd_vec3_t` | Конец отрезка или вершина треугольника для вычисления расстояния. † |
| `b` | `@const_ccd_vec3_t` | Конец отрезка или вершина треугольника для вычисления расстояния. † |
| `witness` | `@ccd_vec3_t` | Место для записи ближайшей точки отрезка или треугольника. † |

**Тип результата LMX:** `ccd_real_t`.

```c
CCD_EXPORT ccd_real_t ccdVec3PointSegmentDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , ccd_vec3_t * witness )
```

**Нативный результат:** `ccd_real_t`.

**Форма вызова [`ccdVec3PointSegmentDist2`](../geo.lm2#L1707):**

```lm2
geo\collision\libccd\ccdVec3PointSegmentDist2(input_P input_a input_b input_witness)
```

**Реализация C:** [vec3.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=ru#line-130)

Источник: [vec3.h:183](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L183) · [vec3.h:188](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L188)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3PointSegmentDist2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L188)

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
        double: squared geo\collision\ccdVec3PointSegmentDist2(@point @a @b @nearest)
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
| `P` | `@const_ccd_vec3_t` | Точка, квадрат расстояния от которой до отрезка или треугольника вычисляется. † |
| `a` | `@const_ccd_vec3_t` | Конец отрезка или вершина треугольника для вычисления расстояния. † |
| `b` | `@const_ccd_vec3_t` | Конец отрезка или вершина треугольника для вычисления расстояния. † |
| `c` | `@const_ccd_vec3_t` | Конец отрезка или вершина треугольника для вычисления расстояния. † |
| `witness` | `@ccd_vec3_t` | Место для записи ближайшей точки отрезка или треугольника. † |

**Тип результата LMX:** `ccd_real_t`.

```c
CCD_EXPORT ccd_real_t ccdVec3PointTriDist2 ( const ccd_vec3_t * P , const ccd_vec3_t * a , const ccd_vec3_t * b , const ccd_vec3_t * c , ccd_vec3_t * witness )
```

**Нативный результат:** `ccd_real_t`.

**Форма вызова [`ccdVec3PointTriDist2`](../geo.lm2#L1689):**

```lm2
geo\collision\libccd\ccdVec3PointTriDist2(input_P input_a input_b input_c input_witness)
```

**Реализация C:** [vec3.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=ru#line-137)

Источник: [vec3.h:193](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L193) · [vec3.h:198](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L198)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3PointTriDist2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L198)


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

**Форма вызова [`ccdVec3Scale`](../geo.lm2#L1584):**

```lm2
geo\collision\libccd\ccdVec3Scale(input_d input_k)
```

**Реализация в заголовке:** [vec3.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-306)

Источник: [vec3.h:161](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L161) · [vec3.h:164](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L164)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Scale](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L164)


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

**Форма вызова [`ccdVec3Set`](../geo.lm2#L1600):**

```lm2
geo\collision\libccd\ccdVec3Set(input_v input_x input_y input_z)
```

**Реализация в заголовке:** [vec3.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-274)

Источник: [vec3.h:139](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L139)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Set](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L139)


<a id="method-capi_4bbf79f8cdcee0c5"></a>
## `ccdVec3Sub`

Вычитает координаты вектора w из вектора v. v = v - w

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@ccd_vec3_t` | Вектор, обновляемый сложением с w, вычитанием w либо копированием w соответственно. † |
| `w` | `@const_ccd_vec3_t` | Исходный вектор, используемый как слагаемое, вычитаемое или копируемое значение. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Sub ( ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Sub`](../geo.lm2#L1640):**

```lm2
geo\collision\libccd\ccdVec3Sub(input_v input_w)
```

**Реализация в заголовке:** [vec3.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-286)

Источник: [vec3.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L146) · [vec3.h:149](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L149)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Sub](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L149)


<a id="method-capi_f885b45c72994398"></a>
## `ccdVec3Sub2`

д = v - ш

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `@ccd_vec3_t` | Вектор для записи разности v минус w. † |
| `v` | `@const_ccd_vec3_t` | Уменьшаемый вектор в v минус w. † |
| `w` | `@const_ccd_vec3_t` | Исходный вектор, используемый как слагаемое, вычитаемое или копируемое значение. † |

**Тип результата LMX:** `ccd_inline_void`.

```c
_ccd_inline void ccdVec3Sub2 ( ccd_vec3_t * d , const ccd_vec3_t * v , const ccd_vec3_t * w )
```

**Нативный результат:** `_ccd_inline void`.

**Форма вызова [`ccdVec3Sub2`](../geo.lm2#L1669):**

```lm2
geo\collision\libccd\ccdVec3Sub2(input_d input_v input_w)
```

**Реализация в заголовке:** [vec3.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-292)

Источник: [vec3.h:156](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L156) · [vec3.h:159](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L159)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Sub2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L159)


<a id="method-capi_d58b5c578838b73b"></a>
## `ccdVec3X`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@const_ccd_vec3_t` | Трёхкомпонентный вектор, у которого читается выбранная координата или квадрат нормы. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3X ( const ccd_vec3_t * v )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3X`](../geo.lm2#L1797):**

```lm2
geo\collision\libccd\ccdVec3X(input_v)
```

**Реализация в заголовке:** [vec3.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-240)

Источник: [vec3.h:119](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L119)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3X](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L119)


<a id="method-capi_a95d6466c4e2de16"></a>
## `ccdVec3Y`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@const_ccd_vec3_t` | Трёхкомпонентный вектор, у которого читается выбранная координата или квадрат нормы. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Y ( const ccd_vec3_t * v )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3Y`](../geo.lm2#L1802):**

```lm2
geo\collision\libccd\ccdVec3Y(input_v)
```

**Реализация в заголовке:** [vec3.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-245)

Источник: [vec3.h:120](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L120)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Y](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L120)


<a id="method-capi_c6ff774bbae17ca2"></a>
## `ccdVec3Z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `@const_ccd_vec3_t` | Трёхкомпонентный вектор, у которого читается выбранная координата или квадрат нормы. † |

**Тип результата LMX:** `ccd_inline_ccd_real_t`.

```c
_ccd_inline ccd_real_t ccdVec3Z ( const ccd_vec3_t * v )
```

**Нативный результат:** `_ccd_inline ccd_real_t`.

**Форма вызова [`ccdVec3Z`](../geo.lm2#L1807):**

```lm2
geo\collision\libccd\ccdVec3Z(input_v)
```

**Реализация в заголовке:** [vec3.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=ru#line-250)

Источник: [vec3.h:121](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L121)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Обнаружение столкновений](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D0%BD%D0%B0%D1%80%D1%83%D0%B6%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D1%82%D0%BE%D0%BB%D0%BA%D0%BD%D0%BE%D0%B2%D0%B5%D0%BD%D0%B8%D0%B9) · [Репозиторий: libccd: ccdVec3Z](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L121)
