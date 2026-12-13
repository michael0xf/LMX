# base:sparse_grid_hw — справка по методам

Закреплённая версия исходников: `upstream-snapshot-2026-11-25`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `lmx_sparse_cce_order`

Для численного интегрирования по двум осям выберем правило Кленшоу — Кёртиса третьего уровня. Узнаем число узлов вдоль одной оси.

```lm2
GridPoints:
    return: int
    run:
        int:
            level := 3
            nodes := math\integrate\sparse_grid_hw\lmx_sparse_cce_order(level)
        return: nodes * nodes
```

Получаем 5 узлов. Если взять все пары точек на двух осях, полная сетка содержит 25 узлов.

[`lmx_sparse_cce_order`](#method-capi_3f328afa80aba66f)

## Практические примеры

- [Интеграл по равномерному распределению](#scenario-more_science_gaussian_quadrature)

## Примеры вызовов

[`lmx_sparse_ccl_order`](#worked-capi_0bb0caf1568caef1) · [`lmx_sparse_nwspgr_size`](#worked-capi_40334215c1498655)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_fa156a7169e8f8e5"></a>
## `lmx_sparse_cc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Order rule. 1 <= N. |
| `x` | `@[]double` | [out] Абсциссы. |
| `w` | `@[]double` | [out] Веса. |

```c
void lmx_sparse_cc ( int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_cc`](../math.lm2#L4001):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cc(input_n input_x input_w)
```

**Реализация C:** [sparse_grid_hw.c:202 (cc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-202)

Источник: [lmx_sparse_grid_hw.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-11) · [Адаптер LMX: math.lm2:3994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3994) · [sparse_grid_hw.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-238) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-245) · [sparse_grid_hw.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-243)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_3f328afa80aba66f"></a>
## `lmx_sparse_cce_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `int` | [in] Уровень rule. 1 <= L. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_cce_order ( int l )
```

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cce_order(3)
```

Ожидаемый результат — `5`.

**Форма вызова [`lmx_sparse_cce_order`](../math.lm2#L3850):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cce_order(input_l)
```

**Реализация C:** [sparse_grid_hw.c:10 (cce_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-10)

Источник: [lmx_sparse_grid_hw.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-8) · [Адаптер LMX: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3845) · [sparse_grid_hw.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-32) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_0bb0caf1568caef1"></a>
## `lmx_sparse_ccl_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `int` | [in] Уровень rule. 1 <= L. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_ccl_order ( int l )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_ccl_order`](../math.lm2#L3855):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(input_l)
```

<a id="worked-capi_0bb0caf1568caef1"></a>
**Пример на LMX · `lmx_sparse_ccl_order`**

Сверим ответ `lmx_sparse_ccl_order` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(l)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [sparse_grid_hw.c:63 (ccl_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-63)

Источник: [lmx_sparse_grid_hw.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-9) · [Адаптер LMX: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3845) · [sparse_grid_hw.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-85) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_a03526b6db4d8f63"></a>
## `lmx_sparse_ccs_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `int` | [in] Уровень rule. 1 <= L. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_ccs_order ( int l )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_ccs_order`](../math.lm2#L3860):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccs_order(input_l)
```

**Реализация C:** [sparse_grid_hw.c:110 (ccs_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-110)

Источник: [lmx_sparse_grid_hw.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-10) · [Адаптер LMX: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3845) · [sparse_grid_hw.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-165) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_d9a08dbbd164a0cd"></a>
## `lmx_sparse_fn_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_sparse_fn_integral ( int d )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_sparse_fn_integral`](../math.lm2#L3801):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_integral(input_d)
```

**Реализация C:** [sparse_grid_hw.c:321 (fn_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-321)

Источник: [lmx_sparse_grid_hw.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-12) · [Адаптер LMX: math.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3796) · [sparse_grid_hw.c:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-343) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_243072d639cc1dc5"></a>
## `lmx_sparse_fn_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | [in] Размерность пространства. |
| `n` | `int` | [in] количество очков. |
| `x` | `@[]double` | [in] Точки. |

**Тип результата LMX:** `@double`.

```c
double * lmx_sparse_fn_value ( int d , int n , double x [ ] )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sparse_fn_value`](../math.lm2#L4219):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_value(input_d input_n input_x)
```

**Реализация C:** [sparse_grid_hw.c:359 (fn_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-359)

Источник: [lmx_sparse_grid_hw.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-13) · [Адаптер LMX: math.lm2:4211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4211) · [sparse_grid_hw.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-381) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-383) · [sparse_grid_hw.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-385)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f5494d257c69f42e"></a>
## `lmx_sparse_fu_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_sparse_fu_integral ( int d )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_sparse_fu_integral`](../math.lm2#L3806):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_integral(input_d)
```

**Реализация C:** [sparse_grid_hw.c:407 (fu_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-407)

Источник: [lmx_sparse_grid_hw.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:3796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3796) · [sparse_grid_hw.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-434) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f034acd3ce33d027"></a>
## `lmx_sparse_fu_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | [in] Размерность пространства. |
| `n` | `int` | [in] количество очков. |
| `x` | `@[]double` | [in] Точки. |

**Тип результата LMX:** `@double`.

```c
double * lmx_sparse_fu_value ( int d , int n , double x [ ] )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sparse_fu_value`](../math.lm2#L4226):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_value(input_d input_n input_x)
```

**Реализация C:** [sparse_grid_hw.c:449 (fu_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-449)

Источник: [lmx_sparse_grid_hw.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:4211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4211) · [sparse_grid_hw.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-471) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-473) · [sparse_grid_hw.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-475)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_825e28996303e99b"></a>
## `lmx_sparse_get_seq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | [in] Размерность. 1 <= D. |
| `norm` | `int` | [in] Значение, которому должна равняться сумма каждой row. D <= NORM. |
| `seq_num` | `int` | [in] Число rows в FS. |

**Тип результата LMX:** `@int`.

```c
int * lmx_sparse_get_seq ( int d , int norm , int seq_num )
```

**Нативный результат:** `int *`.

**Форма вызова [`lmx_sparse_get_seq`](../math.lm2#L3792):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_get_seq(input_d input_norm input_seq_num)
```

**Реализация C:** [sparse_grid_hw.c:503 (get_seq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-503)

Источник: [lmx_sparse_grid_hw.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:3785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3785) · [sparse_grid_hw.c:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-547) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-550) · [sparse_grid_hw.c:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-553)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_054f664d7cc7334b"></a>
## `lmx_sparse_gqn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число точек и весов. 1 <= N <= 25. |
| `x` | `@[]double` | [out] Узлы. |
| `w` | `@[]double` | [out] Веса. |

```c
void lmx_sparse_gqn ( int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_gqn`](../math.lm2#L4008):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn(input_n input_x input_w)
```

**Реализация C:** [sparse_grid_hw.c:639 (gqn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-639)

Источник: [lmx_sparse_grid_hw.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:3994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3994) · [sparse_grid_hw.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-674) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-681) · [sparse_grid_hw.c:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-679)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_ae2124eb7d074bc9"></a>
## `lmx_sparse_gqn2_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `int` | [in] Уровень rule. 1 <= L. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_gqn2_order ( int l )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_gqn2_order`](../math.lm2#L3865):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn2_order(input_l)
```

**Реализация C:** [sparse_grid_hw.c:1163 (gqn2_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1163)

Источник: [lmx_sparse_grid_hw.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-19) · [Адаптер LMX: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3845) · [sparse_grid_hw.c:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1191) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f71b55cd3e6f56bf"></a>
## `lmx_sparse_gqn_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `int` | [in] Уровень rule. 1 <= L. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_gqn_order ( int l )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_gqn_order`](../math.lm2#L3870):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn_order(input_l)
```

**Реализация C:** [sparse_grid_hw.c:1106 (gqn_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1106)

Источник: [lmx_sparse_grid_hw.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3845) · [sparse_grid_hw.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1128) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_71a0683b022c6735"></a>
## `lmx_sparse_gqu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число точек и весов. 1 <= N <= 25. |
| `x` | `@[]double` | [out] Узлы. |
| `w` | `@[]double` | [out] Веса. |

```c
void lmx_sparse_gqu ( int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_gqu`](../math.lm2#L4015):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu(input_n input_x input_w)
```

**Реализация C:** [sparse_grid_hw.c:1226 (gqu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1226)

Источник: [lmx_sparse_grid_hw.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:3994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3994) · [sparse_grid_hw.c:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1260) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1267) · [sparse_grid_hw.c:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1265)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

<a id="scenario-more_science_gaussian_quadrature"></a>
**Интеграл по равномерному распределению**

Трёхточечное правило Гаусса на [0,1] даёт узлы и веса для интегрирования полинома x⁴. Суммируем значения функции с этими весами.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"

GaussianQuadrature:
    return: int
    run:
        [3]double: x w
        double:
            value := 0
            mass := 0
        math\integrate\lmx_sparse_gqu(3 @x[0] @w[0])
        int: i := 0
        while: i < 3
            value := value + w[i] * x[i] * x[i] * x[i] * x[i]
            mass := mass + w[i]
            i := i + 1
        Standard\assert(math\fabs(mass - 1.0) < 1e-14)
        Standard\assert(math\fabs(value - 0.2) < 1e-14)
        Standard\puts("integral x^4 on [0,1] = 0.2; weight sum = 1")
        return: 0
```

Сумма весов равна 1, интеграл равен 1/5 с абсолютной погрешностью меньше 10⁻¹⁴. На этом интервале интеграл также является средним значением функции.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gaussian_quadrature.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gaussian_quadrature.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_bdbbee1ccb7cb112"></a>
## `lmx_sparse_gqu_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `int` | [in] Уровень rule. 1 <= L <= 25. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_gqu_order ( int l )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_gqu_order`](../math.lm2#L3875):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu_order(input_l)
```

**Реализация C:** [sparse_grid_hw.c:1692 (gqu_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1692)

Источник: [lmx_sparse_grid_hw.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3845) · [sparse_grid_hw.c:1714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1714) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_32d2ef686613e5ab"></a>
## `lmx_sparse_i4_choose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Значения N и K. (Аргумент 1 исходной группы `n, k`.) |
| `k` | `int` | [in] Значения N и K. (Аргумент 2 исходной группы `n, k`.) |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_i4_choose ( int n , int k )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_i4_choose`](../math.lm2#L3905):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_choose(input_n input_k)
```

**Реализация C:** [sparse_grid_hw.c:1749 (i4_choose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1749)

Источник: [lmx_sparse_grid_hw.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:3899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3899) · [sparse_grid_hw.c:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1788) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_6a4ebd4d5476d844"></a>
## `lmx_sparse_i4_factorial2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Аргумент функции double factorial. Если N меньше 1, I4_FACTORIAL2 возвращается как 1. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_i4_factorial2 ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_i4_factorial2`](../math.lm2#L3895):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_factorial2(input_n)
```

**Реализация C:** [sparse_grid_hw.c:1826 (i4_factorial2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1826)

Источник: [lmx_sparse_grid_hw.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:3889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3889) · [sparse_grid_hw.c:1853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1853) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f1098ad99975f5bd"></a>
## `lmx_sparse_i4_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i1` | `int` | [in] Два сравниваемых integers. (Аргумент 1 исходной группы `i1, i2`.) |
| `i2` | `int` | [in] Два сравниваемых integers. (Аргумент 2 исходной группы `i1, i2`.) |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_i4_max ( int i1 , int i2 )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_i4_max`](../math.lm2#L3825):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_max(input_i1 input_i2)
```

**Реализация C:** [sparse_grid_hw.c:1883 (i4_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1883)

Источник: [lmx_sparse_grid_hw.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:3819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3819) · [sparse_grid_hw.c:1905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1905) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_35f0ec3f3cabee4a"></a>
## `lmx_sparse_i4_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i1` | `int` | [in] Два сравниваемых integers. (Аргумент 1 исходной группы `i1, i2`.) |
| `i2` | `int` | [in] Два сравниваемых integers. (Аргумент 2 исходной группы `i1, i2`.) |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_i4_min ( int i1 , int i2 )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_i4_min`](../math.lm2#L3831):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_min(input_i1 input_i2)
```

**Реализация C:** [sparse_grid_hw.c:1926 (i4_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1926)

Источник: [lmx_sparse_grid_hw.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:3819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3819) · [sparse_grid_hw.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1948) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_af88064caed3e68e"></a>
## `lmx_sparse_i4_mop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `int` | [in] Степень -1. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_i4_mop ( int i )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_i4_mop`](../math.lm2#L3815):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_mop(input_i)
```

**Реализация C:** [sparse_grid_hw.c:1969 (i4_mop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1969)

Источник: [lmx_sparse_grid_hw.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:3810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3810) · [sparse_grid_hw.c:1995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1995) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f2d8ab7c06fde24b"></a>
## `lmx_sparse_i4_power`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `int` | [in] Основание и степень. J должен быть неотрицательным. (Аргумент 1 исходной группы `i, j`.) |
| `j` | `int` | [in] Основание и степень. J должен быть неотрицательным. (Аргумент 2 исходной группы `i, j`.) |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_i4_power ( int i , int j )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_i4_power`](../math.lm2#L3841):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_power(input_i input_j)
```

**Реализация C:** [sparse_grid_hw.c:2017 (i4_power)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2017)

Источник: [lmx_sparse_grid_hw.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:3835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3835) · [sparse_grid_hw.c:2039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2039) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b748b42163c8afa5"></a>
## `lmx_sparse_i4mat_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows в A. |
| `n` | `int` | [in] Число columns в A. |
| `a` | `@[]int` | [in] Матрица M на N. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_i4mat_print ( int m , int n , int a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_i4mat_print`](../math.lm2#L4372):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print(input_m input_n input_a input_title)
```

**Реализация C:** [sparse_grid_hw.c:2097 (i4mat_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2097)

Источник: [lmx_sparse_grid_hw.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-28) · [Адаптер LMX: math.lm2:4363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4363) · [sparse_grid_hw.c:2127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2127) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2123) · [sparse_grid_hw.c:2125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2125) · [sparse_grid_hw.c:2129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2129)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b34539324294eec9"></a>
## `lmx_sparse_i4mat_print_some`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows матрицы. M должен быть положительным. |
| `n` | `int` | [in] Число columns матрицы. N должен быть положительным. |
| `a` | `@[]int` | [in] Используемая матрица. |
| `ilo` | `int` | [in] Задают первые row и column, а также последние row и column для печати. (Аргумент 1 исходной группы `ilo, jlo, ihi, jhi`.) |
| `jlo` | `int` | [in] Задают первые row и column, а также последние row и column для печати. (Аргумент 2 исходной группы `ilo, jlo, ihi, jhi`.) |
| `ihi` | `int` | [in] Задают первые row и column, а также последние row и column для печати. (Аргумент 3 исходной группы `ilo, jlo, ihi, jhi`.) |
| `jhi` | `int` | [in] Задают первые row и column, а также последние row и column для печати. (Аргумент 4 исходной группы `ilo, jlo, ihi, jhi`.) |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_i4mat_print_some ( int m , int n , int a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_i4mat_print_some`](../math.lm2#L4358):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
```

**Реализация C:** [sparse_grid_hw.c:2138 (i4mat_print_some)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2138)

Источник: [lmx_sparse_grid_hw.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:4340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4340) · [sparse_grid_hw.c:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2171) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2173) · [sparse_grid_hw.c:2165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2165) · [sparse_grid_hw.c:2168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2168) · [sparse_grid_hw.c:2176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2176)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_1d0abb9cdf9922b3"></a>
## `lmx_sparse_i4vec_cum0_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `@[]int` | [in] Суммируемый vector. |

**Тип результата LMX:** `@int`.

```c
int * lmx_sparse_i4vec_cum0_new ( int n , int a [ ] )
```

**Нативный результат:** `int *`.

**Форма вызова [`lmx_sparse_i4vec_cum0_new`](../math.lm2#L4165):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_cum0_new(input_n input_a)
```

**Реализация C:** [sparse_grid_hw.c:2245 (i4vec_cum0_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2245)

Источник: [lmx_sparse_grid_hw.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-31) · [Адаптер LMX: math.lm2:4158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4158) · [sparse_grid_hw.c:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2286) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2284)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_23a5d0bfa4e94e7d"></a>
## `lmx_sparse_i4vec_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число компонентов vector. |
| `a` | `@[]int` | [in] Vector для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_i4vec_print ( int n , int a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_i4vec_print`](../math.lm2#L4199):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_print(input_n input_a input_title)
```

**Реализация C:** [sparse_grid_hw.c:2309 (i4vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2309)

Источник: [lmx_sparse_grid_hw.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-32) · [Адаптер LMX: math.lm2:4191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4191) · [sparse_grid_hw.c:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2337) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2335) · [sparse_grid_hw.c:2339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2339)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c206b04bde242206"></a>
## `lmx_sparse_i4vec_product`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `@[]int` | [in] Используемый vector |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_i4vec_product ( int n , int a [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_i4vec_product`](../math.lm2#L4148):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_product(input_n input_a)
```

**Реализация C:** [sparse_grid_hw.c:2356 (i4vec_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2356)

Источник: [lmx_sparse_grid_hw.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:4141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4141) · [sparse_grid_hw.c:2394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2394) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2392)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_dc74f509b3ff66a9"></a>
## `lmx_sparse_i4vec_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `@[]int` | [in] Суммируемый vector. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_i4vec_sum ( int n , int a [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_i4vec_sum`](../math.lm2#L4154):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_sum(input_n input_a)
```

**Реализация C:** [sparse_grid_hw.c:2414 (i4vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2414)

Источник: [lmx_sparse_grid_hw.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:4141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4141) · [sparse_grid_hw.c:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2452) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2450)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_39df382874b79cad"></a>
## `lmx_sparse_i4vec_transpose_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число компонентов vector. |
| `a` | `@[]int` | [in] Vector для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_i4vec_transpose_print ( int n , int a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_i4vec_transpose_print`](../math.lm2#L4206):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_transpose_print(input_n input_a input_title)
```

**Реализация C:** [sparse_grid_hw.c:2472 (i4vec_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2472)

Источник: [lmx_sparse_grid_hw.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:4191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4191) · [sparse_grid_hw.c:2509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2509) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2507) · [sparse_grid_hw.c:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2511)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_a1aab498d4e8cea6"></a>
## `lmx_sparse_kpn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Order rule. |
| `x` | `@[]double` | [out] Узлы. |
| `w` | `@[]double` | [out] Веса. |

```c
void lmx_sparse_kpn ( int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_kpn`](../math.lm2#L4022):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn(input_n input_x input_w)
```

**Реализация C:** [sparse_grid_hw.c:2546 (kpn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2546)

Источник: [lmx_sparse_grid_hw.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-36) · [Адаптер LMX: math.lm2:3994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3994) · [sparse_grid_hw.c:2592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2592) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2598) · [sparse_grid_hw.c:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2596)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f756b6934fee4c63"></a>
## `lmx_sparse_kpn_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `int` | [in] Уровень rule. 1 <= L <= 25 |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_kpn_order ( int l )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_kpn_order`](../math.lm2#L3880):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn_order(input_l)
```

**Реализация C:** [sparse_grid_hw.c:2786 (kpn_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2786)

Источник: [lmx_sparse_grid_hw.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3845) · [sparse_grid_hw.c:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2808) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_de3c2cb2f132d4a4"></a>
## `lmx_sparse_kpu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Order rule. Допустимы только следующие входные значения N: 1, 3, 7, 15, 31 и 63. |
| `x` | `@[]double` | [out] Узлы. |
| `w` | `@[]double` | [out] Веса. |

```c
void lmx_sparse_kpu ( int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_kpu`](../math.lm2#L4029):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu(input_n input_x input_w)
```

**Реализация C:** [sparse_grid_hw.c:2874 (kpu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2874)

Источник: [lmx_sparse_grid_hw.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:3994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3994) · [sparse_grid_hw.c:2923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2923) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2930) · [sparse_grid_hw.c:2928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2928)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_36c3d264245cd136"></a>
## `lmx_sparse_kpu_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `int` | [in] Уровень rule. 1 <= L <= 25 |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_kpu_order ( int l )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_kpu_order`](../math.lm2#L3885):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu_order(input_l)
```

**Реализация C:** [sparse_grid_hw.c:3233 (kpu_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3233)

Источник: [lmx_sparse_grid_hw.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:3845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3845) · [sparse_grid_hw.c:3255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3255) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_131b799265049547"></a>
## `lmx_sparse_num_seq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Integer, для которого требуются compositions. |
| `k` | `int` | [in] Число частей composition. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_num_seq ( int n , int k )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_num_seq`](../math.lm2#L3911):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_num_seq(input_n input_k)
```

**Реализация C:** [sparse_grid_hw.c:3310 (num_seq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3310)

Источник: [lmx_sparse_grid_hw.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:3899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3899) · [sparse_grid_hw.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3370) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3368)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_8ef60fba332a9c76"></a>
## `lmx_sparse_nwspgr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `void_to_int_n_and_double_x_array_and_double_w_array` | [in] Имя функции, которая получает order N и возвращает точки X и веса W соответствующего 1D quadrature rule. |
| `rule_order` | `lmx_sparse_nwspgr_rule_order_callback` | [in] Имя функции, которая получает уровень L и возвращает order N соответствующего 1D rule. |
| `dim` | `int` | [in] Размерность пространства. |
| `k` | `int` | [in] Уровень sparse rule. |
| `r_size` | `int` | [in] "size" sparse rule. |
| `s_size` | `@int` | [out] Размер sparse rule после объединения дублирующихся точек. |
| `nodes` | `@[]double` | [out] Узлы sparse rule. |
| `weights` | `@[]double` | [out] Веса sparse rule. |

```c
void lmx_sparse_nwspgr ( void rule ( int n , double x [ ] , double w [ ] ) , int rule_order ( int l ) , int dim , int k , int r_size , int * s_size , double nodes [ ] , double weights [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_nwspgr`](../math.lm2#L4468):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr(input_rule input_rule_order input_dim input_k input_r_size input_s_size input_nodes input_weights)
```

**Реализация C:** [sparse_grid_hw.c:3386 (nwspgr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3386)

Источник: [lmx_sparse_grid_hw.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:4451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4451) · [sparse_grid_hw.c:3425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3425) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3427) · [sparse_grid_hw.c:3436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3436) · [sparse_grid_hw.c:3429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3429) · [sparse_grid_hw.c:3418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3418) · [sparse_grid_hw.c:3422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3422) · [sparse_grid_hw.c:3433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3433) · [sparse_grid_hw.c:3438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3438)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_40334215c1498655"></a>
## `lmx_sparse_nwspgr_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule_order` | `lmx_sparse_nwspgr_size_rule_order_callback` | [in] Имя функции, которая получает уровень L и возвращает order N соответствующего rule. |
| `dim` | `int` | [in] Размерность задачи интегрирования. |
| `k` | `int` | [in] Уровень. При использовании встроенных 1D rules полученная sparse grid точна для polynomials с total order до 2*K-1. Для встроенных quadrature rules максимальное доступное значение K равно 25. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_nwspgr_size ( int rule_order ( int l ) , int dim , int k )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_nwspgr_size`](../math.lm2#L4446):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(input_rule_order input_dim input_k)
```

<a id="worked-capi_40334215c1498655"></a>
**Пример на LMX · `lmx_sparse_nwspgr_size`**

Сравним результат `lmx_sparse_nwspgr_size` с порогом 16, включая саму границу.

```lm2
int:
    measured := math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(rule_order dim k)
    atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [sparse_grid_hw.c:3705 (nwspgr_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3705)

Источник: [lmx_sparse_grid_hw.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:4435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4435) · [sparse_grid_hw.c:3743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3743) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3745) · [sparse_grid_hw.c:3740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3740)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_4d71ee1acfcfe636"></a>
## `lmx_sparse_quad_rule_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Размерность пространства. |
| `n` | `int` | [in] количество очков. |
| `x` | `@[]double` | [in] Абсциссы. |
| `w` | `@[]double` | [in] Веса. |
| `title` | `@char` | [in] Заголовок rule. |

```c
void lmx_sparse_quad_rule_print ( int m , int n , double x [ ] , double w [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_quad_rule_print`](../math.lm2#L4269):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_quad_rule_print(input_m input_n input_x input_w input_title)
```

**Реализация C:** [sparse_grid_hw.c:3823 (quad_rule_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3823)

Источник: [lmx_sparse_grid_hw.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:4259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4259) · [sparse_grid_hw.c:3845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3845) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3847) · [sparse_grid_hw.c:3853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3853) · [sparse_grid_hw.c:3851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3851) · [sparse_grid_hw.c:3849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3849)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_dfc10c309502fbe4"></a>
## `lmx_sparse_r8_uniform_01`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `@int` | Ненулевое целочисленное состояние равномерного псевдослучайного генератора, обновляемое при выборке. † |

**Тип результата LMX:** `double`.

```c
double lmx_sparse_r8_uniform_01 ( int * seed )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_sparse_r8_uniform_01`](../math.lm2#L4478):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8_uniform_01(input_seed)
```

**Реализация C:** [sparse_grid_hw.c:3884 (r8_uniform_01)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3884)

Источник: [lmx_sparse_grid_hw.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:4473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4473)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_dded2b400a27c4fb"></a>
## `lmx_sparse_r8cvv_offset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows в array. |
| `nr` | `@[]int` | [in] Размеры rows. |

**Тип результата LMX:** `@int`.

```c
int * lmx_sparse_r8cvv_offset ( int m , int nr [ ] )
```

**Нативный результат:** `int *`.

**Форма вызова [`lmx_sparse_r8cvv_offset`](../math.lm2#L4137):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_offset(input_m input_nr)
```

**Реализация C:** [sparse_grid_hw.c:3977 (r8cvv_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3977)

Источник: [lmx_sparse_grid_hw.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:4130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4130) · [sparse_grid_hw.c:4003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4003) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4005)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b7e47b9e7be4a1b6"></a>
## `lmx_sparse_r8cvv_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mn` | `int` | [in] Размер cell array. |
| `a` | `@[]double` | [in] Используемый cell array. |
| `m` | `int` | [in] Число rows в array. |
| `roff` | `@[]int` | [in] Offsets rows. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_r8cvv_print ( int mn , double a [ ] , int m , int roff [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8cvv_print`](../math.lm2#L4105):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_print(input_mn input_a input_m input_roff input_title)
```

**Реализация C:** [sparse_grid_hw.c:4027 (r8cvv_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4027)

Источник: [lmx_sparse_grid_hw.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:4093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4093) · [sparse_grid_hw.c:4055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4055) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4057) · [sparse_grid_hw.c:4053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4053) · [sparse_grid_hw.c:4059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4059) · [sparse_grid_hw.c:4061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4061)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_8d6e703a8830ddf7"></a>
## `lmx_sparse_r8cvv_rget_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mn` | `int` | [in] Размер cell array. |
| `a` | `@[]double` | [in] Используемый cell array. |
| `m` | `int` | [in] Число rows в array. |
| `roff` | `@[]int` | [in] Offsets rows. |
| `i` | `int` | [in] Номер row. 0 <= I < M. |

**Тип результата LMX:** `@double`.

```c
double * lmx_sparse_r8cvv_rget_new ( int mn , double a [ ] , int m , int roff [ ] , int i )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sparse_r8cvv_rget_new`](../math.lm2#L4069):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rget_new(input_mn input_a input_m input_roff input_i)
```

**Реализация C:** [sparse_grid_hw.c:4103 (r8cvv_rget_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4103)

Источник: [lmx_sparse_grid_hw.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:4056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4056) · [sparse_grid_hw.c:4131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4131) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4137) · [sparse_grid_hw.c:4133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4133) · [sparse_grid_hw.c:4129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4129) · [sparse_grid_hw.c:4135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4135)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_87e59a5c74bba415"></a>
## `lmx_sparse_r8cvv_rset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mn` | `int` | [in] Размер cell array. |
| `a` | `@[]double` | [in] Используемый cell array. |
| `m` | `int` | [in] Число rows в array. |
| `roff` | `@[]int` | [in] Offsets rows. |
| `i` | `int` | [in] Номер row. 0 <= I < M. |
| `ai` | `@[]double` | Исходные значения, копируемые в строку i упакованного массива строк переменной длины. † |

```c
void lmx_sparse_r8cvv_rset ( int mn , double a [ ] , int m , int roff [ ] , int i , double ai [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8cvv_rset`](../math.lm2#L4088):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rset(input_mn input_a input_m input_roff input_i input_ai)
```

**Реализация C:** [sparse_grid_hw.c:4164 (r8cvv_rset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4164)

Источник: [lmx_sparse_grid_hw.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:4074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4074) · [sparse_grid_hw.c:4192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4192) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4198) · [sparse_grid_hw.c:4194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4194) · [sparse_grid_hw.c:4190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4190) · [sparse_grid_hw.c:4196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4196)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_d69cc6c96f475a19"></a>
## `lmx_sparse_r8mat_normal_01_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows и columns в array. (Аргумент 1 исходной группы `m, n`.) |
| `n` | `int` | [in] Число rows и columns в array. (Аргумент 2 исходной группы `m, n`.) |
| `seed` | `@int` | [in] Значение "seed", которое НЕ должно быть 0. |

**Тип результата LMX:** `@double`.

```c
double * lmx_sparse_r8mat_normal_01_new ( int m , int n , int * seed )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sparse_r8mat_normal_01_new`](../math.lm2#L4385):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_normal_01_new(input_m input_n input_seed)
```

**Реализация C:** [sparse_grid_hw.c:4225 (r8mat_normal_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4225)

Источник: [lmx_sparse_grid_hw.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-51) · [Адаптер LMX: math.lm2:4377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4377) · [sparse_grid_hw.c:4265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4265) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4267)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_4a168f806e29c712"></a>
## `lmx_sparse_r8mat_transpose_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows и columns. (Аргумент 1 исходной группы `m, n`.) |
| `n` | `int` | [in] Число rows и columns. (Аргумент 2 исходной группы `m, n`.) |
| `a` | `@[]double` | [in] Матрица M на N для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_r8mat_transpose_print ( int m , int n , double a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8mat_transpose_print`](../math.lm2#L4335):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print(input_m input_n input_a input_title)
```

**Реализация C:** [sparse_grid_hw.c:4284 (r8mat_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4284)

Источник: [lmx_sparse_grid_hw.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:4326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4326) · [sparse_grid_hw.c:4313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4313) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4311) · [sparse_grid_hw.c:4315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4315)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_26cf9f010176a88f"></a>
## `lmx_sparse_r8mat_transpose_print_some`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows и columns. (Аргумент 1 исходной группы `m, n`.) |
| `n` | `int` | [in] Число rows и columns. (Аргумент 2 исходной группы `m, n`.) |
| `a` | `@[]double` | [in] Матрица M на N для печати. |
| `ilo` | `int` | [in] Первые row и column для печати. (Аргумент 1 исходной группы `ilo, jlo`.) |
| `jlo` | `int` | [in] Первые row и column для печати. (Аргумент 2 исходной группы `ilo, jlo`.) |
| `ihi` | `int` | [in] Последние row и column для печати. (Аргумент 1 исходной группы `ihi, jhi`.) |
| `jhi` | `int` | [in] Последние row и column для печати. (Аргумент 2 исходной группы `ihi, jhi`.) |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_r8mat_transpose_print_some ( int m , int n , double a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8mat_transpose_print_some`](../math.lm2#L4321):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
```

**Реализация C:** [sparse_grid_hw.c:4324 (r8mat_transpose_print_some)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4324)

Источник: [lmx_sparse_grid_hw.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:4307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4307) · [sparse_grid_hw.c:4354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4354) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4358) · [sparse_grid_hw.c:4356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4356) · [sparse_grid_hw.c:4352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4352) · [sparse_grid_hw.c:4360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4360)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_79507666fe5f37b4"></a>
## `lmx_sparse_r8mat_uniform_01_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows и columns. (Аргумент 1 исходной группы `m, n`.) |
| `n` | `int` | [in] Число rows и columns. (Аргумент 2 исходной группы `m, n`.) |
| `seed` | `@int` | [in] Значение "seed". |

**Тип результата LMX:** `@double`.

```c
double * lmx_sparse_r8mat_uniform_01_new ( int m , int n , int * seed )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sparse_r8mat_uniform_01_new`](../math.lm2#L4392):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_uniform_01_new(input_m input_n input_seed)
```

**Реализация C:** [sparse_grid_hw.c:4422 (r8mat_uniform_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4422)

Источник: [lmx_sparse_grid_hw.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:4377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4377) · [sparse_grid_hw.c:4475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4475) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4477)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_2d856230c5e48b71"></a>
## `lmx_sparse_r8vec_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vectors. |
| `a1` | `@[]double` | [in] Копируемый vector. |
| `a2` | `@[]double` | [in] Копия A1. |

```c
void lmx_sparse_r8vec_copy ( int n , double a1 [ ] , double a2 [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8vec_copy`](../math.lm2#L3990):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_copy(input_n input_a1 input_a2)
```

**Реализация C:** [sparse_grid_hw.c:4513 (r8vec_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4513)

Источник: [lmx_sparse_grid_hw.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:3983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3983) · [sparse_grid_hw.c:4541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4541) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4543) · [sparse_grid_hw.c:4539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_70a197e5934a0973"></a>
## `lmx_sparse_r8vec_direct_product`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `factor_index` | `int` | [in] Index обрабатываемого factor. Первым должен обрабатываться factor 0. |
| `factor_order` | `int` | [in] Order factor. |
| `factor_value` | `@[]double` | [in] Значения factor для FACTOR_INDEX. |
| `factor_num` | `int` | [in] Число factors. |
| `point_num` | `int` | [in] Число элементов direct product. |
| `x` | `@[]double` | [in] Элементы direct product, которые строятся постепенно. |

```c
void lmx_sparse_r8vec_direct_product ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double x [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8vec_direct_product`](../math.lm2#L4302):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_x)
```

**Реализация C:** [sparse_grid_hw.c:4556 (r8vec_direct_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4556)

Источник: [lmx_sparse_grid_hw.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:4290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4290) · [sparse_grid_hw.c:4653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4653) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4661) · [sparse_grid_hw.c:4656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4656) · [sparse_grid_hw.c:4658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4658) · [sparse_grid_hw.c:4663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4663) · [sparse_grid_hw.c:4665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4665)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c51bfc183c00966c"></a>
## `lmx_sparse_r8vec_direct_product2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `factor_index` | `int` | [in] Index обрабатываемого factor. Первым должен обрабатываться factor 0. |
| `factor_order` | `int` | [in] Order factor. |
| `factor_value` | `@[]double` | [in] Значения factor для FACTOR_INDEX. |
| `factor_num` | `int` | [in] Число factors. |
| `point_num` | `int` | [in] Число элементов direct product. |
| `w` | `@[]double` | [in] Элементы direct product, которые строятся постепенно. |

```c
void lmx_sparse_r8vec_direct_product2 ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8vec_direct_product2`](../math.lm2#L4286):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product2(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_w)
```

**Реализация C:** [sparse_grid_hw.c:4729 (r8vec_direct_product2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4729)

Источник: [lmx_sparse_grid_hw.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:4274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4274) · [sparse_grid_hw.c:4826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4826) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4834) · [sparse_grid_hw.c:4829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4829) · [sparse_grid_hw.c:4831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4831) · [sparse_grid_hw.c:4836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4836) · [sparse_grid_hw.c:4838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4838)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_9ac12f74d9bc8647"></a>
## `lmx_sparse_r8vec_dot_product`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vectors. |
| `a1` | `@[]double` | [in] Два рассматриваемых vectors. (Аргумент 1 исходной группы `a1, a2`.) |
| `a2` | `@[]double` | [in] Два рассматриваемых vectors. (Аргумент 2 исходной группы `a1, a2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_sparse_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_sparse_r8vec_dot_product`](../math.lm2#L3979):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_dot_product(input_n input_a1 input_a2)
```

**Реализация C:** [sparse_grid_hw.c:4900 (r8vec_dot_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4900)

Источник: [lmx_sparse_grid_hw.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:3971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3971) · [sparse_grid_hw.c:4924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4924) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4922)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_df9e8b5ad8dfe5d4"></a>
## `lmx_sparse_r8vec_normal_01_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число требуемых значений. При отрицательном N код очищает внутреннюю memory; в частности, сохранённое значение для следующего call отбрасывается. Это полезно, например, если пользователь сбросил random number seed. |
| `seed` | `@int` | [in] Seed для random number generator. |

**Тип результата LMX:** `@double`.

```c
double * lmx_sparse_r8vec_normal_01_new ( int n , int * seed )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sparse_r8vec_normal_01_new`](../math.lm2#L4406):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_normal_01_new(input_n input_seed)
```

**Реализация C:** [sparse_grid_hw.c:4943 (r8vec_normal_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4943)

Источник: [lmx_sparse_grid_hw.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:4397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4397) · [sparse_grid_hw.c:4983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4983) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4989)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_59e36911b4825f45"></a>
## `lmx_sparse_r8vec_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число компонентов vector. |
| `a` | `@[]double` | [in] Vector для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_r8vec_print ( int n , double a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8vec_print`](../math.lm2#L4118):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_print(input_n input_a input_title)
```

**Реализация C:** [sparse_grid_hw.c:5141 (r8vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5141)

Источник: [lmx_sparse_grid_hw.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:4110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4110) · [sparse_grid_hw.c:5169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5169) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5167) · [sparse_grid_hw.c:5171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5171)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_1e1fc2a0f21cba3a"></a>
## `lmx_sparse_r8vec_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `@[]double` | [in] Используемый vector. |

**Тип результата LMX:** `double`.

```c
double lmx_sparse_r8vec_sum ( int n , double a [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_sparse_r8vec_sum`](../math.lm2#L3966):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_sum(input_n input_a)
```

**Реализация C:** [sparse_grid_hw.c:5188 (r8vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5188)

Источник: [lmx_sparse_grid_hw.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:3959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3959) · [sparse_grid_hw.c:5216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5216) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5214)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c275a9d34f8ccf4a"></a>
## `lmx_sparse_r8vec_transpose_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число компонентов vector. |
| `a` | `@[]double` | [in] Vector для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_r8vec_transpose_print ( int n , double a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8vec_transpose_print`](../math.lm2#L4125):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_transpose_print(input_n input_a input_title)
```

**Реализация C:** [sparse_grid_hw.c:5236 (r8vec_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5236)

Источник: [lmx_sparse_grid_hw.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:4110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4110) · [sparse_grid_hw.c:5275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5275) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5273) · [sparse_grid_hw.c:5277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5277)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b451e74d53563739"></a>
## `lmx_sparse_r8vec_uniform_01_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `seed` | `@int` | [in] Seed для random number generator. |

**Тип результата LMX:** `@double`.

```c
double * lmx_sparse_r8vec_uniform_01_new ( int n , int * seed )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sparse_r8vec_uniform_01_new`](../math.lm2#L4412):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_uniform_01_new(input_n input_seed)
```

**Реализация C:** [sparse_grid_hw.c:5308 (r8vec_uniform_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5308)

Источник: [lmx_sparse_grid_hw.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:4397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4397) · [sparse_grid_hw.c:5369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5369) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5371)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b9402640310133f9"></a>
## `lmx_sparse_rule_adjust`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | [in] Левая и правая конечные точки исходного interval. (Аргумент 1 исходной группы `a, b`.) |
| `b` | `double` | [in] Левая и правая конечные точки исходного interval. (Аргумент 2 исходной группы `a, b`.) |
| `c` | `double` | [in] Левая и правая конечные точки нового interval. (Аргумент 1 исходной группы `c, d`.) |
| `d` | `double` | [in] Левая и правая конечные точки нового interval. (Аргумент 2 исходной группы `c, d`.) |
| `n` | `int` | [in] Order rule. 1 <= N. |
| `x` | `@[]double` | [in] Абсциссы. |
| `w` | `@[]double` | [in] Веса. |

```c
void lmx_sparse_rule_adjust ( double a , double b , double c , double d , int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_rule_adjust`](../math.lm2#L3954):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_adjust(input_a input_b input_c input_d input_n input_x input_w)
```

**Реализация C:** [sparse_grid_hw.c:5413 (rule_adjust)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5413)

Источник: [lmx_sparse_grid_hw.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:3940](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3940) · [sparse_grid_hw.c:5441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5441) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5444) · [sparse_grid_hw.c:5447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5447) · [sparse_grid_hw.c:5452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5452) · [sparse_grid_hw.c:5450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5450)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f9361a2476db9801"></a>
## `lmx_sparse_rule_sort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows и columns. (Аргумент 1 исходной группы `m, n`.) |
| `n` | `int` | [in] Число rows и columns. (Аргумент 2 исходной группы `m, n`.) |
| `x` | `@[]double` | [in] Точки и веса. (Аргумент 1 исходной группы `x, w`.) |
| `w` | `@[]double` | [in] Точки и веса. (Аргумент 2 исходной группы `x, w`.) |

```c
void lmx_sparse_rule_sort ( int m , int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_rule_sort`](../math.lm2#L4254):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_sort(input_m input_n input_x input_w)
```

**Реализация C:** [sparse_grid_hw.c:5482 (rule_sort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5482)

Источник: [lmx_sparse_grid_hw.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:4246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4246) · [sparse_grid_hw.c:5509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5509) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5511)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_2e76b0db8c0f4d12"></a>
## `lmx_sparse_sort_heap_external`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Длина входного списка. |
| `indx` | `@int` | Управление внешней сортировкой: начать с нуля, затем выполнять выдаваемые запросы сравнения или обмена до возврата нуля. † |
| `i` | `@int` | [out] *J. При return с положительным INDX пользователь должен поменять местами элементы I и J своего списка. При return с отрицательным INDX пользователь должен сравнить элементы I и J. |
| `j` | `@int` | [out] И положительное значение в остальных случаях. Если INDX равен 0, sorting завершён. |
| `isgn` | `int` | Результат сравнения после запроса с отрицательным indx: отрицательный, если элемент i предшествует j, иначе положительный. † |

```c
void lmx_sparse_sort_heap_external ( int n , int * indx , int * i , int * j , int isgn )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_sort_heap_external`](../math.lm2#L4430):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_sort_heap_external(input_n input_indx input_i input_j input_isgn)
```

**Реализация C:** [sparse_grid_hw.c:5597 (sort_heap_external)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5597)

Источник: [lmx_sparse_grid_hw.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:4417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4417) · [sparse_grid_hw.c:5657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5657) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5654) · [sparse_grid_hw.c:5637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5637)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_aef59598771a4dfc"></a>
## `lmx_sparse_symmetric_sparse_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nr` | `int` | [in] Размерность rule в positive orthant. |
| `dim` | `int` | [in] Размерность. |
| `nodes` | `@[]double` | [in] Узлы для positive orthant. |
| `x0` | `double` | [in] Точка симметрии 1D rule, обычно 0. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_symmetric_sparse_size ( int nr , int dim , double nodes [ ] , double x0 )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_symmetric_sparse_size`](../math.lm2#L4241):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_symmetric_sparse_size(input_nr input_dim input_nodes input_x0)
```

**Реализация C:** [sparse_grid_hw.c:5791 (symmetric_sparse_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5791)

Источник: [lmx_sparse_grid_hw.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:4231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4231) · [sparse_grid_hw.c:5820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5820) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5825) · [sparse_grid_hw.c:5822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5822) · [sparse_grid_hw.c:5827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5827)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_2e10068388e92b71"></a>
## `lmx_sparse_tensor_product`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | [in] Размерность пространства. |
| `order1d` | `@[]int` | [in] Order каждого 1D rule. |
| `n1d` | `int` | [in] Число 1D items. |
| `x1d` | `@[]double` | [in] Узлы 1D. |
| `w1d` | `@[]double` | [in] Веса 1D. |
| `n` | `int` | [in] Число N-dimensional items. |
| `xnd` | `@[]double` | [out] Узлы. |
| `wnd` | `@[]double` | [out] Веса. |

```c
void lmx_sparse_tensor_product ( int d , int order1d [ ] , int n1d , double x1d [ ] , double w1d [ ] , int n , double xnd [ ] , double wnd [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_tensor_product`](../math.lm2#L4186):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product(input_d input_order1d input_n1d input_x1d input_w1d input_n input_xnd input_wnd)
```

**Реализация C:** [sparse_grid_hw.c:5862 (tensor_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5862)

Источник: [lmx_sparse_grid_hw.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:4170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4170) · [sparse_grid_hw.c:5903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5903) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5913) · [sparse_grid_hw.c:5907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5907) · [sparse_grid_hw.c:5905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5905) · [sparse_grid_hw.c:5911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5911) · [sparse_grid_hw.c:5919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5919) · [sparse_grid_hw.c:5909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5909) · [sparse_grid_hw.c:5917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5917)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_05de92f1b3ab9f8d"></a>
## `lmx_sparse_tensor_product_cell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nc` | `int` | [in] Число items в cell arrays. |
| `xc` | `@[]double` | [in] Cell array с точками для 1D rules. |
| `wc` | `@[]double` | [in] Cell array с весами для 1D rules. |
| `dim` | `int` | [in] Размерность пространства. |
| `nr` | `@[]int` | [in] Длина каждой row в cell array. |
| `roff` | `@[]int` | [in] Offsets для cell arrays. |
| `np` | `int` | [in] Число точек в product rule. |
| `xp` | `@[]double` | [out] Узлы. |
| `wp` | `@[]double` | [out] Веса. |

```c
void lmx_sparse_tensor_product_cell ( int nc , double xc [ ] , double wc [ ] , int dim , int nr [ ] , int roff [ ] , int np , double xp [ ] , double wp [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_tensor_product_cell`](../math.lm2#L4051):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product_cell(input_nc input_xc input_wc input_dim input_nr input_roff input_np input_xp input_wp)
```

**Реализация C:** [sparse_grid_hw.c:5950 (tensor_product_cell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5950)

Источник: [lmx_sparse_grid_hw.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:4034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4034) · [sparse_grid_hw.c:5993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5993) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5985) · [sparse_grid_hw.c:6000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-6000) · [sparse_grid_hw.c:5995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5995) · [sparse_grid_hw.c:5998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5998) · [sparse_grid_hw.c:5990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5990) · [sparse_grid_hw.c:6006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-6006) · [sparse_grid_hw.c:5987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5987) · [sparse_grid_hw.c:6004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-6004)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)
