# base:linmath — справка по методам

Закреплённая версия исходников: `snapshot 2022-06-19`. Лицензия: WTFPL-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_a91b25f97bef8e88"></a>
## `mat4x4_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи суммы a + b. † |
| `a` | `mat4x4_const` | Левый матричный операнд; умножение вычисляет a на b. † |
| `b` | `mat4x4_const` | Правый матричный операнд; умножение вычисляет a на b. † |

```c
static inline void mat4x4_add ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_add`](../math.lm2#L34409):**

```lm2
math\linear\linmath\mat4x4_add(input_M input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-140)

Источник: [linmath.h:140](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L140)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L140)


<a id="method-capi_8ccb6d15de0c0dc7"></a>
## `mat4x4_arcball`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `mat4x4` | Матрица для записи M после поворота между двумя позициями виртуального трекбола. † |
| `M` | `mat4x4_const` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `_a` | `vec2_const` | Начальная (a) или конечная (b) двумерная позиция, проецируемая на виртуальный трекбол. † |
| `_b` | `vec2_const` | Начальная (a) или конечная (b) двумерная позиция, проецируемая на виртуальный трекбол. † |
| `s` | `float` | Множитель угла между двумя проецированными позициями трекбола. † |

```c
static inline void mat4x4_arcball ( mat4x4 R , mat4x4 const M , vec2 const _a , vec2 const _b , float s )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_arcball`](../math.lm2#L34453):**

```lm2
math\linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-576)

Источник: [linmath.h:576](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L576)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_arcball](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L576)


<a id="method-capi_09c54dc7816ec8e4"></a>
## `mat4x4_col`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи выбранной строки или столбца матрицы. † |
| `M` | `mat4x4_const` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `i` | `int` | Индекс копируемого столбца матрицы, начиная с нуля. † |

```c
static inline void mat4x4_col ( vec4 r , mat4x4 const M , int i )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_col`](../math.lm2#L34721):**

```lm2
math\linear\linmath\mat4x4_col(input_r input_M input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-125)

Источник: [linmath.h:125](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L125)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_col](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L125)


<a id="method-capi_8dea46093a5fda1a"></a>
## `mat4x4_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи копии N. † |
| `N` | `mat4x4_const` | Исходная матрица для копирования или транспонирования. † |

```c
static inline void mat4x4_dup ( mat4x4 M , mat4x4 const N )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_dup`](../math.lm2#L34295):**

```lm2
math\linear\linmath\mat4x4_dup(input_M input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-113)

Источник: [linmath.h:113](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L113)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L113)


<a id="method-capi_7548bf46b7a529f0"></a>
## `mat4x4_from_quat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи матрицы поворота из q. † |
| `q` | `quat_const` | Кватернион, задающий поворот либо значение для сопряжения. † |

```c
static inline void mat4x4_from_quat ( mat4x4 M , quat const q )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_from_quat`](../math.lm2#L34464):**

```lm2
math\linear\linmath\mat4x4_from_quat(input_M input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-502)

Источник: [linmath.h:502](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L502)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_from_quat](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L502)


<a id="method-capi_9b2da424afddb6fa"></a>
## `mat4x4_from_vec3_mul_outer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи внешнего произведения a и b в левом верхнем блоке 3×3. † |
| `a` | `vec3_const` | Трёхкомпонентный векторный операнд внешнего произведения. † |
| `b` | `vec3_const` | Трёхкомпонентный векторный операнд внешнего произведения. † |

```c
static inline void mat4x4_from_vec3_mul_outer ( mat4x4 M , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_from_vec3_mul_outer`](../math.lm2#L34477):**

```lm2
math\linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-202)

Источник: [linmath.h:202](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L202)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_from_vec3_mul_outer](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L202)


<a id="method-capi_c977f362f4cc7b41"></a>
## `mat4x4_frustum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи матрицы перспективной проекции по заданным плоскостям отсечения. † |
| `l` | `float` | Положение левой плоскости отсечения. † |
| `r` | `float` | Положение правой плоскости отсечения. † |
| `b` | `float` | Положение нижней плоскости отсечения. † |
| `t` | `float` | Положение верхней плоскости отсечения. † |
| `n` | `float` | Положение ближней плоскости отсечения. † |
| `f` | `float` | Положение дальней плоскости отсечения. † |

```c
static inline void mat4x4_frustum ( mat4x4 M , float l , float r , float b , float t , float n , float f )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_frustum`](../math.lm2#L34273):**

```lm2
math\linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-342)

Источник: [linmath.h:342](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L342)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: linmath: mat4x4_frustum](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L342)


<a id="method-capi_8afa026c8a3953bb"></a>
## `mat4x4_identity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи единичной матрицы 4×4. † |

```c
static inline void mat4x4_identity ( mat4x4 M )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_identity`](../math.lm2#L34196):**

```lm2
math\linear\linmath\mat4x4_identity(input_M)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-106)

Источник: [linmath.h:106](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L106)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_identity](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L106)


<a id="method-capi_dd82e666a6bd6b54"></a>
## `mat4x4_invert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `mat4x4` | Матрица для записи обратной матрицы M. † |
| `M` | `mat4x4_const` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |

```c
static inline void mat4x4_invert ( mat4x4 T , mat4x4 const M )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_invert`](../math.lm2#L34321):**

```lm2
math\linear\linmath\mat4x4_invert(input_T input_M)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-278)

Источник: [linmath.h:278](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L278)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_invert](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L278)


<a id="method-capi_6ad1151670490ac7"></a>
## `mat4x4_look_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `mat4x4` | Матрица для записи матрицы вида по eye, center и up. † |
| `eye` | `vec3_const` | Положение камеры в системе координат сцены. † |
| `center` | `vec3_const` | Точка, на которую направлена камера. † |
| `up` | `vec3_const` | Опорное направление вверх для построения базиса вида. † |

```c
static inline void mat4x4_look_at ( mat4x4 m , vec3 const eye , vec3 const center , vec3 const up )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_look_at`](../math.lm2#L34492):**

```lm2
math\linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-400)

Источник: [linmath.h:400](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L400)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: linmath: mat4x4_look_at](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L400)


<a id="method-capi_7597625fb04e8871"></a>
## `mat4x4_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи матричного произведения a на b. † |
| `a` | `mat4x4_const` | Левый матричный операнд; умножение вычисляет a на b. † |
| `b` | `mat4x4_const` | Правый матричный операнд; умножение вычисляет a на b. † |

```c
static inline void mat4x4_mul ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_mul`](../math.lm2#L34416):**

```lm2
math\linear\linmath\mat4x4_mul(input_M input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-165)

Источник: [linmath.h:165](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L165)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_mul](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L165)


<a id="method-capi_7b5a96bd2f0100e4"></a>
## `mat4x4_mul_vec4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи произведения M на v. † |
| `M` | `mat4x4_const` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `v` | `vec4_const` | Вектор, который слева умножается на M. † |

```c
static inline void mat4x4_mul_vec4 ( vec4 r , mat4x4 const M , vec4 const v )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_mul_vec4`](../math.lm2#L34741):**

```lm2
math\linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-176)

Источник: [linmath.h:176](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L176)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_mul_vec4](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L176)


<a id="method-capi_b1084dc8db452964"></a>
## `mat4x4_ortho`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи матрицы ортографической проекции по заданным плоскостям отсечения. † |
| `l` | `float` | Положение левой плоскости отсечения. † |
| `r` | `float` | Положение правой плоскости отсечения. † |
| `b` | `float` | Положение нижней плоскости отсечения. † |
| `t` | `float` | Положение верхней плоскости отсечения. † |
| `n` | `float` | Положение ближней плоскости отсечения. † |
| `f` | `float` | Положение дальней плоскости отсечения. † |

```c
static inline void mat4x4_ortho ( mat4x4 M , float l , float r , float b , float t , float n , float f )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_ortho`](../math.lm2#L34284):**

```lm2
math\linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-358)

Источник: [linmath.h:358](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L358)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: linmath: mat4x4_ortho](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L358)


<a id="method-capi_6d4d0c7a2a64debd"></a>
## `mat4x4_orthonormalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `mat4x4` | Матрица для записи M с ортонормированными тремя пространственными базисными столбцами. † |
| `M` | `mat4x4_const` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |

```c
static inline void mat4x4_orthonormalize ( mat4x4 R , mat4x4 const M )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_orthonormalize`](../math.lm2#L34311):**

```lm2
math\linear\linmath\mat4x4_orthonormalize(input_R input_M)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-319)

Источник: [linmath.h:319](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L319)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_orthonormalize](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L319)


<a id="method-capi_3faf16e0c33c8372"></a>
## `mat4x4_perspective`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `mat4x4` | Матрица для записи матрицы перспективной проекции по углу обзора и отношению сторон. † |
| `y_fov` | `float` | Вертикальный угол обзора в радианах. † |
| `aspect` | `float` | Отношение ширины области просмотра к её высоте. † |
| `n` | `float` | Расстояние до ближней (n) или дальней (f) плоскости отсечения. † |
| `f` | `float` | Расстояние до ближней (n) или дальней (f) плоскости отсечения. † |

```c
static inline void mat4x4_perspective ( mat4x4 m , float y_fov , float aspect , float n , float f )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_perspective`](../math.lm2#L34252):**

```lm2
math\linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-374)

Источник: [linmath.h:374](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L374)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Репозиторий: linmath: mat4x4_perspective](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L374)


<a id="method-capi_a590700f113d9380"></a>
## `mat4x4_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `mat4x4` | Матрица для записи M после поворота вокруг заданной оси. † |
| `M` | `mat4x4_const` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `x` | `float` | Компонента X оси вращения. † |
| `y` | `float` | Компонента Y оси вращения. † |
| `z` | `float` | Компонента Z оси вращения. † |
| `angle` | `float` | Угол поворота в радианах. † |

```c
static inline void mat4x4_rotate ( mat4x4 R , mat4x4 const M , float x , float y , float z , float angle )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_rotate`](../math.lm2#L34396):**

```lm2
math\linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-208)

Источник: [linmath.h:208](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L208)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_rotate](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L208)


<a id="method-capi_a778bbc83299b418"></a>
## `mat4x4_rotate_X`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `mat4x4` | Матрица для записи M после поворота вокруг оси X. † |
| `M` | `mat4x4_const` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `angle` | `float` | Угол поворота в радианах. † |

```c
static inline void mat4x4_rotate_X ( mat4x4 Q , mat4x4 const M , float angle )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_rotate_X`](../math.lm2#L34346):**

```lm2
math\linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-242)

Источник: [linmath.h:242](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L242)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_rotate_X](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L242)


<a id="method-capi_9f9f4d15de279a44"></a>
## `mat4x4_rotate_Y`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `mat4x4` | Матрица для записи M после поворота вокруг оси Y. † |
| `M` | `mat4x4_const` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `angle` | `float` | Угол поворота в радианах. † |

```c
static inline void mat4x4_rotate_Y ( mat4x4 Q , mat4x4 const M , float angle )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_rotate_Y`](../math.lm2#L34353):**

```lm2
math\linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-254)

Источник: [linmath.h:254](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L254)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_rotate_Y](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L254)


<a id="method-capi_e789b9cc963d2cd5"></a>
## `mat4x4_rotate_Z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `mat4x4` | Матрица для записи M после поворота вокруг оси Z. † |
| `M` | `mat4x4_const` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `angle` | `float` | Угол поворота в радианах. † |

```c
static inline void mat4x4_rotate_Z ( mat4x4 Q , mat4x4 const M , float angle )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_rotate_Z`](../math.lm2#L34360):**

```lm2
math\linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-266)

Источник: [linmath.h:266](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L266)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_rotate_Z](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L266)


<a id="method-capi_2a297bc79c9925f4"></a>
## `mat4x4_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи выбранной строки или столбца матрицы. † |
| `M` | `mat4x4_const` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `i` | `int` | Индекс копируемой строки матрицы, начиная с нуля. † |

```c
static inline void mat4x4_row ( vec4 r , mat4x4 const M , int i )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_row`](../math.lm2#L34728):**

```lm2
math\linear\linmath\mat4x4_row(input_r input_M input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-119)

Источник: [linmath.h:119](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L119)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_row](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L119)


<a id="method-capi_e83854fb6389a433"></a>
## `mat4x4_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи матрицы a, умноженной на k. † |
| `a` | `mat4x4_const` | Исходная матрица, столбцы которой масштабируются при записи результата. † |
| `k` | `float` | Скалярный множитель каждого элемента матрицы. † |

```c
static inline void mat4x4_scale ( mat4x4 M , mat4x4 const a , float k )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_scale`](../math.lm2#L34334):**

```lm2
math\linear\linmath\mat4x4_scale(input_M input_a input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-152)

Источник: [linmath.h:152](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L152)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L152)


<a id="method-capi_7dbff20d15e52dc9"></a>
## `mat4x4_scale_aniso`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи матрицы a с первыми тремя столбцами, умноженными на x, y и z. † |
| `a` | `mat4x4_const` | Исходная матрица, столбцы которой масштабируются при записи результата. † |
| `x` | `float` | Множитель базисного столбца X. † |
| `y` | `float` | Множитель базисного столбца Y. † |
| `z` | `float` | Множитель базисного столбца Z. † |

```c
static inline void mat4x4_scale_aniso ( mat4x4 M , mat4x4 const a , float x , float y , float z )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_scale_aniso`](../math.lm2#L34377):**

```lm2
math\linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-158)

Источник: [linmath.h:158](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L158)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_scale_aniso](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L158)


<a id="method-capi_73a57e9e7bcc3072"></a>
## `mat4x4_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи разности a - b. † |
| `a` | `mat4x4_const` | Левый матричный операнд; умножение вычисляет a на b. † |
| `b` | `mat4x4_const` | Правый матричный операнд; умножение вычисляет a на b. † |

```c
static inline void mat4x4_sub ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_sub`](../math.lm2#L34423):**

```lm2
math\linear\linmath\mat4x4_sub(input_M input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-146)

Источник: [linmath.h:146](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L146)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L146)


<a id="method-capi_6fad30afe3ef34b2"></a>
## `mat4x4_translate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `mat4x4` | Матрица для записи матрицы переноса на x, y, z. † |
| `x` | `float` | Величина переноса вдоль оси X. † |
| `y` | `float` | Величина переноса вдоль оси Y. † |
| `z` | `float` | Величина переноса вдоль оси Z. † |

```c
static inline void mat4x4_translate ( mat4x4 T , float x , float y , float z )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_translate`](../math.lm2#L34235):**

```lm2
math\linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-185)

Источник: [linmath.h:185](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L185)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_translate](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L185)


<a id="method-capi_eb22c9b9f7de5934"></a>
## `mat4x4_translate_in_place`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица, столбец переноса которой обновляется с учётом текущего базиса. † |
| `x` | `float` | Величина переноса вдоль оси X. † |
| `y` | `float` | Величина переноса вдоль оси Y. † |
| `z` | `float` | Величина переноса вдоль оси Z. † |

```c
static inline void mat4x4_translate_in_place ( mat4x4 M , float x , float y , float z )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_translate_in_place`](../math.lm2#L34221):**

```lm2
math\linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-192)

Источник: [linmath.h:192](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L192)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_translate_in_place](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L192)


<a id="method-capi_8468552a2a3fa44b"></a>
## `mat4x4_transpose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи транспонированной N. † |
| `N` | `mat4x4_const` | Исходная матрица для копирования или транспонирования. † |

```c
static inline void mat4x4_transpose ( mat4x4 M , mat4x4 const N )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_transpose`](../math.lm2#L34301):**

```lm2
math\linear\linmath\mat4x4_transpose(input_M input_N)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-131)

Источник: [linmath.h:131](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L131)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4_transpose](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L131)


<a id="method-capi_eb29e7bbed411826"></a>
## `mat4x4o_mul_quat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `mat4x4` | Матрица для записи ортогонального базиса после кватернионного поворота. † |
| `M` | `mat4x4_const` | Ортогональная исходная матрица, пространственные столбцы которой поворачиваются кватернионом q. † |
| `q` | `quat_const` | Кватернион, задающий поворот либо значение для сопряжения. † |

```c
static inline void mat4x4o_mul_quat ( mat4x4 R , mat4x4 const M , quat const q )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4o_mul_quat`](../math.lm2#L34436):**

```lm2
math\linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-532)

Источник: [linmath.h:532](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L532)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: mat4x4o_mul_quat](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L532)


<a id="method-capi_0c6ed2899402f2dd"></a>
## `quat_conj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `quat` | Кватернион для записи сопряжённого q. † |
| `q` | `quat_const` | Кватернион, задающий поворот либо значение для сопряжения. † |

```c
static inline void quat_conj ( quat r , quat const q )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_conj`](../math.lm2#L34527):**

```lm2
math\linear\linmath\quat_conj(input_r input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-467)

Источник: [linmath.h:467](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L467)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: quat_conj](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L467)


<a id="method-capi_3ac1e07691cec9fe"></a>
## `quat_from_mat4x4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `quat` | Кватернион, извлекаемый из части матрицы M, задающей поворот. † |
| `M` | `mat4x4_const` | Матрица, блок поворота 3×3 которой преобразуется в кватернион. † |

```c
static inline void quat_from_mat4x4 ( quat q , mat4x4 const M )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_from_mat4x4`](../math.lm2#L34516):**

```lm2
math\linear\linmath\quat_from_mat4x4(input_q input_M)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-546)

Источник: [linmath.h:546](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L546)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: quat_from_mat4x4](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L546)


<a id="method-capi_8bcc1fee37f014fc"></a>
## `quat_identity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `quat` | Кватернион для записи тождественного поворота (0,0,0,1). † |

```c
static inline void quat_identity ( quat q )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_identity`](../math.lm2#L34847):**

```lm2
math\linear\linmath\quat_identity(input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-449)

Источник: [linmath.h:449](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L449)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: quat_identity](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L449)


<a id="method-capi_820f9701500fc647"></a>
## `quat_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `quat` | Кватернион для записи произведения Гамильтона p на q. † |
| `p` | `quat_const` | Кватернионный операнд упорядоченного произведения Гамильтона p на q. † |
| `q` | `quat_const` | Кватернионный операнд упорядоченного произведения Гамильтона p на q. † |

```c
static inline void quat_mul ( quat r , quat const p , quat const q )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_mul`](../math.lm2#L34540):**

```lm2
math\linear\linmath\quat_mul(input_r input_p input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-454)

Источник: [linmath.h:454](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L454)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: quat_mul](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L454)


<a id="method-capi_2dbf83450b655fa5"></a>
## `quat_mul_vec3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи v после поворота кватернионом q. † |
| `q` | `quat_const` | Кватернион, задающий поворот либо значение для сопряжения. † |
| `v` | `vec3_const` | Трёхмерный вектор для поворота кватернионом q. † |

```c
static inline void quat_mul_vec3 ( vec3 r , quat const q , vec3 const v )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_mul_vec3`](../math.lm2#L34621):**

```lm2
math\linear\linmath\quat_mul_vec3(input_r input_q input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-482)

Источник: [linmath.h:482](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L482)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: quat_mul_vec3](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L482)


<a id="method-capi_6ddda6f6d81b91bc"></a>
## `quat_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `quat` | Кватернион, строящийся по оси и углу. † |
| `angle` | `float` | Угол поворота в радианах. † |
| `axis` | `vec3_const` | Ось вращения; реализация нормирует её перед построением кватерниона. † |

```c
static inline void quat_rotate ( quat r , float angle , vec3 const axis )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_rotate`](../math.lm2#L34505):**

```lm2
math\linear\linmath\quat_rotate(input_r input_angle input_axis)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-474)

Источник: [linmath.h:474](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L474)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: quat_rotate](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L474)


<a id="method-capi_7c57a17e3e2a4640"></a>
## `vec2_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи покомпонентной суммы a + b. † |
| `a` | `vec2_const` | Первый векторный операнд операции покомпонентного сложения. † |
| `b` | `vec2_const` | Второй векторный операнд операции покомпонентного сложения. † |

```c
static inline void vec2_add ( vec2 r , vec2 const a , vec2 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_add`](../math.lm2#L34587):**

```lm2
math\linear\linmath\vec2_add(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec2_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_816ed4ecb7343a99"></a>
## `vec2_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи копии src. † |
| `src` | `vec2_const` | Исходный вектор для покомпонентного копирования. † |

```c
static inline void vec2_dup ( vec2 r , vec2 const src )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_dup`](../math.lm2#L34551):**

```lm2
math\linear\linmath\vec2_dup(input_r input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec2_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_5c0df10b87cda4a9"></a>
## `vec2_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `vec2_const` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

**Тип результата LMX:** `float`.

```c
static inline float vec2_len ( vec2 const v )
```

**Нативный результат:** `float`.

**Форма вызова [`vec2_len`](../math.lm2#L34898):**

```lm2
math\linear\linmath\vec2_len(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec2_len](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_6fe99029c7aadc88"></a>
## `vec2_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи покомпонентного максимума a и b. † |
| `a` | `vec2_const` | Первый векторный операнд операции покомпонентного максимума. † |
| `b` | `vec2_const` | Второй векторный операнд операции покомпонентного максимума. † |

```c
static inline void vec2_max ( vec2 r , vec2 const a , vec2 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_max`](../math.lm2#L34594):**

```lm2
math\linear\linmath\vec2_max(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec2_max](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_4526a73f6e67a342"></a>
## `vec2_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи покомпонентного минимума a и b. † |
| `a` | `vec2_const` | Первый векторный операнд операции покомпонентного минимума. † |
| `b` | `vec2_const` | Второй векторный операнд операции покомпонентного минимума. † |

```c
static inline void vec2_min ( vec2 r , vec2 const a , vec2 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_min`](../math.lm2#L34601):**

```lm2
math\linear\linmath\vec2_min(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec2_min](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_bef171615258660d"></a>
## `vec2_mul_inner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `vec2_const` | Первый векторный операнд операции скалярного произведения. † |
| `b` | `vec2_const` | Второй векторный операнд операции скалярного произведения. † |

**Тип результата LMX:** `float`.

```c
static inline float vec2_mul_inner ( vec2 const a , vec2 const b )
```

**Нативный результат:** `float`.

**Форма вызова [`vec2_mul_inner`](../math.lm2#L34889):**

```lm2
math\linear\linmath\vec2_mul_inner(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec2_mul_inner](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_36efb80671c9a764"></a>
## `vec2_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи вектора v, делённого на его евклидову длину. † |
| `v` | `vec2_const` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

```c
static inline void vec2_norm ( vec2 r , vec2 const v )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_norm`](../math.lm2#L34561):**

```lm2
math\linear\linmath\vec2_norm(input_r input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec2_norm](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_39048a8e9f420dac"></a>
## `vec2_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи вектора v, умноженного на скаляр s. † |
| `v` | `vec2_const` | Вектор, компоненты которого умножаются на s. † |
| `s` | `const_float` | Скалярный множитель каждой компоненты v. † |

```c
static inline void vec2_scale ( vec2 r , vec2 const v , float const s )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_scale`](../math.lm2#L34574):**

```lm2
math\linear\linmath\vec2_scale(input_r input_v input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec2_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_bb351ab02faf5012"></a>
## `vec2_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи покомпонентной разности a - b. † |
| `a` | `vec2_const` | Первый векторный операнд операции покомпонентного вычитания. † |
| `b` | `vec2_const` | Второй векторный операнд операции покомпонентного вычитания. † |

```c
static inline void vec2_sub ( vec2 r , vec2 const a , vec2 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_sub`](../math.lm2#L34608):**

```lm2
math\linear\linmath\vec2_sub(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:70](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec2_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L70)


<a id="method-capi_8837e9f7a560dfec"></a>
## `vec3_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи покомпонентной суммы a + b. † |
| `a` | `vec3_const` | Первый векторный операнд операции покомпонентного сложения. † |
| `b` | `vec3_const` | Второй векторный операнд операции покомпонентного сложения. † |

```c
static inline void vec3_add ( vec3 r , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_add`](../math.lm2#L34668):**

```lm2
math\linear\linmath\vec3_add(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_a86acfcb885e9437"></a>
## `vec3_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи копии src. † |
| `src` | `vec3_const` | Исходный вектор для покомпонентного копирования. † |

```c
static inline void vec3_dup ( vec3 r , vec3 const src )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_dup`](../math.lm2#L34632):**

```lm2
math\linear\linmath\vec3_dup(input_r input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_42d5cad74d4b3777"></a>
## `vec3_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `vec3_const` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

**Тип результата LMX:** `float`.

```c
static inline float vec3_len ( vec3 const v )
```

**Нативный результат:** `float`.

**Форма вызова [`vec3_len`](../math.lm2#L34939):**

```lm2
math\linear\linmath\vec3_len(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_len](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_125370c9e087d9bb"></a>
## `vec3_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи покомпонентного максимума a и b. † |
| `a` | `vec3_const` | Первый векторный операнд операции покомпонентного максимума. † |
| `b` | `vec3_const` | Второй векторный операнд операции покомпонентного максимума. † |

```c
static inline void vec3_max ( vec3 r , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_max`](../math.lm2#L34675):**

```lm2
math\linear\linmath\vec3_max(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_max](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_cc37153428952ed4"></a>
## `vec3_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи покомпонентного минимума a и b. † |
| `a` | `vec3_const` | Первый векторный операнд операции покомпонентного минимума. † |
| `b` | `vec3_const` | Второй векторный операнд операции покомпонентного минимума. † |

```c
static inline void vec3_min ( vec3 r , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_min`](../math.lm2#L34682):**

```lm2
math\linear\linmath\vec3_min(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_min](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_c2c0d25870ffffef"></a>
## `vec3_mul_cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи векторного произведения первых трёх компонент a и b. † |
| `a` | `vec3_const` | Первый векторный операнд операции векторного произведения. † |
| `b` | `vec3_const` | Второй векторный операнд операции векторного произведения. † |

```c
static inline void vec3_mul_cross ( vec3 r , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_mul_cross`](../math.lm2#L34689):**

```lm2
math\linear\linmath\vec3_mul_cross(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-74)

Источник: [linmath.h:74](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L74)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_mul_cross](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L74)


<a id="method-capi_02d076ab6e28e8e5"></a>
## `vec3_mul_inner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `vec3_const` | Первый векторный операнд операции скалярного произведения. † |
| `b` | `vec3_const` | Второй векторный операнд операции скалярного произведения. † |

**Тип результата LMX:** `float`.

```c
static inline float vec3_mul_inner ( vec3 const a , vec3 const b )
```

**Нативный результат:** `float`.

**Форма вызова [`vec3_mul_inner`](../math.lm2#L34930):**

```lm2
math\linear\linmath\vec3_mul_inner(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_mul_inner](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_d08e79c165afb3f4"></a>
## `vec3_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи вектора v, делённого на его евклидову длину. † |
| `v` | `vec3_const` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

```c
static inline void vec3_norm ( vec3 r , vec3 const v )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_norm`](../math.lm2#L34642):**

```lm2
math\linear\linmath\vec3_norm(input_r input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_norm](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_763aa2eac7af0f53"></a>
## `vec3_reflect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи v - 2 dot(v,n) n. † |
| `v` | `vec3_const` | Исходный вектор в формуле отражения v - 2 dot(v,n) n. † |
| `n` | `vec3_const` | Нормаль поверхности в формуле отражения; функция не нормирует её. † |

```c
static inline void vec3_reflect ( vec3 r , vec3 const v , vec3 const n )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_reflect`](../math.lm2#L34708):**

```lm2
math\linear\linmath\vec3_reflect(input_r input_v input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-81)

Источник: [linmath.h:81](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L81)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_reflect](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L81)


<a id="method-capi_47a40462dc5b626b"></a>
## `vec3_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи вектора v, умноженного на скаляр s. † |
| `v` | `vec3_const` | Вектор, компоненты которого умножаются на s. † |
| `s` | `const_float` | Скалярный множитель каждой компоненты v. † |

```c
static inline void vec3_scale ( vec3 r , vec3 const v , float const s )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_scale`](../math.lm2#L34655):**

```lm2
math\linear\linmath\vec3_scale(input_r input_v input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_70258d73d1786e94"></a>
## `vec3_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи покомпонентной разности a - b. † |
| `a` | `vec3_const` | Первый векторный операнд операции покомпонентного вычитания. † |
| `b` | `vec3_const` | Второй векторный операнд операции покомпонентного вычитания. † |

```c
static inline void vec3_sub ( vec3 r , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_sub`](../math.lm2#L34696):**

```lm2
math\linear\linmath\vec3_sub(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:71](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec3_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L71)


<a id="method-capi_1054cdafabdcde67"></a>
## `vec4_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи покомпонентной суммы a + b. † |
| `a` | `vec4_const` | Первый векторный операнд операции покомпонентного сложения. † |
| `b` | `vec4_const` | Второй векторный операнд операции покомпонентного сложения. † |

```c
static inline void vec4_add ( vec4 r , vec4 const a , vec4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_add`](../math.lm2#L34788):**

```lm2
math\linear\linmath\vec4_add(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_add](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_592e2f3698f98abf"></a>
## `vec4_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи копии src. † |
| `src` | `vec4_const` | Исходный вектор для покомпонентного копирования. † |

```c
static inline void vec4_dup ( vec4 r , vec4 const src )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_dup`](../math.lm2#L34752):**

```lm2
math\linear\linmath\vec4_dup(input_r input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_dup](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_fb32102f2f826c46"></a>
## `vec4_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `vec4_const` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

**Тип результата LMX:** `float`.

```c
static inline float vec4_len ( vec4 const v )
```

**Нативный результат:** `float`.

**Форма вызова [`vec4_len`](../math.lm2#L34980):**

```lm2
math\linear\linmath\vec4_len(input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_len](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_c2577f0dc927051e"></a>
## `vec4_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи покомпонентного максимума a и b. † |
| `a` | `vec4_const` | Первый векторный операнд операции покомпонентного максимума. † |
| `b` | `vec4_const` | Второй векторный операнд операции покомпонентного максимума. † |

```c
static inline void vec4_max ( vec4 r , vec4 const a , vec4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_max`](../math.lm2#L34795):**

```lm2
math\linear\linmath\vec4_max(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_max](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_390b861e222afb84"></a>
## `vec4_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи покомпонентного минимума a и b. † |
| `a` | `vec4_const` | Первый векторный операнд операции покомпонентного минимума. † |
| `b` | `vec4_const` | Второй векторный операнд операции покомпонентного минимума. † |

```c
static inline void vec4_min ( vec4 r , vec4 const a , vec4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_min`](../math.lm2#L34802):**

```lm2
math\linear\linmath\vec4_min(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_min](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_2e7fc4260d3a971f"></a>
## `vec4_mul_cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи векторного произведения первых трёх компонент a и b. † |
| `a` | `vec4_const` | Первый векторный операнд операции векторного произведения. † |
| `b` | `vec4_const` | Второй векторный операнд операции векторного произведения. † |

```c
static inline void vec4_mul_cross ( vec4 r , vec4 const a , vec4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_mul_cross`](../math.lm2#L34809):**

```lm2
math\linear\linmath\vec4_mul_cross(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-89)

Источник: [linmath.h:89](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L89)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_mul_cross](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L89)


<a id="method-capi_9b1fb88d351e0ac6"></a>
## `vec4_mul_inner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `vec4_const` | Первый векторный операнд операции скалярного произведения. † |
| `b` | `vec4_const` | Второй векторный операнд операции скалярного произведения. † |

**Тип результата LMX:** `float`.

```c
static inline float vec4_mul_inner ( vec4 const a , vec4 const b )
```

**Нативный результат:** `float`.

**Форма вызова [`vec4_mul_inner`](../math.lm2#L34971):**

```lm2
math\linear\linmath\vec4_mul_inner(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_mul_inner](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_9208b0b639fad5d1"></a>
## `vec4_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи вектора v, делённого на его евклидову длину. † |
| `v` | `vec4_const` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

```c
static inline void vec4_norm ( vec4 r , vec4 const v )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_norm`](../math.lm2#L34762):**

```lm2
math\linear\linmath\vec4_norm(input_r input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_norm](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_842a6b2a5bc01aa4"></a>
## `vec4_reflect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи v - 2 dot(v,n) n. † |
| `v` | `vec4_const` | Исходный вектор в формуле отражения v - 2 dot(v,n) n. † |
| `n` | `vec4_const` | Нормаль поверхности в формуле отражения; функция не нормирует её. † |

```c
static inline void vec4_reflect ( vec4 r , vec4 const v , vec4 const n )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_reflect`](../math.lm2#L34828):**

```lm2
math\linear\linmath\vec4_reflect(input_r input_v input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-97)

Источник: [linmath.h:97](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L97)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_reflect](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L97)


<a id="method-capi_7ad0cbf141e70f42"></a>
## `vec4_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи вектора v, умноженного на скаляр s. † |
| `v` | `vec4_const` | Вектор, компоненты которого умножаются на s. † |
| `s` | `const_float` | Скалярный множитель каждой компоненты v. † |

```c
static inline void vec4_scale ( vec4 r , vec4 const v , float const s )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_scale`](../math.lm2#L34775):**

```lm2
math\linear\linmath\vec4_scale(input_r input_v input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_scale](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)


<a id="method-capi_8633c19e00659e77"></a>
## `vec4_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи покомпонентной разности a - b. † |
| `a` | `vec4_const` | Первый векторный операнд операции покомпонентного вычитания. † |
| `b` | `vec4_const` | Второй векторный операнд операции покомпонентного вычитания. † |

```c
static inline void vec4_sub ( vec4 r , vec4 const a , vec4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_sub`](../math.lm2#L34816):**

```lm2
math\linear\linmath\vec4_sub(input_r input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14)

Источник: [linmath.h:72](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: linmath: vec4_sub](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L72)
