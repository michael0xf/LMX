# base:linmath — справка по методам

Закреплённая версия исходников: `snapshot 2022-06-19`. Лицензия: WTFPL-2.0.

<a id="example"></a>
## Пример на LMX · `vec2_len`

Из начальной точки нужно пройти на 3 единицы вправо и на 4 вверх. Вектор `displacement` содержит эти две координаты.

```lm2
RoundTrip:
    const: math\linear\linmath\vec2: displacement
    return: float
    run:
        float: distance := math\linear\linmath\vec2_len(displacement)
        return: distance * 2.0
```

Прямое расстояние равно 5 по теореме Пифагора. Путь туда и обратно имеет длину 10.

[`vec2_len`](#method-capi_5c0df10b87cda4a9)

## Практические примеры

- [Поворот направления на четверть оборота](#scenario-linmath-quaternion-turn)
- [Отражение скорости от плоскости](#scenario-linmath-reflection)
- [Перенос точки и обратное преобразование](#scenario-linmath-transform-roundtrip)
- [Площадь треугольника и нормаль поверхности](#scenario-linmath-triangle-normal)
- [Направление движения и один шаг](#scenario-linmath-unit-direction)

## Примеры вызовов

[`vec2_mul_inner`](#worked-capi_bef171615258660d) · [`vec3_len`](#worked-capi_42d5cad74d4b3777) · [`vec4_len`](#worked-capi_fb32102f2f826c46)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_a91b25f97bef8e88"></a>
## `mat4x4_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи суммы a + b. † |
| `a` | `const: mat4x4` | Левый матричный операнд; умножение вычисляет a на b. † |
| `b` | `const: mat4x4` | Правый матричный операнд; умножение вычисляет a на b. † |

```c
static inline void mat4x4_add ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_add`](../math.lm2#L34097):**

```lm2
math\linear\linmath\mat4x4_add(input_M input_a input_b)
```

**Реализация в заголовке:** [linmath.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

Источник: [linmath.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:140 (linmath: mat4x4_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)


<a id="method-capi_8ccb6d15de0c0dc7"></a>
## `mat4x4_arcball`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `mat4x4` | Матрица для записи M после поворота между двумя позициями виртуального трекбола. † |
| `M` | `const: mat4x4` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `_a` | `const: vec2` | Начальная (a) или конечная (b) двумерная позиция, проецируемая на виртуальный трекбол. † |
| `_b` | `const: vec2` | Начальная (a) или конечная (b) двумерная позиция, проецируемая на виртуальный трекбол. † |
| `s` | `float` | Множитель угла между двумя проецированными позициями трекбола. † |

```c
static inline void mat4x4_arcball ( mat4x4 R , mat4x4 const M , vec2 const _a , vec2 const _b , float s )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_arcball`](../math.lm2#L34141):**

```lm2
math\linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
```

**Реализация в заголовке:** [linmath.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-576) · [Адаптер LMX: math.lm2:34129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34129)

Источник: [linmath.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-576) · [Адаптер LMX: math.lm2:34129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34129)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:576 (linmath: mat4x4_arcball)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-576) · [Адаптер LMX: math.lm2:34129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34129)


<a id="method-capi_09c54dc7816ec8e4"></a>
## `mat4x4_col`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи выбранной строки или столбца матрицы. † |
| `M` | `const: mat4x4` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `i` | `int` | Индекс копируемого столбца матрицы, начиная с нуля. † |

```c
static inline void mat4x4_col ( vec4 r , mat4x4 const M , int i )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_col`](../math.lm2#L34409):**

```lm2
math\linear\linmath\mat4x4_col(input_r input_M input_i)
```

**Реализация в заголовке:** [linmath.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)

Источник: [linmath.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:125 (linmath: mat4x4_col)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)


<a id="method-capi_8dea46093a5fda1a"></a>
## `mat4x4_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи копии N. † |
| `N` | `const: mat4x4` | Исходная матрица для копирования или транспонирования. † |

```c
static inline void mat4x4_dup ( mat4x4 M , mat4x4 const N )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_dup`](../math.lm2#L33983):**

```lm2
math\linear\linmath\mat4x4_dup(input_M input_N)
```

**Реализация в заголовке:** [linmath.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-113) · [Адаптер LMX: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)

Источник: [linmath.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-113) · [Адаптер LMX: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:113 (linmath: mat4x4_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-113) · [Адаптер LMX: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)


<a id="method-capi_7548bf46b7a529f0"></a>
## `mat4x4_from_quat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи матрицы поворота из q. † |
| `q` | `const: quat` | Кватернион, задающий поворот либо значение для сопряжения. † |

```c
static inline void mat4x4_from_quat ( mat4x4 M , quat const q )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_from_quat`](../math.lm2#L34152):**

```lm2
math\linear\linmath\mat4x4_from_quat(input_M input_q)
```

**Реализация в заголовке:** [linmath.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-502) · [Адаптер LMX: math.lm2:34146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34146)

Источник: [linmath.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-502) · [Адаптер LMX: math.lm2:34146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34146)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:502 (linmath: mat4x4_from_quat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-502) · [Адаптер LMX: math.lm2:34146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34146)


<a id="method-capi_9b2da424afddb6fa"></a>
## `mat4x4_from_vec3_mul_outer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи внешнего произведения a и b в левом верхнем блоке 3×3. † |
| `a` | `const: vec3` | Трёхкомпонентный векторный операнд внешнего произведения. † |
| `b` | `const: vec3` | Трёхкомпонентный векторный операнд внешнего произведения. † |

```c
static inline void mat4x4_from_vec3_mul_outer ( mat4x4 M , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_from_vec3_mul_outer`](../math.lm2#L34165):**

```lm2
math\linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
```

**Реализация в заголовке:** [linmath.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:34157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34157)

Источник: [linmath.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:34157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34157)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:202 (linmath: mat4x4_from_vec3_mul_outer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:34157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34157)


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

**Форма вызова [`mat4x4_frustum`](../math.lm2#L33961):**

```lm2
math\linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
```

**Реализация в заголовке:** [linmath.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)

Источник: [linmath.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: linmath.h:342 (linmath: mat4x4_frustum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)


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

**Форма вызова [`mat4x4_identity`](../math.lm2#L33893):**

```lm2
math\linear\linmath\mat4x4_identity(input_M)
```

**Реализация в заголовке:** [linmath.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:33889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33889)

Источник: [linmath.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:33889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33889)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:106 (linmath: mat4x4_identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:33889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33889)


<a id="method-capi_dd82e666a6bd6b54"></a>
## `mat4x4_invert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `mat4x4` | Матрица для записи обратной матрицы M. † |
| `M` | `const: mat4x4` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |

```c
static inline void mat4x4_invert ( mat4x4 T , mat4x4 const M )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_invert`](../math.lm2#L34009):**

```lm2
math\linear\linmath\mat4x4_invert(input_T input_M)
```

**Реализация в заголовке:** [linmath.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:34003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34003)

Источник: [linmath.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:34003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34003)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:278 (linmath: mat4x4_invert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:34003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34003)

<a id="scenario-linmath-transform-roundtrip"></a>
**Перенос точки и обратное преобразование**

Точка (1,2,3) переходит из локальных координат в мировые с переносом на (10,−2,5). Запишем её однородными координатами (1,2,3,1): последняя единица позволяет матрице учитывать перенос. Затем обратим матрицу и вернём точку обратно.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathTransformRoundtrip:
    return: int
    run:
        math\linear\linmath\mat4x4: transform
        math\linear\linmath\mat4x4: inverse
        math\linear\linmath\vec4: local := [1.0, 2.0, 3.0, 1.0]
        math\linear\linmath\vec4: world := [0.0, 0.0, 0.0, 0.0]
        math\linear\linmath\vec4: restored := [0.0, 0.0, 0.0, 0.0]
        math\linear\mat4x4_translate(transform, 10.0, -2.0, 5.0)
        math\linear\mat4x4_mul_vec4(world transform local)
        math\linear\mat4x4_invert(inverse transform)
        math\linear\mat4x4_mul_vec4(restored inverse world)
        Standard\assert(world[0] = 11.0)
        Standard\assert(world[1] = 0.0)
        Standard\assert(world[2] = 8.0)
        Standard\assert(world[3] = 1.0)
        int: i := 0
        while: i < 4
            Standard\assert(math\fabs(restored[i] - local[i]) < 1e-6)
            i := i + 1
        Standard\puts("world = (11, 0, 8); local point restored")
        return: 0
```

Мировые координаты равны (11,0,8). Обратное преобразование восстанавливает все четыре исходные координаты.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_6ad1151670490ac7"></a>
## `mat4x4_look_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `mat4x4` | Матрица для записи матрицы вида по eye, center и up. † |
| `eye` | `const: vec3` | Положение камеры в системе координат сцены. † |
| `center` | `const: vec3` | Точка, на которую направлена камера. † |
| `up` | `const: vec3` | Опорное направление вверх для построения базиса вида. † |

```c
static inline void mat4x4_look_at ( mat4x4 m , vec3 const eye , vec3 const center , vec3 const up )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_look_at`](../math.lm2#L34180):**

```lm2
math\linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
```

**Реализация в заголовке:** [linmath.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-400) · [Адаптер LMX: math.lm2:34170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34170)

Источник: [linmath.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-400) · [Адаптер LMX: math.lm2:34170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34170)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: linmath.h:400 (linmath: mat4x4_look_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-400) · [Адаптер LMX: math.lm2:34170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34170)


<a id="method-capi_7597625fb04e8871"></a>
## `mat4x4_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи матричного произведения a на b. † |
| `a` | `const: mat4x4` | Левый матричный операнд; умножение вычисляет a на b. † |
| `b` | `const: mat4x4` | Правый матричный операнд; умножение вычисляет a на b. † |

```c
static inline void mat4x4_mul ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_mul`](../math.lm2#L34104):**

```lm2
math\linear\linmath\mat4x4_mul(input_M input_a input_b)
```

**Реализация в заголовке:** [linmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

Источник: [linmath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:165 (linmath: mat4x4_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)


<a id="method-capi_7b5a96bd2f0100e4"></a>
## `mat4x4_mul_vec4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи произведения M на v. † |
| `M` | `const: mat4x4` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `v` | `const: vec4` | Вектор, который слева умножается на M. † |

```c
static inline void mat4x4_mul_vec4 ( vec4 r , mat4x4 const M , vec4 const v )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_mul_vec4`](../math.lm2#L34429):**

```lm2
math\linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
```

**Реализация в заголовке:** [linmath.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:34421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34421)

Источник: [linmath.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:34421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34421)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:176 (linmath: mat4x4_mul_vec4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:34421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34421)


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

**Форма вызова [`mat4x4_ortho`](../math.lm2#L33972):**

```lm2
math\linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
```

**Реализация в заголовке:** [linmath.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-358) · [Адаптер LMX: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)

Источник: [linmath.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-358) · [Адаптер LMX: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: linmath.h:358 (linmath: mat4x4_ortho)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-358) · [Адаптер LMX: math.lm2:33945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)


<a id="method-capi_6d4d0c7a2a64debd"></a>
## `mat4x4_orthonormalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `mat4x4` | Матрица для записи M с ортонормированными тремя пространственными базисными столбцами. † |
| `M` | `const: mat4x4` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |

```c
static inline void mat4x4_orthonormalize ( mat4x4 R , mat4x4 const M )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_orthonormalize`](../math.lm2#L33999):**

```lm2
math\linear\linmath\mat4x4_orthonormalize(input_R input_M)
```

**Реализация в заголовке:** [linmath.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:33993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33993)

Источник: [linmath.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:33993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33993)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:319 (linmath: mat4x4_orthonormalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:33993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33993)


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

**Форма вызова [`mat4x4_perspective`](../math.lm2#L33940):**

```lm2
math\linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
```

**Реализация в заголовке:** [linmath.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-374) · [Адаптер LMX: math.lm2:33927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33927)

Источник: [linmath.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-374) · [Адаптер LMX: math.lm2:33927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33927)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: linmath.h:374 (linmath: mat4x4_perspective)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-374) · [Адаптер LMX: math.lm2:33927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33927)


<a id="method-capi_a590700f113d9380"></a>
## `mat4x4_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `mat4x4` | Матрица для записи M после поворота вокруг заданной оси. † |
| `M` | `const: mat4x4` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `x` | `float` | Компонента X оси вращения. † |
| `y` | `float` | Компонента Y оси вращения. † |
| `z` | `float` | Компонента Z оси вращения. † |
| `angle` | `float` | Угол поворота в радианах. † |

```c
static inline void mat4x4_rotate ( mat4x4 R , mat4x4 const M , float x , float y , float z , float angle )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_rotate`](../math.lm2#L34084):**

```lm2
math\linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
```

**Реализация в заголовке:** [linmath.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-208) · [Адаптер LMX: math.lm2:34070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34070)

Источник: [linmath.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-208) · [Адаптер LMX: math.lm2:34070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34070)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:208 (linmath: mat4x4_rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-208) · [Адаптер LMX: math.lm2:34070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34070)


<a id="method-capi_a778bbc83299b418"></a>
## `mat4x4_rotate_X`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `mat4x4` | Матрица для записи M после поворота вокруг оси X. † |
| `M` | `const: mat4x4` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `angle` | `float` | Угол поворота в радианах. † |

```c
static inline void mat4x4_rotate_X ( mat4x4 Q , mat4x4 const M , float angle )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_rotate_X`](../math.lm2#L34034):**

```lm2
math\linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
```

**Реализация в заголовке:** [linmath.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

Источник: [linmath.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:242 (linmath: mat4x4_rotate_X)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)


<a id="method-capi_9f9f4d15de279a44"></a>
## `mat4x4_rotate_Y`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `mat4x4` | Матрица для записи M после поворота вокруг оси Y. † |
| `M` | `const: mat4x4` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `angle` | `float` | Угол поворота в радианах. † |

```c
static inline void mat4x4_rotate_Y ( mat4x4 Q , mat4x4 const M , float angle )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_rotate_Y`](../math.lm2#L34041):**

```lm2
math\linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
```

**Реализация в заголовке:** [linmath.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-254) · [Адаптер LMX: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

Источник: [linmath.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-254) · [Адаптер LMX: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:254 (linmath: mat4x4_rotate_Y)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-254) · [Адаптер LMX: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)


<a id="method-capi_e789b9cc963d2cd5"></a>
## `mat4x4_rotate_Z`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `mat4x4` | Матрица для записи M после поворота вокруг оси Z. † |
| `M` | `const: mat4x4` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `angle` | `float` | Угол поворота в радианах. † |

```c
static inline void mat4x4_rotate_Z ( mat4x4 Q , mat4x4 const M , float angle )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_rotate_Z`](../math.lm2#L34048):**

```lm2
math\linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
```

**Реализация в заголовке:** [linmath.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

Источник: [linmath.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:266 (linmath: mat4x4_rotate_Z)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:34026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)


<a id="method-capi_2a297bc79c9925f4"></a>
## `mat4x4_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи выбранной строки или столбца матрицы. † |
| `M` | `const: mat4x4` | Исходная матрица преобразования; хранится как четыре вектора-столбца. † |
| `i` | `int` | Индекс копируемой строки матрицы, начиная с нуля. † |

```c
static inline void mat4x4_row ( vec4 r , mat4x4 const M , int i )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_row`](../math.lm2#L34416):**

```lm2
math\linear\linmath\mat4x4_row(input_r input_M input_i)
```

**Реализация в заголовке:** [linmath.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)

Источник: [linmath.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:119 (linmath: mat4x4_row)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:34401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)


<a id="method-capi_e83854fb6389a433"></a>
## `mat4x4_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи матрицы a, умноженной на k. † |
| `a` | `const: mat4x4` | Исходная матрица, столбцы которой масштабируются при записи результата. † |
| `k` | `float` | Скалярный множитель каждого элемента матрицы. † |

```c
static inline void mat4x4_scale ( mat4x4 M , mat4x4 const a , float k )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_scale`](../math.lm2#L34022):**

```lm2
math\linear\linmath\mat4x4_scale(input_M input_a input_k)
```

**Реализация в заголовке:** [linmath.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:34014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34014)

Источник: [linmath.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:34014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34014)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:152 (linmath: mat4x4_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:34014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34014)


<a id="method-capi_7dbff20d15e52dc9"></a>
## `mat4x4_scale_aniso`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи матрицы a с первыми тремя столбцами, умноженными на x, y и z. † |
| `a` | `const: mat4x4` | Исходная матрица, столбцы которой масштабируются при записи результата. † |
| `x` | `float` | Множитель базисного столбца X. † |
| `y` | `float` | Множитель базисного столбца Y. † |
| `z` | `float` | Множитель базисного столбца Z. † |

```c
static inline void mat4x4_scale_aniso ( mat4x4 M , mat4x4 const a , float x , float y , float z )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_scale_aniso`](../math.lm2#L34065):**

```lm2
math\linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
```

**Реализация в заголовке:** [linmath.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:34053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34053)

Источник: [linmath.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:34053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34053)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:158 (linmath: mat4x4_scale_aniso)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:34053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34053)


<a id="method-capi_73a57e9e7bcc3072"></a>
## `mat4x4_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи разности a - b. † |
| `a` | `const: mat4x4` | Левый матричный операнд; умножение вычисляет a на b. † |
| `b` | `const: mat4x4` | Правый матричный операнд; умножение вычисляет a на b. † |

```c
static inline void mat4x4_sub ( mat4x4 M , mat4x4 const a , mat4x4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_sub`](../math.lm2#L34111):**

```lm2
math\linear\linmath\mat4x4_sub(input_M input_a input_b)
```

**Реализация в заголовке:** [linmath.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

Источник: [linmath.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:146 (linmath: mat4x4_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:34089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)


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

**Форма вызова [`mat4x4_translate`](../math.lm2#L33922):**

```lm2
math\linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
```

**Реализация в заголовке:** [linmath.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:33912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33912)

Источник: [linmath.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:33912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33912)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:185 (linmath: mat4x4_translate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:33912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33912)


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

**Форма вызова [`mat4x4_translate_in_place`](../math.lm2#L33908):**

```lm2
math\linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
```

**Реализация в заголовке:** [linmath.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:33898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33898)

Источник: [linmath.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:33898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33898)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:192 (linmath: mat4x4_translate_in_place)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:33898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33898)


<a id="method-capi_8468552a2a3fa44b"></a>
## `mat4x4_transpose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `M` | `mat4x4` | Матрица для записи транспонированной N. † |
| `N` | `const: mat4x4` | Исходная матрица для копирования или транспонирования. † |

```c
static inline void mat4x4_transpose ( mat4x4 M , mat4x4 const N )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4_transpose`](../math.lm2#L33989):**

```lm2
math\linear\linmath\mat4x4_transpose(input_M input_N)
```

**Реализация в заголовке:** [linmath.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)

Источник: [linmath.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:131 (linmath: mat4x4_transpose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:33977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)


<a id="method-capi_eb29e7bbed411826"></a>
## `mat4x4o_mul_quat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `R` | `mat4x4` | Матрица для записи ортогонального базиса после кватернионного поворота. † |
| `M` | `const: mat4x4` | Ортогональная исходная матрица, пространственные столбцы которой поворачиваются кватернионом q. † |
| `q` | `const: quat` | Кватернион, задающий поворот либо значение для сопряжения. † |

```c
static inline void mat4x4o_mul_quat ( mat4x4 R , mat4x4 const M , quat const q )
```

**Нативный результат:** `void`.

**Форма вызова [`mat4x4o_mul_quat`](../math.lm2#L34124):**

```lm2
math\linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
```

**Реализация в заголовке:** [linmath.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-532) · [Адаптер LMX: math.lm2:34116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34116)

Источник: [linmath.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-532) · [Адаптер LMX: math.lm2:34116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34116)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:532 (linmath: mat4x4o_mul_quat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-532) · [Адаптер LMX: math.lm2:34116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34116)


<a id="method-capi_0c6ed2899402f2dd"></a>
## `quat_conj`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `quat` | Кватернион для записи сопряжённого q. † |
| `q` | `const: quat` | Кватернион, задающий поворот либо значение для сопряжения. † |

```c
static inline void quat_conj ( quat r , quat const q )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_conj`](../math.lm2#L34215):**

```lm2
math\linear\linmath\quat_conj(input_r input_q)
```

**Реализация в заголовке:** [linmath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-467) · [Адаптер LMX: math.lm2:34209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34209)

Источник: [linmath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-467) · [Адаптер LMX: math.lm2:34209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34209)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:467 (linmath: quat_conj)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-467) · [Адаптер LMX: math.lm2:34209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34209)


<a id="method-capi_3ac1e07691cec9fe"></a>
## `quat_from_mat4x4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `quat` | Кватернион, извлекаемый из части матрицы M, задающей поворот. † |
| `M` | `const: mat4x4` | Матрица, блок поворота 3×3 которой преобразуется в кватернион. † |

```c
static inline void quat_from_mat4x4 ( quat q , mat4x4 const M )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_from_mat4x4`](../math.lm2#L34204):**

```lm2
math\linear\linmath\quat_from_mat4x4(input_q input_M)
```

**Реализация в заголовке:** [linmath.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:34198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34198)

Источник: [linmath.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:34198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34198)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:546 (linmath: quat_from_mat4x4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:34198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34198)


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

**Форма вызова [`quat_identity`](../math.lm2#L34535):**

```lm2
math\linear\linmath\quat_identity(input_q)
```

**Реализация в заголовке:** [linmath.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-449) · [Адаптер LMX: math.lm2:34531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34531)

Источник: [linmath.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-449) · [Адаптер LMX: math.lm2:34531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34531)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:449 (linmath: quat_identity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-449) · [Адаптер LMX: math.lm2:34531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34531)


<a id="method-capi_820f9701500fc647"></a>
## `quat_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `quat` | Кватернион для записи произведения Гамильтона p на q. † |
| `p` | `const: quat` | Кватернионный операнд упорядоченного произведения Гамильтона p на q. † |
| `q` | `const: quat` | Кватернионный операнд упорядоченного произведения Гамильтона p на q. † |

```c
static inline void quat_mul ( quat r , quat const p , quat const q )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_mul`](../math.lm2#L34228):**

```lm2
math\linear\linmath\quat_mul(input_r input_p input_q)
```

**Реализация в заголовке:** [linmath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-454) · [Адаптер LMX: math.lm2:34220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34220)

Источник: [linmath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-454) · [Адаптер LMX: math.lm2:34220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34220)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:454 (linmath: quat_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-454) · [Адаптер LMX: math.lm2:34220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34220)


<a id="method-capi_2dbf83450b655fa5"></a>
## `quat_mul_vec3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи v после поворота кватернионом q. † |
| `q` | `const: quat` | Кватернион, задающий поворот либо значение для сопряжения. † |
| `v` | `const: vec3` | Трёхмерный вектор для поворота кватернионом q. † |

```c
static inline void quat_mul_vec3 ( vec3 r , quat const q , vec3 const v )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_mul_vec3`](../math.lm2#L34309):**

```lm2
math\linear\linmath\quat_mul_vec3(input_r input_q input_v)
```

**Реализация в заголовке:** [linmath.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-482) · [Адаптер LMX: math.lm2:34301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34301)

Источник: [linmath.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-482) · [Адаптер LMX: math.lm2:34301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34301)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:482 (linmath: quat_mul_vec3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-482) · [Адаптер LMX: math.lm2:34301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34301)


<a id="method-capi_6ddda6f6d81b91bc"></a>
## `quat_rotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `quat` | Кватернион, строящийся по оси и углу. † |
| `angle` | `float` | Угол поворота в радианах. † |
| `axis` | `const: vec3` | Ось вращения; реализация нормирует её перед построением кватерниона. † |

```c
static inline void quat_rotate ( quat r , float angle , vec3 const axis )
```

**Нативный результат:** `void`.

**Форма вызова [`quat_rotate`](../math.lm2#L34193):**

```lm2
math\linear\linmath\quat_rotate(input_r input_angle input_axis)
```

**Реализация в заголовке:** [linmath.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-474) · [Адаптер LMX: math.lm2:34185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34185)

Источник: [linmath.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-474) · [Адаптер LMX: math.lm2:34185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34185)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:474 (linmath: quat_rotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-474) · [Адаптер LMX: math.lm2:34185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34185)

<a id="scenario-linmath-quaternion-turn"></a>
**Поворот направления на четверть оборота**

Повернём направление (1,0,0) на 90° вокруг оси Z. Кватернион — четыре числа, которые совместно описывают пространственный поворот. Создадим его из единичной оси и угла π/2 радиан, затем применим к направлению.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathQuaternionTurn:
    return: int
    run:
        math\linear\linmath\vec3: axis := [0.0, 0.0, 1.0]
        math\linear\linmath\vec3: direction := [1.0, 0.0, 0.0]
        math\linear\linmath\vec3: turned := [0.0, 0.0, 0.0]
        math\linear\linmath\quat: rotation := [0.0, 0.0, 0.0, 1.0]
        math\linear\linmath\quat_rotate(rotation 1.5707963267948966 axis)
        math\linear\quat_mul_vec3(turned rotation direction)
        Standard\assert(math\fabs(turned[0]) < 1e-6)
        Standard\assert(math\fabs(turned[1] - 1.0) < 1e-6)
        Standard\assert(math\fabs(turned[2]) < 1e-6)
        Standard\puts("turned direction = (0, 1, 0)")
        return: 0
```

Направление становится (0,1,0) с учётом округления чисел float. Исходный вектор хранится отдельно от результата.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-quaternion-turn.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-quaternion-turn.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_7c57a17e3e2a4640"></a>
## `vec2_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи покомпонентной суммы a + b. † |
| `a` | `const: vec2` | Первый векторный операнд операции покомпонентного сложения. † |
| `b` | `const: vec2` | Второй векторный операнд операции покомпонентного сложения. † |

```c
static inline void vec2_add ( vec2 r , vec2 const a , vec2 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_add`](../math.lm2#L34275):**

```lm2
math\linear\linmath\vec2_add(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)

Источник: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:70 (linmath: vec2_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)


<a id="method-capi_816ed4ecb7343a99"></a>
## `vec2_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи копии src. † |
| `src` | `const: vec2` | Исходный вектор для покомпонентного копирования. † |

```c
static inline void vec2_dup ( vec2 r , vec2 const src )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_dup`](../math.lm2#L34239):**

```lm2
math\linear\linmath\vec2_dup(input_r input_src)
```

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34233) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34233)

Источник: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34233)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:70 (linmath: vec2_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34233)


<a id="method-capi_5c0df10b87cda4a9"></a>
## `vec2_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: vec2` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

**Тип результата LMX:** `float`.

```c
static inline float vec2_len ( vec2 const v )
```

**Нативный результат:** `float`.

**Форма вызова [`vec2_len`](../math.lm2#L34566):**

```lm2
math\linear\linmath\vec2_len(input_v)
```

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34561) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34561)

Источник: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34561)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:70 (linmath: vec2_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34561)


<a id="method-capi_6fe99029c7aadc88"></a>
## `vec2_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи покомпонентного максимума a и b. † |
| `a` | `const: vec2` | Первый векторный операнд операции покомпонентного максимума. † |
| `b` | `const: vec2` | Второй векторный операнд операции покомпонентного максимума. † |

```c
static inline void vec2_max ( vec2 r , vec2 const a , vec2 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_max`](../math.lm2#L34282):**

```lm2
math\linear\linmath\vec2_max(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)

Источник: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:70 (linmath: vec2_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)


<a id="method-capi_4526a73f6e67a342"></a>
## `vec2_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи покомпонентного минимума a и b. † |
| `a` | `const: vec2` | Первый векторный операнд операции покомпонентного минимума. † |
| `b` | `const: vec2` | Второй векторный операнд операции покомпонентного минимума. † |

```c
static inline void vec2_min ( vec2 r , vec2 const a , vec2 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_min`](../math.lm2#L34289):**

```lm2
math\linear\linmath\vec2_min(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)

Источник: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:70 (linmath: vec2_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)


<a id="method-capi_bef171615258660d"></a>
## `vec2_mul_inner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: vec2` | Первый векторный операнд операции скалярного произведения. † |
| `b` | `const: vec2` | Второй векторный операнд операции скалярного произведения. † |

**Тип результата LMX:** `float`.

```c
static inline float vec2_mul_inner ( vec2 const a , vec2 const b )
```

**Нативный результат:** `float`.

**Форма вызова [`vec2_mul_inner`](../math.lm2#L34557):**

```lm2
math\linear\linmath\vec2_mul_inner(input_a input_b)
```

<a id="worked-capi_bef171615258660d"></a>
**Пример на LMX · `vec2_mul_inner`**

Вектор движения step равен (−3, 2), единичное направление east равно (1, 0). Найдём составляющую движения на восток.

```lm2
float: along := math\linear\linmath\vec2_mul_inner(step east)
int: westward := along < 0.0
```

Проекция равна −3. Объект переместился на три единицы к западу.

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34550) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34550)

Источник: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34550)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:70 (linmath: vec2_mul_inner)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34550)


<a id="method-capi_36efb80671c9a764"></a>
## `vec2_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи вектора v, делённого на его евклидову длину. † |
| `v` | `const: vec2` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

```c
static inline void vec2_norm ( vec2 r , vec2 const v )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_norm`](../math.lm2#L34249):**

```lm2
math\linear\linmath\vec2_norm(input_r input_v)
```

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34243) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34243)

Источник: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34243)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:70 (linmath: vec2_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34243)


<a id="method-capi_39048a8e9f420dac"></a>
## `vec2_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи вектора v, умноженного на скаляр s. † |
| `v` | `const: vec2` | Вектор, компоненты которого умножаются на s. † |
| `s` | `const: float` | Скалярный множитель каждой компоненты v. † |

```c
static inline void vec2_scale ( vec2 r , vec2 const v , float const s )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_scale`](../math.lm2#L34262):**

```lm2
math\linear\linmath\vec2_scale(input_r input_v input_s)
```

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34254) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34254)

Источник: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34254)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:70 (linmath: vec2_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34254)


<a id="method-capi_bb351ab02faf5012"></a>
## `vec2_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec2` | Вектор для записи покомпонентной разности a - b. † |
| `a` | `const: vec2` | Первый векторный операнд операции покомпонентного вычитания. † |
| `b` | `const: vec2` | Второй векторный операнд операции покомпонентного вычитания. † |

```c
static inline void vec2_sub ( vec2 r , vec2 const a , vec2 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec2_sub`](../math.lm2#L34296):**

```lm2
math\linear\linmath\vec2_sub(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:70 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)

Источник: [linmath.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:70 (linmath: vec2_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:34267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34267)


<a id="method-capi_8837e9f7a560dfec"></a>
## `vec3_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи покомпонентной суммы a + b. † |
| `a` | `const: vec3` | Первый векторный операнд операции покомпонентного сложения. † |
| `b` | `const: vec3` | Второй векторный операнд операции покомпонентного сложения. † |

```c
static inline void vec3_add ( vec3 r , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_add`](../math.lm2#L34356):**

```lm2
math\linear\linmath\vec3_add(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

Источник: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:71 (linmath: vec3_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)


<a id="method-capi_a86acfcb885e9437"></a>
## `vec3_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи копии src. † |
| `src` | `const: vec3` | Исходный вектор для покомпонентного копирования. † |

```c
static inline void vec3_dup ( vec3 r , vec3 const src )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_dup`](../math.lm2#L34320):**

```lm2
math\linear\linmath\vec3_dup(input_r input_src)
```

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34314) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34314)

Источник: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34314)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:71 (linmath: vec3_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34314](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34314)


<a id="method-capi_42d5cad74d4b3777"></a>
## `vec3_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: vec3` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

**Тип результата LMX:** `float`.

```c
static inline float vec3_len ( vec3 const v )
```

**Нативный результат:** `float`.

**Форма вызова [`vec3_len`](../math.lm2#L34597):**

```lm2
math\linear\linmath\vec3_len(input_v)
```

<a id="worked-capi_42d5cad74d4b3777"></a>
**Пример на LMX · `vec3_len`**

За две секунды объект сместился по трём осям на 2, 3 и 6 метров. Вектор shift хранит эти три числа.

```lm2
float: metres := math\linear\linmath\vec3_len(shift)
float: speed := metres / 2.0
```

Длина перемещения равна 7 м. При прямолинейном движении средняя скорость равна 3,5 м/с.

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34592) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34592)

Источник: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34592)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:71 (linmath: vec3_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34592)


<a id="method-capi_125370c9e087d9bb"></a>
## `vec3_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи покомпонентного максимума a и b. † |
| `a` | `const: vec3` | Первый векторный операнд операции покомпонентного максимума. † |
| `b` | `const: vec3` | Второй векторный операнд операции покомпонентного максимума. † |

```c
static inline void vec3_max ( vec3 r , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_max`](../math.lm2#L34363):**

```lm2
math\linear\linmath\vec3_max(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

Источник: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:71 (linmath: vec3_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)


<a id="method-capi_cc37153428952ed4"></a>
## `vec3_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи покомпонентного минимума a и b. † |
| `a` | `const: vec3` | Первый векторный операнд операции покомпонентного минимума. † |
| `b` | `const: vec3` | Второй векторный операнд операции покомпонентного минимума. † |

```c
static inline void vec3_min ( vec3 r , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_min`](../math.lm2#L34370):**

```lm2
math\linear\linmath\vec3_min(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

Источник: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:71 (linmath: vec3_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)


<a id="method-capi_c2c0d25870ffffef"></a>
## `vec3_mul_cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи векторного произведения первых трёх компонент a и b. † |
| `a` | `const: vec3` | Первый векторный операнд операции векторного произведения. † |
| `b` | `const: vec3` | Второй векторный операнд операции векторного произведения. † |

```c
static inline void vec3_mul_cross ( vec3 r , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_mul_cross`](../math.lm2#L34377):**

```lm2
math\linear\linmath\vec3_mul_cross(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

Источник: [linmath.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:74 (linmath: vec3_mul_cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

<a id="scenario-linmath-triangle-normal"></a>
**Площадь треугольника и нормаль поверхности**

Дан треугольник A=(0,0,0), B=(3,0,0), C=(0,4,0). Векторное произведение AB×AC перпендикулярно его плоскости; половина длины этого вектора равна площади треугольника. Нормировка даёт направление поверхности.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathTriangleNormal:
    return: int
    run:
        math\linear\linmath\vec3: a := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: b := [3.0, 0.0, 0.0]
        math\linear\linmath\vec3: c := [0.0, 4.0, 0.0]
        math\linear\linmath\vec3: ab := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: ac := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: cross := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: normal := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3_sub(ab b a)
        math\linear\linmath\vec3_sub(ac c a)
        math\linear\vec3_mul_cross(cross ab ac)
        float: area := 0.5 * math\linear\vec3_len(cross)
        Standard\assert(area > 0.0)
        math\linear\linmath\vec3_norm(normal cross)
        Standard\assert(area = 6.0)
        Standard\assert(normal[0] = 0.0)
        Standard\assert(normal[1] = 0.0)
        Standard\assert(normal[2] = 1.0)
        Standard\puts("area = 6; normal = (0, 0, 1)")
        return: 0
```

Площадь равна 6, единичная нормаль направлена вдоль положительной оси Z: (0,0,1). Порядок вершин определяет знак нормали.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-triangle-normal.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-triangle-normal.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_02d076ab6e28e8e5"></a>
## `vec3_mul_inner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: vec3` | Первый векторный операнд операции скалярного произведения. † |
| `b` | `const: vec3` | Второй векторный операнд операции скалярного произведения. † |

**Тип результата LMX:** `float`.

```c
static inline float vec3_mul_inner ( vec3 const a , vec3 const b )
```

**Нативный результат:** `float`.

**Форма вызова [`vec3_mul_inner`](../math.lm2#L34588):**

```lm2
math\linear\linmath\vec3_mul_inner(input_a input_b)
```

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34581) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34581)

Источник: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34581)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:71 (linmath: vec3_mul_inner)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34581)


<a id="method-capi_d08e79c165afb3f4"></a>
## `vec3_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи вектора v, делённого на его евклидову длину. † |
| `v` | `const: vec3` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

```c
static inline void vec3_norm ( vec3 r , vec3 const v )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_norm`](../math.lm2#L34330):**

```lm2
math\linear\linmath\vec3_norm(input_r input_v)
```

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34324) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34324)

Источник: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34324)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:71 (linmath: vec3_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34324)

<a id="scenario-linmath-unit-direction"></a>
**Направление движения и один шаг**

Объект находится в точке (1,2,3), цель — (4,6,3). Вычтем координаты, измерим расстояние и нормируем вектор: после нормировки его длина равна единице. Умножение на 2 задаст шаг длиной два метра.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathUnitDirection:
    return: int
    run:
        math\linear\linmath\vec3: start := [1.0, 2.0, 3.0]
        math\linear\linmath\vec3: target := [4.0, 6.0, 3.0]
        math\linear\linmath\vec3: difference := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: direction := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3: step := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3_sub(difference target start)
        float: distance := math\linear\vec3_len(difference)
        Standard\assert(distance > 0.0)
        math\linear\linmath\vec3_norm(direction difference)
        math\linear\linmath\vec3_scale(step direction 2.0)
        Standard\assert(math\fabs(distance - 5.0) < 1e-6)
        Standard\assert(math\fabs(math\linear\vec3_len(direction) - 1.0) < 1e-6)
        Standard\assert(math\fabs(step[0] - 1.2) < 1e-6)
        Standard\assert(math\fabs(step[1] - 1.6) < 1e-6)
        Standard\puts("distance = 5; step = (1.2, 1.6, 0)")
        return: 0
```

Расстояние до цели равно 5. Единичное направление — (0,6; 0,8; 0), а смещение на два метра — (1,2; 1,6; 0).

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_763aa2eac7af0f53"></a>
## `vec3_reflect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи v - 2 dot(v,n) n. † |
| `v` | `const: vec3` | Исходный вектор в формуле отражения v - 2 dot(v,n) n. † |
| `n` | `const: vec3` | Нормаль поверхности в формуле отражения; функция не нормирует её. † |

```c
static inline void vec3_reflect ( vec3 r , vec3 const v , vec3 const n )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_reflect`](../math.lm2#L34396):**

```lm2
math\linear\linmath\vec3_reflect(input_r input_v input_n)
```

**Реализация в заголовке:** [linmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:34388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34388)

Источник: [linmath.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:34388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34388)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:81 (linmath: vec3_reflect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:34388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34388)

<a id="scenario-linmath-reflection"></a>
**Отражение скорости от плоскости**

Скорость (3,−4,0) направлена к горизонтальной плоскости. Её единичная нормаль равна (0,1,0). Отразим скорость относительно этой нормали и проверим, что длина вектора сохранилась.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

LinmathReflection:
    return: int
    run:
        math\linear\linmath\vec3: incoming := [3.0, -4.0, 0.0]
        math\linear\linmath\vec3: normal := [0.0, 1.0, 0.0]
        math\linear\linmath\vec3: reflected := [0.0, 0.0, 0.0]
        math\linear\linmath\vec3_reflect(reflected incoming normal)
        Standard\assert(reflected[0] = 3.0)
        Standard\assert(reflected[1] = 4.0)
        Standard\assert(reflected[2] = 0.0)
        Standard\assert(math\linear\vec3_len(reflected) = math\linear\vec3_len(incoming))
        Standard\puts("reflected velocity = (3, 4, 0); speed = 5")
        return: 0
```

После отражения скорость равна (3,4,0): составляющая вдоль плоскости не меняется, перпендикулярная меняет знак. Модуль скорости остаётся равным 5.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-reflection.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-reflection.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_47a40462dc5b626b"></a>
## `vec3_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи вектора v, умноженного на скаляр s. † |
| `v` | `const: vec3` | Вектор, компоненты которого умножаются на s. † |
| `s` | `const: float` | Скалярный множитель каждой компоненты v. † |

```c
static inline void vec3_scale ( vec3 r , vec3 const v , float const s )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_scale`](../math.lm2#L34343):**

```lm2
math\linear\linmath\vec3_scale(input_r input_v input_s)
```

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34335) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34335)

Источник: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34335)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:71 (linmath: vec3_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34335)


<a id="method-capi_70258d73d1786e94"></a>
## `vec3_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec3` | Вектор для записи покомпонентной разности a - b. † |
| `a` | `const: vec3` | Первый векторный операнд операции покомпонентного вычитания. † |
| `b` | `const: vec3` | Второй векторный операнд операции покомпонентного вычитания. † |

```c
static inline void vec3_sub ( vec3 r , vec3 const a , vec3 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec3_sub`](../math.lm2#L34384):**

```lm2
math\linear\linmath\vec3_sub(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:71 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

Источник: [linmath.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:71 (linmath: vec3_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:34348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34348)


<a id="method-capi_1054cdafabdcde67"></a>
## `vec4_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи покомпонентной суммы a + b. † |
| `a` | `const: vec4` | Первый векторный операнд операции покомпонентного сложения. † |
| `b` | `const: vec4` | Второй векторный операнд операции покомпонентного сложения. † |

```c
static inline void vec4_add ( vec4 r , vec4 const a , vec4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_add`](../math.lm2#L34476):**

```lm2
math\linear\linmath\vec4_add(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)

Источник: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:72 (linmath: vec4_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)


<a id="method-capi_592e2f3698f98abf"></a>
## `vec4_dup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи копии src. † |
| `src` | `const: vec4` | Исходный вектор для покомпонентного копирования. † |

```c
static inline void vec4_dup ( vec4 r , vec4 const src )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_dup`](../math.lm2#L34440):**

```lm2
math\linear\linmath\vec4_dup(input_r input_src)
```

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34434) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34434)

Источник: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34434)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:72 (linmath: vec4_dup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34434)


<a id="method-capi_fb32102f2f826c46"></a>
## `vec4_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v` | `const: vec4` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

**Тип результата LMX:** `float`.

```c
static inline float vec4_len ( vec4 const v )
```

**Нативный результат:** `float`.

**Форма вызова [`vec4_len`](../math.lm2#L34628):**

```lm2
math\linear\linmath\vec4_len(input_v)
```

<a id="worked-capi_fb32102f2f826c46"></a>
**Пример на LMX · `vec4_len`**

Измерим отклонение результата `vec4_len` от опорного значения `reference`.

```lm2
float: observed := math\linear\linmath\vec4_len(v)
float: difference := observed - reference
```

Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34623) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34623)

Источник: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34623)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:72 (linmath: vec4_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34623)


<a id="method-capi_c2577f0dc927051e"></a>
## `vec4_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи покомпонентного максимума a и b. † |
| `a` | `const: vec4` | Первый векторный операнд операции покомпонентного максимума. † |
| `b` | `const: vec4` | Второй векторный операнд операции покомпонентного максимума. † |

```c
static inline void vec4_max ( vec4 r , vec4 const a , vec4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_max`](../math.lm2#L34483):**

```lm2
math\linear\linmath\vec4_max(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)

Источник: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:72 (linmath: vec4_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)


<a id="method-capi_390b861e222afb84"></a>
## `vec4_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи покомпонентного минимума a и b. † |
| `a` | `const: vec4` | Первый векторный операнд операции покомпонентного минимума. † |
| `b` | `const: vec4` | Второй векторный операнд операции покомпонентного минимума. † |

```c
static inline void vec4_min ( vec4 r , vec4 const a , vec4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_min`](../math.lm2#L34490):**

```lm2
math\linear\linmath\vec4_min(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)

Источник: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:72 (linmath: vec4_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)


<a id="method-capi_2e7fc4260d3a971f"></a>
## `vec4_mul_cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи векторного произведения первых трёх компонент a и b. † |
| `a` | `const: vec4` | Первый векторный операнд операции векторного произведения. † |
| `b` | `const: vec4` | Второй векторный операнд операции векторного произведения. † |

```c
static inline void vec4_mul_cross ( vec4 r , vec4 const a , vec4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_mul_cross`](../math.lm2#L34497):**

```lm2
math\linear\linmath\vec4_mul_cross(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-89) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)

Источник: [linmath.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-89) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:89 (linmath: vec4_mul_cross)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-89) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)


<a id="method-capi_9b1fb88d351e0ac6"></a>
## `vec4_mul_inner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: vec4` | Первый векторный операнд операции скалярного произведения. † |
| `b` | `const: vec4` | Второй векторный операнд операции скалярного произведения. † |

**Тип результата LMX:** `float`.

```c
static inline float vec4_mul_inner ( vec4 const a , vec4 const b )
```

**Нативный результат:** `float`.

**Форма вызова [`vec4_mul_inner`](../math.lm2#L34619):**

```lm2
math\linear\linmath\vec4_mul_inner(input_a input_b)
```

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34612) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34612)

Источник: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34612)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:72 (linmath: vec4_mul_inner)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34612)


<a id="method-capi_9208b0b639fad5d1"></a>
## `vec4_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи вектора v, делённого на его евклидову длину. † |
| `v` | `const: vec4` | Вектор, евклидова длина которого вычисляется либо используется для нормирования. † |

```c
static inline void vec4_norm ( vec4 r , vec4 const v )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_norm`](../math.lm2#L34450):**

```lm2
math\linear\linmath\vec4_norm(input_r input_v)
```

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34444) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34444)

Источник: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34444)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:72 (linmath: vec4_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34444)


<a id="method-capi_842a6b2a5bc01aa4"></a>
## `vec4_reflect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи v - 2 dot(v,n) n. † |
| `v` | `const: vec4` | Исходный вектор в формуле отражения v - 2 dot(v,n) n. † |
| `n` | `const: vec4` | Нормаль поверхности в формуле отражения; функция не нормирует её. † |

```c
static inline void vec4_reflect ( vec4 r , vec4 const v , vec4 const n )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_reflect`](../math.lm2#L34516):**

```lm2
math\linear\linmath\vec4_reflect(input_r input_v input_n)
```

**Реализация в заголовке:** [linmath.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:34508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34508)

Источник: [linmath.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:34508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34508)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:97 (linmath: vec4_reflect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:34508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34508)


<a id="method-capi_7ad0cbf141e70f42"></a>
## `vec4_scale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи вектора v, умноженного на скаляр s. † |
| `v` | `const: vec4` | Вектор, компоненты которого умножаются на s. † |
| `s` | `const: float` | Скалярный множитель каждой компоненты v. † |

```c
static inline void vec4_scale ( vec4 r , vec4 const v , float const s )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_scale`](../math.lm2#L34463):**

```lm2
math\linear\linmath\vec4_scale(input_r input_v input_s)
```

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34455) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34455)

Источник: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34455)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:72 (linmath: vec4_scale)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34455)


<a id="method-capi_8633c19e00659e77"></a>
## `vec4_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `vec4` | Вектор для записи покомпонентной разности a - b. † |
| `a` | `const: vec4` | Первый векторный операнд операции покомпонентного вычитания. † |
| `b` | `const: vec4` | Второй векторный операнд операции покомпонентного вычитания. † |

```c
static inline void vec4_sub ( vec4 r , vec4 const a , vec4 const b )
```

**Нативный результат:** `void`.

**Форма вызова [`vec4_sub`](../math.lm2#L34504):**

```lm2
math\linear\linmath\vec4_sub(input_r input_a input_b)
```

**Реализация в заголовке:** [linmath.h:72 (макрос)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468) · [тело макроса: linmath.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)

Источник: [linmath.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:72 (linmath: vec4_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:34468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34468)
