# base:sparse_grid_hw — справка по методам

Закреплённая версия исходников: `upstream-snapshot-2026-11-25`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_fa156a7169e8f8e5"></a>
## `lmx_sparse_cc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Order rule. 1 <= N. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_sparse_cc ( int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_cc`](../math.lm2#L4147):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cc(input_n input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:202 (cc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-202)

Источник: [lmx_sparse_grid_hw.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L11) · [sparse_grid_hw.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L238) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L245) · [sparse_grid_hw.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L243)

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

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 5. Пример не запускался (NOT_RUN).

**Форма вызова [`lmx_sparse_cce_order`](../math.lm2#L3992):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cce_order(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:10 (cce_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-10)

Источник: [lmx_sparse_grid_hw.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L8) · [sparse_grid_hw.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L32) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_ccl_order`](../math.lm2#L3997):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:63 (ccl_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-63)

Источник: [lmx_sparse_grid_hw.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L9) · [sparse_grid_hw.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L85) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_ccs_order`](../math.lm2#L4002):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccs_order(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:110 (ccs_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-110)

Источник: [lmx_sparse_grid_hw.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L10) · [sparse_grid_hw.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L165) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_fn_integral`](../math.lm2#L3941):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_integral(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:321 (fn_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-321)

Источник: [lmx_sparse_grid_hw.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L12) · [sparse_grid_hw.c:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L343) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_243072d639cc1dc5"></a>
## `lmx_sparse_fn_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | [in] Размерность пространства. |
| `n` | `int` | [in] количество очков. |
| `x` | `double_array_parameter` | [in] Точки. |

**Тип результата LMX:** `@double`.

```c
double * lmx_sparse_fn_value ( int d , int n , double x [ ] )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sparse_fn_value`](../math.lm2#L4371):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_value(input_d input_n input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:359 (fn_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-359)

Источник: [lmx_sparse_grid_hw.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L13) · [sparse_grid_hw.c:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L381) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L383) · [sparse_grid_hw.c:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L385)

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

**Форма вызова [`lmx_sparse_fu_integral`](../math.lm2#L3946):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_integral(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:407 (fu_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-407)

Источник: [lmx_sparse_grid_hw.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L14) · [sparse_grid_hw.c:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L434) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f034acd3ce33d027"></a>
## `lmx_sparse_fu_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | [in] Размерность пространства. |
| `n` | `int` | [in] количество очков. |
| `x` | `double_array_parameter` | [in] Точки. |

**Тип результата LMX:** `@double`.

```c
double * lmx_sparse_fu_value ( int d , int n , double x [ ] )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sparse_fu_value`](../math.lm2#L4378):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_value(input_d input_n input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:449 (fu_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-449)

Источник: [lmx_sparse_grid_hw.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L15) · [sparse_grid_hw.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L471) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L473) · [sparse_grid_hw.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L475)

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

**Форма вызова [`lmx_sparse_get_seq`](../math.lm2#L3932):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_get_seq(input_d input_norm input_seq_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:503 (get_seq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-503)

Источник: [lmx_sparse_grid_hw.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L16) · [sparse_grid_hw.c:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L547) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L550) · [sparse_grid_hw.c:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L553)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_054f664d7cc7334b"></a>
## `lmx_sparse_gqn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число точек и весов. 1 <= N <= 25. |
| `x` | `double_array_parameter` | [out] Узлы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_sparse_gqn ( int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_gqn`](../math.lm2#L4154):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn(input_n input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:639 (gqn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-639)

Источник: [lmx_sparse_grid_hw.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L17) · [sparse_grid_hw.c:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L674) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L681) · [sparse_grid_hw.c:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L679)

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

**Форма вызова [`lmx_sparse_gqn2_order`](../math.lm2#L4007):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn2_order(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:1163 (gqn2_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1163)

Источник: [lmx_sparse_grid_hw.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L19) · [sparse_grid_hw.c:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1191) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_gqn_order`](../math.lm2#L4012):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn_order(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:1106 (gqn_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1106)

Источник: [lmx_sparse_grid_hw.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L18) · [sparse_grid_hw.c:1128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1128) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_71a0683b022c6735"></a>
## `lmx_sparse_gqu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число точек и весов. 1 <= N <= 25. |
| `x` | `double_array_parameter` | [out] Узлы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_sparse_gqu ( int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_gqu`](../math.lm2#L4161):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu(input_n input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:1226 (gqu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1226)

Источник: [lmx_sparse_grid_hw.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L20) · [sparse_grid_hw.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1260) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1267) · [sparse_grid_hw.c:1265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1265)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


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

**Форма вызова [`lmx_sparse_gqu_order`](../math.lm2#L4017):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu_order(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:1692 (gqu_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1692)

Источник: [lmx_sparse_grid_hw.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L21) · [sparse_grid_hw.c:1714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1714) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_i4_choose`](../math.lm2#L4048):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_choose(input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:1749 (i4_choose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1749)

Источник: [lmx_sparse_grid_hw.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L22) · [sparse_grid_hw.c:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1788) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_i4_factorial2`](../math.lm2#L4037):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_factorial2(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:1826 (i4_factorial2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1826)

Источник: [lmx_sparse_grid_hw.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L23) · [sparse_grid_hw.c:1853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1853) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_i4_max`](../math.lm2#L3966):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_max(input_i1 input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:1883 (i4_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1883)

Источник: [lmx_sparse_grid_hw.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L24) · [sparse_grid_hw.c:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1905) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_i4_min`](../math.lm2#L3972):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_min(input_i1 input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:1926 (i4_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1926)

Источник: [lmx_sparse_grid_hw.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L25) · [sparse_grid_hw.c:1948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1948) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_i4_mop`](../math.lm2#L3955):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_mop(input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:1969 (i4_mop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1969)

Источник: [lmx_sparse_grid_hw.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L26) · [sparse_grid_hw.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1995) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_i4_power`](../math.lm2#L3983):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_power(input_i input_j)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2017 (i4_power)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2017)

Источник: [lmx_sparse_grid_hw.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L27) · [sparse_grid_hw.c:2039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2039) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b748b42163c8afa5"></a>
## `lmx_sparse_i4mat_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows в A. |
| `n` | `int` | [in] Число columns в A. |
| `a` | `int_array_parameter` | [in] Матрица M на N. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_i4mat_print ( int m , int n , int a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_i4mat_print`](../math.lm2#L4543):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print(input_m input_n input_a input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2097 (i4mat_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2097)

Источник: [lmx_sparse_grid_hw.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L28) · [sparse_grid_hw.c:2127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2127) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2123) · [sparse_grid_hw.c:2125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2125) · [sparse_grid_hw.c:2129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2129)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b34539324294eec9"></a>
## `lmx_sparse_i4mat_print_some`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows матрицы. M должен быть положительным. |
| `n` | `int` | [in] Число columns матрицы. N должен быть положительным. |
| `a` | `int_array_parameter` | [in] Используемая матрица. |
| `ilo` | `int` | [in] Задают первые row и column, а также последние row и column для печати. (Аргумент 1 исходной группы `ilo, jlo, ihi, jhi`.) |
| `jlo` | `int` | [in] Задают первые row и column, а также последние row и column для печати. (Аргумент 2 исходной группы `ilo, jlo, ihi, jhi`.) |
| `ihi` | `int` | [in] Задают первые row и column, а также последние row и column для печати. (Аргумент 3 исходной группы `ilo, jlo, ihi, jhi`.) |
| `jhi` | `int` | [in] Задают первые row и column, а также последние row и column для печати. (Аргумент 4 исходной группы `ilo, jlo, ihi, jhi`.) |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_i4mat_print_some ( int m , int n , int a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_i4mat_print_some`](../math.lm2#L4528):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2138 (i4mat_print_some)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2138)

Источник: [lmx_sparse_grid_hw.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L29) · [sparse_grid_hw.c:2171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2171) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2173) · [sparse_grid_hw.c:2165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2165) · [sparse_grid_hw.c:2168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2168) · [sparse_grid_hw.c:2176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2176)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_1d0abb9cdf9922b3"></a>
## `lmx_sparse_i4vec_cum0_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `int_array_parameter` | [in] Суммируемый vector. |

**Тип результата LMX:** `@int`.

```c
int * lmx_sparse_i4vec_cum0_new ( int n , int a [ ] )
```

**Нативный результат:** `int *`.

**Форма вызова [`lmx_sparse_i4vec_cum0_new`](../math.lm2#L4314):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_cum0_new(input_n input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2245 (i4vec_cum0_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2245)

Источник: [lmx_sparse_grid_hw.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L31) · [sparse_grid_hw.c:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2286) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2284)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_23a5d0bfa4e94e7d"></a>
## `lmx_sparse_i4vec_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число компонентов vector. |
| `a` | `int_array_parameter` | [in] Vector для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_i4vec_print ( int n , int a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_i4vec_print`](../math.lm2#L4350):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_print(input_n input_a input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2309 (i4vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2309)

Источник: [lmx_sparse_grid_hw.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L32) · [sparse_grid_hw.c:2337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2337) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2335) · [sparse_grid_hw.c:2339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2339)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c206b04bde242206"></a>
## `lmx_sparse_i4vec_product`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `int_array_parameter` | [in] Используемый vector |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_i4vec_product ( int n , int a [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_i4vec_product`](../math.lm2#L4297):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_product(input_n input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2356 (i4vec_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2356)

Источник: [lmx_sparse_grid_hw.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L33) · [sparse_grid_hw.c:2394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2394) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2392)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_dc74f509b3ff66a9"></a>
## `lmx_sparse_i4vec_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `int_array_parameter` | [in] Суммируемый vector. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_i4vec_sum ( int n , int a [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_i4vec_sum`](../math.lm2#L4303):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_sum(input_n input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2414 (i4vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2414)

Источник: [lmx_sparse_grid_hw.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L34) · [sparse_grid_hw.c:2452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2452) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2450)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_39df382874b79cad"></a>
## `lmx_sparse_i4vec_transpose_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число компонентов vector. |
| `a` | `int_array_parameter` | [in] Vector для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_i4vec_transpose_print ( int n , int a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_i4vec_transpose_print`](../math.lm2#L4357):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_transpose_print(input_n input_a input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2472 (i4vec_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2472)

Источник: [lmx_sparse_grid_hw.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L35) · [sparse_grid_hw.c:2509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2509) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2507) · [sparse_grid_hw.c:2511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2511)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_a1aab498d4e8cea6"></a>
## `lmx_sparse_kpn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Order rule. |
| `x` | `double_array_parameter` | [out] Узлы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_sparse_kpn ( int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_kpn`](../math.lm2#L4168):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn(input_n input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2546 (kpn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2546)

Источник: [lmx_sparse_grid_hw.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L36) · [sparse_grid_hw.c:2592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2592) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2598) · [sparse_grid_hw.c:2596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2596)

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

**Форма вызова [`lmx_sparse_kpn_order`](../math.lm2#L4022):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn_order(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2786 (kpn_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2786)

Источник: [lmx_sparse_grid_hw.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L37) · [sparse_grid_hw.c:2808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2808) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_de3c2cb2f132d4a4"></a>
## `lmx_sparse_kpu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Order rule. Допустимы только следующие входные значения N: 1, 3, 7, 15, 31 и 63. |
| `x` | `double_array_parameter` | [out] Узлы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_sparse_kpu ( int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_kpu`](../math.lm2#L4175):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu(input_n input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:2874 (kpu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2874)

Источник: [lmx_sparse_grid_hw.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L38) · [sparse_grid_hw.c:2923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2923) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:2930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2930) · [sparse_grid_hw.c:2928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2928)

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

**Форма вызова [`lmx_sparse_kpu_order`](../math.lm2#L4027):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu_order(input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:3233 (kpu_order)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3233)

Источник: [lmx_sparse_grid_hw.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L39) · [sparse_grid_hw.c:3255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3255) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276)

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

**Форма вызова [`lmx_sparse_num_seq`](../math.lm2#L4054):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_num_seq(input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:3310 (num_seq)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3310)

Источник: [lmx_sparse_grid_hw.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L40) · [sparse_grid_hw.c:3370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3370) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3368)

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
| `nodes` | `double_array_parameter` | [out] Узлы sparse rule. |
| `weights` | `double_array_parameter` | [out] Веса sparse rule. |

```c
void lmx_sparse_nwspgr ( void rule ( int n , double x [ ] , double w [ ] ) , int rule_order ( int l ) , int dim , int k , int r_size , int * s_size , double nodes [ ] , double weights [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_nwspgr`](../math.lm2#L4644):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr(input_rule input_rule_order input_dim input_k input_r_size input_s_size input_nodes input_weights)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:3386 (nwspgr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3386)

Источник: [lmx_sparse_grid_hw.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L41) · [sparse_grid_hw.c:3425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3425) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3427) · [sparse_grid_hw.c:3436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3436) · [sparse_grid_hw.c:3429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3429) · [sparse_grid_hw.c:3418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3418) · [sparse_grid_hw.c:3422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3422) · [sparse_grid_hw.c:3433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3433) · [sparse_grid_hw.c:3438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3438)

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

**Форма вызова [`lmx_sparse_nwspgr_size`](../math.lm2#L4619):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(input_rule_order input_dim input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:3705 (nwspgr_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3705)

Источник: [lmx_sparse_grid_hw.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L44) · [sparse_grid_hw.c:3743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3743) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3745) · [sparse_grid_hw.c:3740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3740)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_4d71ee1acfcfe636"></a>
## `lmx_sparse_quad_rule_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Размерность пространства. |
| `n` | `int` | [in] количество очков. |
| `x` | `double_array_parameter` | [in] Абсциссы. |
| `w` | `double_array_parameter` | [in] Веса. |
| `title` | `@char` | [in] Заголовок rule. |

```c
void lmx_sparse_quad_rule_print ( int m , int n , double x [ ] , double w [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_quad_rule_print`](../math.lm2#L4426):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_quad_rule_print(input_m input_n input_x input_w input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:3823 (quad_rule_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3823)

Источник: [lmx_sparse_grid_hw.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L45) · [sparse_grid_hw.c:3845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3845) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:3847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3847) · [sparse_grid_hw.c:3853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3853) · [sparse_grid_hw.c:3851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3851) · [sparse_grid_hw.c:3849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3849)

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

**Форма вызова [`lmx_sparse_r8_uniform_01`](../math.lm2#L4654):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8_uniform_01(input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:3884 (r8_uniform_01)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3884)

Источник: [lmx_sparse_grid_hw.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L46)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_dded2b400a27c4fb"></a>
## `lmx_sparse_r8cvv_offset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows в array. |
| `nr` | `int_array_parameter` | [in] Размеры rows. |

**Тип результата LMX:** `@int`.

```c
int * lmx_sparse_r8cvv_offset ( int m , int nr [ ] )
```

**Нативный результат:** `int *`.

**Форма вызова [`lmx_sparse_r8cvv_offset`](../math.lm2#L4286):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_offset(input_m input_nr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:3977 (r8cvv_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3977)

Источник: [lmx_sparse_grid_hw.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L47) · [sparse_grid_hw.c:4003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4003) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4005)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_b7e47b9e7be4a1b6"></a>
## `lmx_sparse_r8cvv_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mn` | `int` | [in] Размер cell array. |
| `a` | `double_array_parameter` | [in] Используемый cell array. |
| `m` | `int` | [in] Число rows в array. |
| `roff` | `int_array_parameter` | [in] Offsets rows. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_r8cvv_print ( int mn , double a [ ] , int m , int roff [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8cvv_print`](../math.lm2#L4254):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_print(input_mn input_a input_m input_roff input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4027 (r8cvv_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4027)

Источник: [lmx_sparse_grid_hw.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L48) · [sparse_grid_hw.c:4055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4055) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4057) · [sparse_grid_hw.c:4053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4053) · [sparse_grid_hw.c:4059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4059) · [sparse_grid_hw.c:4061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4061)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_8d6e703a8830ddf7"></a>
## `lmx_sparse_r8cvv_rget_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mn` | `int` | [in] Размер cell array. |
| `a` | `double_array_parameter` | [in] Используемый cell array. |
| `m` | `int` | [in] Число rows в array. |
| `roff` | `int_array_parameter` | [in] Offsets rows. |
| `i` | `int` | [in] Номер row. 0 <= I < M. |

**Тип результата LMX:** `@double`.

```c
double * lmx_sparse_r8cvv_rget_new ( int mn , double a [ ] , int m , int roff [ ] , int i )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sparse_r8cvv_rget_new`](../math.lm2#L4218):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rget_new(input_mn input_a input_m input_roff input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4103 (r8cvv_rget_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4103)

Источник: [lmx_sparse_grid_hw.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L49) · [sparse_grid_hw.c:4131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4131) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4137) · [sparse_grid_hw.c:4133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4133) · [sparse_grid_hw.c:4129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4129) · [sparse_grid_hw.c:4135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4135)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_87e59a5c74bba415"></a>
## `lmx_sparse_r8cvv_rset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mn` | `int` | [in] Размер cell array. |
| `a` | `double_array_parameter` | [in] Используемый cell array. |
| `m` | `int` | [in] Число rows в array. |
| `roff` | `int_array_parameter` | [in] Offsets rows. |
| `i` | `int` | [in] Номер row. 0 <= I < M. |
| `ai` | `double_array_parameter` | Исходные значения, копируемые в строку i упакованного массива строк переменной длины. † |

```c
void lmx_sparse_r8cvv_rset ( int mn , double a [ ] , int m , int roff [ ] , int i , double ai [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8cvv_rset`](../math.lm2#L4237):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rset(input_mn input_a input_m input_roff input_i input_ai)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4164 (r8cvv_rset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4164)

Источник: [lmx_sparse_grid_hw.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L50) · [sparse_grid_hw.c:4192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4192) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4198) · [sparse_grid_hw.c:4194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4194) · [sparse_grid_hw.c:4190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4190) · [sparse_grid_hw.c:4196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4196)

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

**Форма вызова [`lmx_sparse_r8mat_normal_01_new`](../math.lm2#L4557):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_normal_01_new(input_m input_n input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4225 (r8mat_normal_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4225)

Источник: [lmx_sparse_grid_hw.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L51) · [sparse_grid_hw.c:4265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4265) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4267)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_4a168f806e29c712"></a>
## `lmx_sparse_r8mat_transpose_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows и columns. (Аргумент 1 исходной группы `m, n`.) |
| `n` | `int` | [in] Число rows и columns. (Аргумент 2 исходной группы `m, n`.) |
| `a` | `double_array_parameter` | [in] Матрица M на N для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_r8mat_transpose_print ( int m , int n , double a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8mat_transpose_print`](../math.lm2#L4501):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print(input_m input_n input_a input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4284 (r8mat_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4284)

Источник: [lmx_sparse_grid_hw.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L52) · [sparse_grid_hw.c:4313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4313) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4311) · [sparse_grid_hw.c:4315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4315)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_26cf9f010176a88f"></a>
## `lmx_sparse_r8mat_transpose_print_some`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows и columns. (Аргумент 1 исходной группы `m, n`.) |
| `n` | `int` | [in] Число rows и columns. (Аргумент 2 исходной группы `m, n`.) |
| `a` | `double_array_parameter` | [in] Матрица M на N для печати. |
| `ilo` | `int` | [in] Первые row и column для печати. (Аргумент 1 исходной группы `ilo, jlo`.) |
| `jlo` | `int` | [in] Первые row и column для печати. (Аргумент 2 исходной группы `ilo, jlo`.) |
| `ihi` | `int` | [in] Последние row и column для печати. (Аргумент 1 исходной группы `ihi, jhi`.) |
| `jhi` | `int` | [in] Последние row и column для печати. (Аргумент 2 исходной группы `ihi, jhi`.) |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_r8mat_transpose_print_some ( int m , int n , double a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8mat_transpose_print_some`](../math.lm2#L4486):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4324 (r8mat_transpose_print_some)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4324)

Источник: [lmx_sparse_grid_hw.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L53) · [sparse_grid_hw.c:4354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4354) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4358) · [sparse_grid_hw.c:4356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4356) · [sparse_grid_hw.c:4352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4352) · [sparse_grid_hw.c:4360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4360)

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

**Форма вызова [`lmx_sparse_r8mat_uniform_01_new`](../math.lm2#L4564):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_uniform_01_new(input_m input_n input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4422 (r8mat_uniform_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4422)

Источник: [lmx_sparse_grid_hw.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L55) · [sparse_grid_hw.c:4475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4475) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4477)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_2d856230c5e48b71"></a>
## `lmx_sparse_r8vec_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vectors. |
| `a1` | `double_array_parameter` | [in] Копируемый vector. |
| `a2` | `double_array_parameter` | [in] Копия A1. |

```c
void lmx_sparse_r8vec_copy ( int n , double a1 [ ] , double a2 [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8vec_copy`](../math.lm2#L4135):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_copy(input_n input_a1 input_a2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4513 (r8vec_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4513)

Источник: [lmx_sparse_grid_hw.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L56) · [sparse_grid_hw.c:4541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4541) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4543) · [sparse_grid_hw.c:4539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_70a197e5934a0973"></a>
## `lmx_sparse_r8vec_direct_product`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `factor_index` | `int` | [in] Index обрабатываемого factor. Первым должен обрабатываться factor 0. |
| `factor_order` | `int` | [in] Order factor. |
| `factor_value` | `double_array_parameter` | [in] Значения factor для FACTOR_INDEX. |
| `factor_num` | `int` | [in] Число factors. |
| `point_num` | `int` | [in] Число элементов direct product. |
| `x` | `double_array_parameter` | [in] Элементы direct product, которые строятся постепенно. |

```c
void lmx_sparse_r8vec_direct_product ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double x [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8vec_direct_product`](../math.lm2#L4463):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4556 (r8vec_direct_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4556)

Источник: [lmx_sparse_grid_hw.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L57) · [sparse_grid_hw.c:4653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4653) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4661) · [sparse_grid_hw.c:4656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4656) · [sparse_grid_hw.c:4658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4658) · [sparse_grid_hw.c:4663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4663) · [sparse_grid_hw.c:4665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4665)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c51bfc183c00966c"></a>
## `lmx_sparse_r8vec_direct_product2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `factor_index` | `int` | [in] Index обрабатываемого factor. Первым должен обрабатываться factor 0. |
| `factor_order` | `int` | [in] Order factor. |
| `factor_value` | `double_array_parameter` | [in] Значения factor для FACTOR_INDEX. |
| `factor_num` | `int` | [in] Число factors. |
| `point_num` | `int` | [in] Число элементов direct product. |
| `w` | `double_array_parameter` | [in] Элементы direct product, которые строятся постепенно. |

```c
void lmx_sparse_r8vec_direct_product2 ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8vec_direct_product2`](../math.lm2#L4445):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product2(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4729 (r8vec_direct_product2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4729)

Источник: [lmx_sparse_grid_hw.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L59) · [sparse_grid_hw.c:4826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4826) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4834) · [sparse_grid_hw.c:4829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4829) · [sparse_grid_hw.c:4831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4831) · [sparse_grid_hw.c:4836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4836) · [sparse_grid_hw.c:4838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4838)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_9ac12f74d9bc8647"></a>
## `lmx_sparse_r8vec_dot_product`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vectors. |
| `a1` | `double_array_parameter` | [in] Два рассматриваемых vectors. (Аргумент 1 исходной группы `a1, a2`.) |
| `a2` | `double_array_parameter` | [in] Два рассматриваемых vectors. (Аргумент 2 исходной группы `a1, a2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_sparse_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_sparse_r8vec_dot_product`](../math.lm2#L4123):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_dot_product(input_n input_a1 input_a2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4900 (r8vec_dot_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4900)

Источник: [lmx_sparse_grid_hw.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L61) · [sparse_grid_hw.c:4924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4924) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4922)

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

**Форма вызова [`lmx_sparse_r8vec_normal_01_new`](../math.lm2#L4578):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_normal_01_new(input_n input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:4943 (r8vec_normal_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4943)

Источник: [lmx_sparse_grid_hw.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L62) · [sparse_grid_hw.c:4983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4983) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:4989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4989)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_59e36911b4825f45"></a>
## `lmx_sparse_r8vec_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число компонентов vector. |
| `a` | `double_array_parameter` | [in] Vector для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_r8vec_print ( int n , double a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8vec_print`](../math.lm2#L4267):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_print(input_n input_a input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:5141 (r8vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5141)

Источник: [lmx_sparse_grid_hw.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L63) · [sparse_grid_hw.c:5169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5169) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5167) · [sparse_grid_hw.c:5171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5171)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_1e1fc2a0f21cba3a"></a>
## `lmx_sparse_r8vec_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `double_array_parameter` | [in] Используемый vector. |

**Тип результата LMX:** `double`.

```c
double lmx_sparse_r8vec_sum ( int n , double a [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_sparse_r8vec_sum`](../math.lm2#L4109):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_sum(input_n input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:5188 (r8vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5188)

Источник: [lmx_sparse_grid_hw.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L64) · [sparse_grid_hw.c:5216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5216) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5214)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_c275a9d34f8ccf4a"></a>
## `lmx_sparse_r8vec_transpose_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число компонентов vector. |
| `a` | `double_array_parameter` | [in] Vector для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_sparse_r8vec_transpose_print ( int n , double a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_r8vec_transpose_print`](../math.lm2#L4274):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_transpose_print(input_n input_a input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:5236 (r8vec_transpose_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5236)

Источник: [lmx_sparse_grid_hw.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L65) · [sparse_grid_hw.c:5275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5275) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5273) · [sparse_grid_hw.c:5277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5277)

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

**Форма вызова [`lmx_sparse_r8vec_uniform_01_new`](../math.lm2#L4584):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_uniform_01_new(input_n input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:5308 (r8vec_uniform_01_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5308)

Источник: [lmx_sparse_grid_hw.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L66) · [sparse_grid_hw.c:5369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5369) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5371)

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
| `x` | `double_array_parameter` | [in] Абсциссы. |
| `w` | `double_array_parameter` | [in] Веса. |

```c
void lmx_sparse_rule_adjust ( double a , double b , double c , double d , int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_rule_adjust`](../math.lm2#L4097):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_adjust(input_a input_b input_c input_d input_n input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:5413 (rule_adjust)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5413)

Источник: [lmx_sparse_grid_hw.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L67) · [sparse_grid_hw.c:5441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5441) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5444) · [sparse_grid_hw.c:5447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5447) · [sparse_grid_hw.c:5452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5452) · [sparse_grid_hw.c:5450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5450)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_f9361a2476db9801"></a>
## `lmx_sparse_rule_sort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | [in] Число rows и columns. (Аргумент 1 исходной группы `m, n`.) |
| `n` | `int` | [in] Число rows и columns. (Аргумент 2 исходной группы `m, n`.) |
| `x` | `double_array_parameter` | [in] Точки и веса. (Аргумент 1 исходной группы `x, w`.) |
| `w` | `double_array_parameter` | [in] Точки и веса. (Аргумент 2 исходной группы `x, w`.) |

```c
void lmx_sparse_rule_sort ( int m , int n , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_rule_sort`](../math.lm2#L4409):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_sort(input_m input_n input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:5482 (rule_sort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5482)

Источник: [lmx_sparse_grid_hw.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L69) · [sparse_grid_hw.c:5509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5509) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5511)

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

**Форма вызова [`lmx_sparse_sort_heap_external`](../math.lm2#L4602):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_sort_heap_external(input_n input_indx input_i input_j input_isgn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:5597 (sort_heap_external)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5597)

Источник: [lmx_sparse_grid_hw.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L70) · [sparse_grid_hw.c:5657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5657) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5654) · [sparse_grid_hw.c:5637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5637)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_aef59598771a4dfc"></a>
## `lmx_sparse_symmetric_sparse_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nr` | `int` | [in] Размерность rule в positive orthant. |
| `dim` | `int` | [in] Размерность. |
| `nodes` | `double_array_parameter` | [in] Узлы для positive orthant. |
| `x0` | `double` | [in] Точка симметрии 1D rule, обычно 0. |

**Тип результата LMX:** `int`.

```c
int lmx_sparse_symmetric_sparse_size ( int nr , int dim , double nodes [ ] , double x0 )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sparse_symmetric_sparse_size`](../math.lm2#L4394):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_symmetric_sparse_size(input_nr input_dim input_nodes input_x0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:5791 (symmetric_sparse_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5791)

Источник: [lmx_sparse_grid_hw.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L71) · [sparse_grid_hw.c:5820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5820) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5825) · [sparse_grid_hw.c:5822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5822) · [sparse_grid_hw.c:5827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5827)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_2e10068388e92b71"></a>
## `lmx_sparse_tensor_product`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | [in] Размерность пространства. |
| `order1d` | `int_array_parameter` | [in] Order каждого 1D rule. |
| `n1d` | `int` | [in] Число 1D items. |
| `x1d` | `double_array_parameter` | [in] Узлы 1D. |
| `w1d` | `double_array_parameter` | [in] Веса 1D. |
| `n` | `int` | [in] Число N-dimensional items. |
| `xnd` | `double_array_parameter` | [out] Узлы. |
| `wnd` | `double_array_parameter` | [out] Веса. |

```c
void lmx_sparse_tensor_product ( int d , int order1d [ ] , int n1d , double x1d [ ] , double w1d [ ] , int n , double xnd [ ] , double wnd [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_tensor_product`](../math.lm2#L4337):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product(input_d input_order1d input_n1d input_x1d input_w1d input_n input_xnd input_wnd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:5862 (tensor_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5862)

Источник: [lmx_sparse_grid_hw.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L72) · [sparse_grid_hw.c:5903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5903) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5913) · [sparse_grid_hw.c:5907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5907) · [sparse_grid_hw.c:5905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5905) · [sparse_grid_hw.c:5911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5911) · [sparse_grid_hw.c:5919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5919) · [sparse_grid_hw.c:5909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5909) · [sparse_grid_hw.c:5917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5917)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)


<a id="method-capi_05de92f1b3ab9f8d"></a>
## `lmx_sparse_tensor_product_cell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nc` | `int` | [in] Число items в cell arrays. |
| `xc` | `double_array_parameter` | [in] Cell array с точками для 1D rules. |
| `wc` | `double_array_parameter` | [in] Cell array с весами для 1D rules. |
| `dim` | `int` | [in] Размерность пространства. |
| `nr` | `int_array_parameter` | [in] Длина каждой row в cell array. |
| `roff` | `int_array_parameter` | [in] Offsets для cell arrays. |
| `np` | `int` | [in] Число точек в product rule. |
| `xp` | `double_array_parameter` | [out] Узлы. |
| `wp` | `double_array_parameter` | [out] Веса. |

```c
void lmx_sparse_tensor_product_cell ( int nc , double xc [ ] , double wc [ ] , int dim , int nr [ ] , int roff [ ] , int np , double xp [ ] , double wp [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sparse_tensor_product_cell`](../math.lm2#L4200):**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product_cell(input_nc input_xc input_wc input_dim input_nr input_roff input_np input_xp input_wp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sparse_grid_hw.c:5950 (tensor_product_cell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5950)

Источник: [lmx_sparse_grid_hw.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L74) · [sparse_grid_hw.c:5993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5993) · [Quadrature.cmake:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L46) · [QuadratureSymbols.cmake:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L276) · [sparse_grid_hw.c:5985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5985) · [sparse_grid_hw.c:6000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L6000) · [sparse_grid_hw.c:5995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5995) · [sparse_grid_hw.c:5998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5998) · [sparse_grid_hw.c:5990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5990) · [sparse_grid_hw.c:6006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L6006) · [sparse_grid_hw.c:5987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5987) · [sparse_grid_hw.c:6004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L6004)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)
