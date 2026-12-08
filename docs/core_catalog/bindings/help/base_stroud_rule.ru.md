# base:stroud_rule — справка по методам

Закреплённая версия исходников: `upstream-snapshot-2026-11-25`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_dd7e63da60204428"></a>
## `lmx_stroud_ball_f1_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя пользовательской функции, вычисляющей F в N-vector X. |
| `n` | `int` | [in] Размерность пространства. |
| `center` | `double_array_parameter` | [in] Центр шара. |
| `r` | `double` | [in] Радиус шара. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_f1_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_f1_nd`](../math.lm2#L6386):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_f1_nd(input_func input_n input_center input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:11 (ball_f1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11)

Источник: [lmx_stroud.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L8) · [stroud_rule.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L55) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L50) · [stroud_rule.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L53) · [stroud_rule.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L57)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98a0cbc63989ff6b"></a>
## `lmx_stroud_ball_f3_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя пользовательской функции, вычисляющей F в N-vector X. |
| `n` | `int` | [in] Размерность пространства. |
| `center` | `double_array_parameter` | [in] Центр шара. |
| `r` | `double` | [in] Радиус шара. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_f3_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_f3_nd`](../math.lm2#L6395):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_f3_nd(input_func input_n input_center input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:171 (ball_f3_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-171)

Источник: [lmx_stroud.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L10) · [stroud_rule.c:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L215) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L210) · [stroud_rule.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L213) · [stroud_rule.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L217)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0d3dd27267a1c095"></a>
## `lmx_stroud_ball_monomial_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `p` | `int_array_parameter` | [in] Степени X(1) … X(N) в monomial. Степени должны быть неотрицательными. |
| `r` | `double` | [in] Радиус шара. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_monomial_nd ( int n , int p [ ] , double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_monomial_nd`](../math.lm2#L7090):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_monomial_nd(input_n input_p input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:316 (ball_monomial_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-316)

Источник: [lmx_stroud.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L12) · [stroud_rule.c:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L349) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L351) · [stroud_rule.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L354)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fa293bef8e8da13c"></a>
## `lmx_stroud_ball_unit_07_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_ball_unit_07_3d_func_callback` | [in] Имя пользовательской функции, вычисляющей F(X,Y,Z). |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_unit_07_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_unit_07_3d`](../math.lm2#L5434):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_07_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:378 (ball_unit_07_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-378)

Источник: [lmx_stroud.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L13) · [stroud_rule.c:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L416) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3b973aabd259539f"></a>
## `lmx_stroud_ball_unit_14_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_ball_unit_14_3d_func_callback` | [in] Имя пользовательской функции, вычисляющей F(X,Y,Z). |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_unit_14_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_unit_14_3d`](../math.lm2#L5455):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_14_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:498 (ball_unit_14_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-498)

Источник: [lmx_stroud.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L14) · [stroud_rule.c:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L536) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9504484a69cb4842"></a>
## `lmx_stroud_ball_unit_15_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_ball_unit_15_3d_func_callback` | [in] Имя пользовательской функции, вычисляющей F(X,Y,Z). |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_unit_15_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_unit_15_3d`](../math.lm2#L5476):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_15_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:638 (ball_unit_15_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-638)

Источник: [lmx_stroud.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L15) · [stroud_rule.c:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L676) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ecd70706460ff447"></a>
## `lmx_stroud_ball_unit_f1_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя пользовательской функции, вычисляющей F в N-vector X. |
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_unit_f1_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_unit_f1_nd`](../math.lm2#L6282):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_f1_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:746 (ball_unit_f1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-746)

Источник: [lmx_stroud.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L16) · [stroud_rule.c:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L784) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L787)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a6fb7da4f2653517"></a>
## `lmx_stroud_ball_unit_f3_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя пользовательской функции, вычисляющей F в N-vector X. |
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_unit_f3_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_unit_f3_nd`](../math.lm2#L6289):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_f3_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:896 (ball_unit_f3_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-896)

Источник: [lmx_stroud.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L17) · [stroud_rule.c:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L934) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L937)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2b4c9c5c84be171a"></a>
## `lmx_stroud_ball_unit_volume_3d`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_unit_volume_3d ( void )
```

**Нативный результат:** `double`.

**Пример LMX:**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 4.1887902047863905. Пример не запускался (NOT_RUN).

**Форма вызова [`lmx_stroud_ball_unit_volume_3d`](../math.lm2#L8137):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [stroud_rule.c:1026 (ball_unit_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1026)

Источник: [lmx_stroud.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_50f15f82b50d24fb"></a>
## `lmx_stroud_ball_unit_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_unit_volume_nd ( int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_unit_volume_nd`](../math.lm2#L5297):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_nd(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1064 (ball_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1064)

Источник: [lmx_stroud.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L19) · [stroud_rule.c:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1101) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cf2e9df10c3e64ab"></a>
## `lmx_stroud_ball_volume_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус шара. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_volume_3d ( double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_volume_3d`](../math.lm2#L4792):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_volume_3d(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1136 (ball_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1136)

Источник: [lmx_stroud.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L20) · [stroud_rule.c:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1162) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_72f369207abfc050"></a>
## `lmx_stroud_ball_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `r` | `double` | [in] Радиус шара. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ball_volume_nd ( int n , double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ball_volume_nd`](../math.lm2#L6544):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ball_volume_nd(input_n input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1178 (ball_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1178)

Источник: [lmx_stroud.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L21) · [stroud_rule.c:1215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1215) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1217)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d30265383ff5ca27"></a>
## `lmx_stroud_c1_geg_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alpha` | `double` | [in] Степень (1-X^2). - 1.0 < ALPHA. |
| `expon` | `int` | [in] Степень. 0 <= EXPON. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_c1_geg_monomial_integral ( double alpha , int expon )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_c1_geg_monomial_integral`](../math.lm2#L6247):**

```lm2
math\integrate\stroud_rule\lmx_stroud_c1_geg_monomial_integral(input_alpha input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1232 (c1_geg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1232)

Источник: [lmx_stroud.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L22) · [stroud_rule.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1264) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1267)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1bdab8dbd676df1f"></a>
## `lmx_stroud_c1_jac_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alpha` | `double` | [in] Степень (1-X) в weight factor. |
| `beta` | `double` | [in] Степень (1+X) в weight factor. |
| `expon` | `int` | [in] показатель. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_c1_jac_monomial_integral ( double alpha , double beta , int expon )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_c1_jac_monomial_integral`](../math.lm2#L6235):**

```lm2
math\integrate\stroud_rule\lmx_stroud_c1_jac_monomial_integral(input_alpha input_beta input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1313 (c1_jac_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1313)

Источник: [lmx_stroud.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L23) · [stroud_rule.c:1339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1339) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1341) · [stroud_rule.c:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1343)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cf09a54c2f25b567"></a>
## `lmx_stroud_c1_leg_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `expon` | `int` | [in] Степень. 0 <= EXPON. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_c1_leg_monomial_integral ( int expon )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_c1_leg_monomial_integral`](../math.lm2#L5101):**

```lm2
math\integrate\stroud_rule\lmx_stroud_c1_leg_monomial_integral(input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1395 (c1_leg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1395)

Источник: [lmx_stroud.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L24) · [stroud_rule.c:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1425) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2d12d70a31307ab8"></a>
## `lmx_stroud_circle_annulus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_circle_annulus_func_callback` | [in] Имя предоставленной пользователем функции двух переменных для интегрирования. |
| `center` | `double_array_2_parameter` | [in] Центр круга. |
| `radius1` | `double` | [in] Радиусы окружностей. (Аргумент 1 исходной группы `radius1, radius2`.) |
| `radius2` | `double` | [in] Радиусы окружностей. (Аргумент 2 исходной группы `radius1, radius2`.) |
| `nr` | `int` | [in] Order rule. Это число различных используемых радиусов. Число углов равно 4*NR, что даёт всего 4*NR*NR точек. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_annulus ( double func ( double x , double y ) , double center [ 2 ] , double radius1 , double radius2 , int nr )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_annulus`](../math.lm2#L7544):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus(input_func input_center input_radius1 input_radius2 input_nr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1455 (circle_annulus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1455)

Источник: [lmx_stroud.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L25) · [stroud_rule.c:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1492) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1489) · [stroud_rule.c:1496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1496) · [stroud_rule.c:1494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1494)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c2f66fb8690d7d00"></a>
## `lmx_stroud_circle_annulus_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `radius1` | `double` | [in] Радиусы окружностей. (Аргумент 1 исходной группы `radius1, radius2`.) |
| `radius2` | `double` | [in] Радиусы окружностей. (Аргумент 2 исходной группы `radius1, radius2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_annulus_area_2d ( double radius1 , double radius2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_annulus_area_2d`](../math.lm2#L4921):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus_area_2d(input_radius1 input_radius2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1575 (circle_annulus_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1575)

Источник: [lmx_stroud.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L27) · [stroud_rule.c:1601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1601) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f97c252d46251905"></a>
## `lmx_stroud_circle_annulus_sector`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_circle_annulus_sector_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `center` | `double_array_2_parameter` | [in] Центр круга. |
| `radius1` | `double` | [in] Радиусы окружностей. (Аргумент 1 исходной группы `radius1, radius2`.) |
| `radius2` | `double` | [in] Радиусы окружностей. (Аргумент 2 исходной группы `radius1, radius2`.) |
| `theta1` | `double` | [in] Углы, определяющие сектор. Сектор отсчитывается от THETA1 до THETA2. (Аргумент 1 исходной группы `theta1, theta2`.) |
| `theta2` | `double` | [in] Углы, определяющие сектор. Сектор отсчитывается от THETA1 до THETA2. (Аргумент 2 исходной группы `theta1, theta2`.) |
| `nr` | `int` | [in] Order rule. Это число различных используемых радиусов. Число углов равно 4*NR, что даёт всего 4*NR*NR точек. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_annulus_sector ( double func ( double x , double y ) , double center [ 2 ] , double radius1 , double radius2 , double theta1 , double theta2 , int nr )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_annulus_sector`](../math.lm2#L7569):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector(input_func input_center input_radius1 input_radius2 input_theta1 input_theta2 input_nr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1617 (circle_annulus_sector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1617)

Источник: [lmx_stroud.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L28) · [stroud_rule.c:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1656) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1653) · [stroud_rule.c:1663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1663) · [stroud_rule.c:1658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1658) · [stroud_rule.c:1660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1660)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_38cf4392d684cba6"></a>
## `lmx_stroud_circle_annulus_sector_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `radius1` | `double` | [in] Радиусы окружностей. (Аргумент 1 исходной группы `radius1, radius2`.) |
| `radius2` | `double` | [in] Радиусы окружностей. (Аргумент 2 исходной группы `radius1, radius2`.) |
| `theta1` | `double` | [in] Углы лучей. Обычно (THETA2-THETA1) находится между 0 и 2*PI. (Аргумент 1 исходной группы `theta1, theta2`.) |
| `theta2` | `double` | [in] Углы лучей. Обычно (THETA2-THETA1) находится между 0 и 2*PI. (Аргумент 2 исходной группы `theta1, theta2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_annulus_sector_area_2d ( double radius1 , double radius2 , double theta1 , double theta2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_annulus_sector_area_2d`](../math.lm2#L4938):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector_area_2d(input_radius1 input_radius2 input_theta1 input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1750 (circle_annulus_sector_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1750)

Источник: [lmx_stroud.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L31) · [stroud_rule.c:1778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1778) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1780)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a3dc068ea23ecc18"></a>
## `lmx_stroud_circle_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус круга. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_area_2d ( double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_area_2d`](../math.lm2#L4797):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_area_2d(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1798 (circle_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1798)

Источник: [lmx_stroud.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L33) · [stroud_rule.c:1824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1824) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_44d81b678a05c09b"></a>
## `lmx_stroud_circle_cap_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус круга. |
| `h` | `double` | [in] "height" кругового сегмента. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_cap_area_2d ( double r , double h )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_cap_area_2d`](../math.lm2#L4949):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_cap_area_2d(input_r input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1840 (circle_cap_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1840)

Источник: [lmx_stroud.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L34) · [stroud_rule.c:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1873) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1871)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_22716804c9d869b6"></a>
## `lmx_stroud_circle_cum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_circle_cum_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `center` | `double_array_2_parameter` | [in] Координаты центра круга. |
| `radius` | `double` | [in] Радиус круга. |
| `order` | `int` | [in] Число используемых точек. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_cum ( double func ( double x , double y ) , double center [ 2 ] , double radius , int order )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_cum`](../math.lm2#L7585):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_cum(input_func input_center input_radius input_order)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1907 (circle_cum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1907)

Источник: [lmx_stroud.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L35) · [stroud_rule.c:1950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1950) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:1947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1947) · [stroud_rule.c:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1955) · [stroud_rule.c:1953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1953)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f2a82be6f69e6472"></a>
## `lmx_stroud_circle_rt_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Требуемый rule. |
| `nr` | `int` | [in] Число абсцисс R. |
| `nt` | `int` | [in] Число абсцисс Theta. |
| `nc` | `int` | [in] Число центральных абсцисс (0 или 1 ). |
| `ra` | `double_array_parameter` | [out] Абсциссы и веса R. (Аргумент 1 исходной группы `ra, rw`.) |
| `rw` | `double_array_parameter` | [out] Абсциссы и веса R. (Аргумент 2 исходной группы `ra, rw`.) |
| `ta` | `double_array_parameter` | [out] Абсциссы и веса THETA. (Аргумент 1 исходной группы `ta, tw`.) |
| `tw` | `double_array_parameter` | [out] Абсциссы и веса THETA. (Аргумент 2 исходной группы `ta, tw`.) |
| `cw` | `@double` | Получает квадратурный вес центральной точки круга. † |

```c
void lmx_stroud_circle_rt_set ( int rule , int nr , int nt , int nc , double ra [ ] , double rw [ ] , double ta [ ] , double tw [ ] , double * cw )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_circle_rt_set`](../math.lm2#L7509):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_rt_set(input_rule input_nr input_nt input_nc input_ra input_rw input_ta input_tw input_cw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:1990 (circle_rt_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1990)

Источник: [lmx_stroud.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L37) · [stroud_rule.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2066) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2062) · [stroud_rule.c:2064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2064) · [stroud_rule.c:2070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2070) · [stroud_rule.c:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2060) · [stroud_rule.c:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2072)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2f7d3d83a39965f4"></a>
## `lmx_stroud_circle_rt_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Требуемый rule. |
| `nr` | `@int` | [out] Число абсцисс R. |
| `nt` | `@int` | [out] Число абсцисс Theta. |
| `nc` | `@int` | [out] Число центральных абсцисс (0 или 1). |

```c
void lmx_stroud_circle_rt_size ( int rule , int * nr , int * nt , int * nc )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_circle_rt_size`](../math.lm2#L7524):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_rt_size(input_rule input_nr input_nt input_nc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:2265 (circle_rt_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2265)

Источник: [lmx_stroud.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L39) · [stroud_rule.c:2342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2342) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2338) · [stroud_rule.c:2340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2340) · [stroud_rule.c:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2334)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe4463ccaba2852f"></a>
## `lmx_stroud_circle_rt_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_circle_rt_sum_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `center` | `double_array_2_parameter` | [in] Центр круга. |
| `radius` | `double` | [in] Радиус круга. |
| `nr` | `int` | [in] Число абсцисс R. |
| `ra` | `double_array_parameter` | [in] Абсциссы и веса R. (Аргумент 1 исходной группы `ra, rw`.) |
| `rw` | `double_array_parameter` | [in] Абсциссы и веса R. (Аргумент 2 исходной группы `ra, rw`.) |
| `nt` | `int` | [in] Число абсцисс Theta. |
| `ta` | `double_array_parameter` | [in] Абсциссы и веса THETA. (Аргумент 1 исходной группы `ta, tw`.) |
| `tw` | `double_array_parameter` | [in] Абсциссы и веса THETA. (Аргумент 2 исходной группы `ta, tw`.) |
| `zw` | `double` | [in] Вес для центра. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_rt_sum ( double func ( double x , double y ) , double center [ 2 ] , double radius , int nr , double ra [ ] , double rw [ ] , int nt , double ta [ ] , double tw [ ] , double zw )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_rt_sum`](../math.lm2#L7613):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_rt_sum(input_func input_center input_radius input_nr input_ra input_rw input_nt input_ta input_tw input_zw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:2411 (circle_rt_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2411)

Источник: [lmx_stroud.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L40) · [stroud_rule.c:2451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2451) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2448) · [stroud_rule.c:2455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2455) · [stroud_rule.c:2459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2459) · [stroud_rule.c:2457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2457) · [stroud_rule.c:2453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2453) · [stroud_rule.c:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2461) · [stroud_rule.c:2463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2463)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_23aced4951d3a3e5"></a>
## `lmx_stroud_circle_sector`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_circle_sector_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `center` | `double_array_2_parameter` | [in] Центр круга. |
| `radius` | `double` | [in] Радиус круга. |
| `theta1` | `double` | [in] Углы, определяющие сектор. Сектор отсчитывается от THETA1 до THETA2. (Аргумент 1 исходной группы `theta1, theta2`.) |
| `theta2` | `double` | [in] Углы, определяющие сектор. Сектор отсчитывается от THETA1 до THETA2. (Аргумент 2 исходной группы `theta1, theta2`.) |
| `nr` | `int` | [in] Число радиальных значений для приближения интеграла. NR должен быть не меньше 1. Большие значения повышают точность интегрирования ценой большего числа вычислений функции. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_sector ( double func ( double x , double y ) , double center [ 2 ] , double radius , double theta1 , double theta2 , int nr )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_sector`](../math.lm2#L7636):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_sector(input_func input_center input_radius input_theta1 input_theta2 input_nr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:2507 (circle_sector)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2507)

Источник: [lmx_stroud.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L43) · [stroud_rule.c:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2538) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2535) · [stroud_rule.c:2545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2545) · [stroud_rule.c:2540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2540) · [stroud_rule.c:2542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2542)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dc2bf4584b255c2b"></a>
## `lmx_stroud_circle_sector_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус круга. |
| `theta1` | `double` | [in] Углы лучей, ограничивающих сектор. (Аргумент 1 исходной группы `theta1, theta2`.) |
| `theta2` | `double` | [in] Углы лучей, ограничивающих сектор. (Аргумент 2 исходной группы `theta1, theta2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_sector_area_2d ( double r , double theta1 , double theta2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_sector_area_2d`](../math.lm2#L4892):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_sector_area_2d(input_r input_theta1 input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:2632 (circle_sector_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2632)

Источник: [lmx_stroud.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L45) · [stroud_rule.c:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2659) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2661)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c5434ef19de85a68"></a>
## `lmx_stroud_circle_triangle_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус круга. |
| `theta1` | `double` | [in] Углы лучей, ограничивающих дугу. (Аргумент 1 исходной группы `theta1, theta2`.) |
| `theta2` | `double` | [in] Углы лучей, ограничивающих дугу. (Аргумент 2 исходной группы `theta1, theta2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_triangle_area_2d ( double r , double theta1 , double theta2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_triangle_area_2d`](../math.lm2#L4901):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_triangle_area_2d(input_r input_theta1 input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:2677 (circle_triangle_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2677)

Источник: [lmx_stroud.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L46) · [stroud_rule.c:2708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2708) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2710)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_609bf4e9a98107e9"></a>
## `lmx_stroud_circle_xy_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Выбираемая квадратурная формула: 1 — 1 узел, степень 1; 2 — 4 узла, степень 3, Stroud S2:3-1; 3 — 4 узла, степень 3, Lether #1; 4 — 4 узла, степень 3, Stroud S2:3-2; 5 — 5 узлов, степень 3; 6 — 7 узлов, степень 5; 7 — 9 узлов, степень 5; 8 — 9 узлов, степень 5, Lether #2; 9 — 12 узлов, степень 7; 10 — 16 узлов, степень 7, Lether #3; 11 — 21 узел, степень 9, Stroud S2:9-3; 12 — 25 узлов, степень 9, Lether #4 после исправления ошибки; 13 — 64 узла, степень 15, произведение формул Гаусса. |
| `order` | `int` | [in] Order требуемого rule. |
| `xtab` | `double_array_parameter` | [out] Абсциссы rule. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [out] Абсциссы rule. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [out] ORDER весов rule. |

```c
void lmx_stroud_circle_xy_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_circle_xy_set`](../math.lm2#L7310):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_xy_set(input_rule input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:2727 (circle_xy_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2727)

Источник: [lmx_stroud.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L47) · [stroud_rule.c:2788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2788) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:2773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2773) · [stroud_rule.c:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2795) · [stroud_rule.c:2792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2792)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b2cf54c765dbd05c"></a>
## `lmx_stroud_circle_xy_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Выбираемая квадратурная формула: 1 — 1 узел, степень 1; 2 — 4 узла, степень 3, Stroud S2:3-1; 3 — 4 узла, степень 3, Lether #1; 4 — 4 узла, степень 3, Stroud S2:3-2; 5 — 5 узлов, степень 3; 6 — 7 узлов, степень 5; 7 — 9 узлов, степень 5; 8 — 9 узлов, степень 5, Lether #2; 9 — 12 узлов, степень 7; 10 — 16 узлов, степень 7, Lether #3; 11 — 21 узел, степень 9, Stroud S2:9-3; 12 — 25 узлов, степень 9, Lether #4 после исправления ошибки; 13 — 64 узла, степень 15, произведение формул Гаусса. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_circle_xy_size ( int rule )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_circle_xy_size`](../math.lm2#L5371):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_xy_size(input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:3341 (circle_xy_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3341)

Источник: [lmx_stroud.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L49) · [stroud_rule.c:3386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3386) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1b6cf91ad3eba4fc"></a>
## `lmx_stroud_circle_xy_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_circle_xy_sum_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `center` | `double_array_2_parameter` | [in] Координаты центра круга. |
| `r` | `double` | [in] Радиус круга. |
| `order` | `int` | [in] Order rule. Предполагается, что rule определён на единичном круге. |
| `xtab` | `double_array_parameter` | [in] Координаты XY абсцисс quadrature rule для единичного круга. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [in] Координаты XY абсцисс quadrature rule для единичного круга. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [in] Веса rule. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_circle_xy_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_circle_xy_sum`](../math.lm2#L7660):**

```lm2
math\integrate\stroud_rule\lmx_stroud_circle_xy_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:3473 (circle_xy_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3473)

Источник: [lmx_stroud.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L50) · [stroud_rule.c:3503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3503) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3500) · [stroud_rule.c:3508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3508) · [stroud_rule.c:3506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3506) · [stroud_rule.c:3514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3514) · [stroud_rule.c:3511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3511)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_e69f21b031d76d1d"></a>
## `lmx_stroud_cn_geg_00_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметр. -1.0 < ALPHA. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_geg_00_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_geg_00_1`](../math.lm2#L6948):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1(input_n input_alpha input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:3543 (cn_geg_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3543)

Источник: [lmx_stroud.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L52) · [stroud_rule.c:3579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3579) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3577) · [stroud_rule.c:3582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3582) · [stroud_rule.c:3588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3588) · [stroud_rule.c:3586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3586)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_14b5bd5cc7148e3e"></a>
## `lmx_stroud_cn_geg_00_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметр. -1.0 < ALPHA. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_geg_00_1_size ( int n , double alpha )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_geg_00_1_size`](../math.lm2#L6497):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1_size(input_n input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:3620 (cn_geg_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3620)

Источник: [lmx_stroud.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L53) · [stroud_rule.c:3656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3656) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3654)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_792c48473feaf000"></a>
## `lmx_stroud_cn_geg_01_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметр. -1.0 < ALPHA. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_geg_01_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_geg_01_1`](../math.lm2#L6957):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1(input_n input_alpha input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:3680 (cn_geg_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3680)

Источник: [lmx_stroud.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L54) · [stroud_rule.c:3716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3716) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3714) · [stroud_rule.c:3719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3719) · [stroud_rule.c:3725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3725) · [stroud_rule.c:3723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3723)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f26c435625cf9050"></a>
## `lmx_stroud_cn_geg_01_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметр. -1.0 < ALPHA. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_geg_01_1_size ( int n , double alpha )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_geg_01_1_size`](../math.lm2#L6503):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1_size(input_n input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:3767 (cn_geg_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3767)

Источник: [lmx_stroud.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L55) · [stroud_rule.c:3803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3803) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3801)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_71c7da98339021d0"></a>
## `lmx_stroud_cn_geg_02_xiu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметр. -1.0 < ALPHA. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_geg_02_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_geg_02_xiu`](../math.lm2#L6966):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu(input_n input_alpha input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:3827 (cn_geg_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3827)

Источник: [lmx_stroud.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L56) · [stroud_rule.c:3872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3872) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3870) · [stroud_rule.c:3875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3875) · [stroud_rule.c:3881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3881) · [stroud_rule.c:3879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3879)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6098b458c3e91061"></a>
## `lmx_stroud_cn_geg_02_xiu_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметр. -1.0 < ALPHA. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_geg_02_xiu_size ( int n , double alpha )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_geg_02_xiu_size`](../math.lm2#L6509):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu_size(input_n input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:3948 (cn_geg_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3948)

Источник: [lmx_stroud.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L57) · [stroud_rule.c:3993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3993) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:3991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3991)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f96b3e082d5727d6"></a>
## `lmx_stroud_cn_geg_03_xiu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметр. -1.0 < ALPHA. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_geg_03_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_geg_03_xiu`](../math.lm2#L6975):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu(input_n input_alpha input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4017 (cn_geg_03_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4017)

Источник: [lmx_stroud.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L58) · [stroud_rule.c:4062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4062) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4060) · [stroud_rule.c:4065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4065) · [stroud_rule.c:4071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4071) · [stroud_rule.c:4069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4069)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_61c8765f2641491f"></a>
## `lmx_stroud_cn_geg_03_xiu_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметр. -1.0 < ALPHA. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_geg_03_xiu_size ( int n , double alpha )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_geg_03_xiu_size`](../math.lm2#L6515):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu_size(input_n input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4127 (cn_geg_03_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4127)

Источник: [lmx_stroud.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L59) · [stroud_rule.c:4172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4172) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4170)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ea9c2af2fcfcb492"></a>
## `lmx_stroud_cn_geg_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Степень (1-X). -1.0 < ALPHA. |
| `expon` | `int_array_parameter` | [in] Степени. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_cn_geg_monomial_integral ( int n , double alpha , int expon [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_cn_geg_monomial_integral`](../math.lm2#L6918):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_geg_monomial_integral(input_n input_alpha input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4196 (cn_geg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4196)

Источник: [lmx_stroud.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L60) · [stroud_rule.c:4231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4231) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4234) · [stroud_rule.c:4229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4229)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f3b9239df41014be"></a>
## `lmx_stroud_cn_jac_00_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 1 исходной группы `alpha, beta`.) |
| `beta` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 2 исходной группы `alpha, beta`.) |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_jac_00_1 ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_jac_00_1`](../math.lm2#L6882):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1(input_n input_alpha input_beta input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4264 (cn_jac_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4264)

Источник: [lmx_stroud.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L61) · [stroud_rule.c:4301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4301) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4299) · [stroud_rule.c:4304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4304) · [stroud_rule.c:4310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4310) · [stroud_rule.c:4308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4308)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_058f59116bd7ae10"></a>
## `lmx_stroud_cn_jac_00_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 1 исходной группы `alpha, beta`.) |
| `beta` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 2 исходной группы `alpha, beta`.) |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_jac_00_1_size ( int n , double alpha , double beta )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_jac_00_1_size`](../math.lm2#L6764):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1_size(input_n input_alpha input_beta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4350 (cn_jac_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4350)

Источник: [lmx_stroud.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L63) · [stroud_rule.c:4386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4386) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4384)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a1e6f8e1b55e5e1c"></a>
## `lmx_stroud_cn_jac_01_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 1 исходной группы `alpha, beta`.) |
| `beta` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 2 исходной группы `alpha, beta`.) |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_jac_01_1 ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_jac_01_1`](../math.lm2#L6893):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1(input_n input_alpha input_beta input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4418 (cn_jac_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4418)

Источник: [lmx_stroud.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L64) · [stroud_rule.c:4455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4455) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4453) · [stroud_rule.c:4458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4458) · [stroud_rule.c:4464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4464) · [stroud_rule.c:4462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4462)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0440c5b309b2d4ef"></a>
## `lmx_stroud_cn_jac_01_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 1 исходной группы `alpha, beta`.) |
| `beta` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 2 исходной группы `alpha, beta`.) |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_jac_01_1_size ( int n , double alpha , double beta )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_jac_01_1_size`](../math.lm2#L6772):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1_size(input_n input_alpha input_beta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4514 (cn_jac_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4514)

Источник: [lmx_stroud.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L66) · [stroud_rule.c:4550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4550) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4548)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_e68e2b611bd16758"></a>
## `lmx_stroud_cn_jac_02_xiu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 1 исходной группы `alpha, beta`.) |
| `beta` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 2 исходной группы `alpha, beta`.) |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_jac_02_xiu ( int n , double alpha , double beta , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_jac_02_xiu`](../math.lm2#L6904):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu(input_n input_alpha input_beta input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4582 (cn_jac_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4582)

Источник: [lmx_stroud.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L69) · [stroud_rule.c:4628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4628) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4626) · [stroud_rule.c:4631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4631) · [stroud_rule.c:4637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4637) · [stroud_rule.c:4635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4635)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_89f2f4dee6a03815"></a>
## `lmx_stroud_cn_jac_02_xiu_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 1 исходной группы `alpha, beta`.) |
| `beta` | `double` | [in] Параметры. -1.0 < ALPHA, -1.0 < BETA. (Аргумент 2 исходной группы `alpha, beta`.) |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_jac_02_xiu_size ( int n , double alpha , double beta )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_jac_02_xiu_size`](../math.lm2#L6780):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu_size(input_n input_alpha input_beta)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4713 (cn_jac_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4713)

Источник: [lmx_stroud.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L71) · [stroud_rule.c:4758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4758) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4756)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_49f70a3a7bfc106c"></a>
## `lmx_stroud_cn_jac_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Степень (1-X) в weight factor. |
| `beta` | `double` | [in] Степень (1+X) в weight factor. |
| `expon` | `int_array_parameter` | [in] Степени. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_cn_jac_monomial_integral ( int n , double alpha , double beta , int expon [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_cn_jac_monomial_integral`](../math.lm2#L6862):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_jac_monomial_integral(input_n input_alpha input_beta input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4790 (cn_jac_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4790)

Источник: [lmx_stroud.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L67) · [stroud_rule.c:4820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4820) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4822) · [stroud_rule.c:4824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4824) · [stroud_rule.c:4818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4818)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b776effc8a3c2eeb"></a>
## `lmx_stroud_cn_leg_01_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_leg_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_leg_01_1`](../math.lm2#L7123):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4846 (cn_leg_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4846)

Источник: [lmx_stroud.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L72) · [stroud_rule.c:4878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4878) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:4880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4880) · [stroud_rule.c:4886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4886) · [stroud_rule.c:4884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4884)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6bb91a01010280b8"></a>
## `lmx_stroud_cn_leg_01_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_leg_01_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_leg_01_1_size`](../math.lm2#L5152):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4910 (cn_leg_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4910)

Источник: [lmx_stroud.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L73) · [stroud_rule.c:4942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4942) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cbe61848e0d74b3f"></a>
## `lmx_stroud_cn_leg_02_xiu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_leg_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_leg_02_xiu`](../math.lm2#L7131):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:4957 (cn_leg_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4957)

Источник: [lmx_stroud.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L74) · [stroud_rule.c:4998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4998) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5000) · [stroud_rule.c:5006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5006) · [stroud_rule.c:5004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5004)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d4362c8c29e61711"></a>
## `lmx_stroud_cn_leg_02_xiu_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_leg_02_xiu_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_leg_02_xiu_size`](../math.lm2#L5157):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5066 (cn_leg_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5066)

Источник: [lmx_stroud.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L75) · [stroud_rule.c:5107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5107) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0d2b38adde2fa606"></a>
## `lmx_stroud_cn_leg_03_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_leg_03_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_leg_03_1`](../math.lm2#L7139):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5122 (cn_leg_03_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5122)

Источник: [lmx_stroud.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L76) · [stroud_rule.c:5167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5167) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5169) · [stroud_rule.c:5175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5175) · [stroud_rule.c:5173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5173)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9ab55009c97ace03"></a>
## `lmx_stroud_cn_leg_03_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_leg_03_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_leg_03_1_size`](../math.lm2#L5162):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5227 (cn_leg_03_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5227)

Источник: [lmx_stroud.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L77) · [stroud_rule.c:5269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5269) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1cad0adb909f1205"></a>
## `lmx_stroud_cn_leg_03_xiu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_leg_03_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_leg_03_xiu`](../math.lm2#L7147):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5284 (cn_leg_03_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5284)

Источник: [lmx_stroud.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L78) · [stroud_rule.c:5325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5325) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5327) · [stroud_rule.c:5333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5333) · [stroud_rule.c:5331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5331)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f91b7a26995db3a1"></a>
## `lmx_stroud_cn_leg_03_xiu_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_leg_03_xiu_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_leg_03_xiu_size`](../math.lm2#L5167):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5383 (cn_leg_03_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5383)

Источник: [lmx_stroud.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L79) · [stroud_rule.c:5424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5424) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b9557d07e5b3d1a1"></a>
## `lmx_stroud_cn_leg_05_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. N должен быть 4, 5 или 6. |
| `option` | `int` | [in] Используется только при N = 4 или 5. Тогда OPTION должен быть 1 или 2 для выбора из двух вариантов rule. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_leg_05_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_leg_05_1`](../math.lm2#L7439):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1(input_n input_option input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5439 (cn_leg_05_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5439)

Источник: [lmx_stroud.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L80) · [stroud_rule.c:5481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5481) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5488) · [stroud_rule.c:5484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5484) · [stroud_rule.c:5494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5494) · [stroud_rule.c:5492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5492)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_773ea8b4868cba1b"></a>
## `lmx_stroud_cn_leg_05_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_leg_05_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_leg_05_1_size`](../math.lm2#L5172):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5662 (cn_leg_05_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5662)

Источник: [lmx_stroud.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L81) · [stroud_rule.c:5704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5704) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9ef9a454ae21c815"></a>
## `lmx_stroud_cn_leg_05_2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. N должен быть не меньше 2. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_cn_leg_05_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cn_leg_05_2`](../math.lm2#L7155):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5719 (cn_leg_05_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5719)

Источник: [lmx_stroud.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L82) · [stroud_rule.c:5761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5761) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5764) · [stroud_rule.c:5770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5770) · [stroud_rule.c:5768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5768)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4ba8b64fe66829fa"></a>
## `lmx_stroud_cn_leg_05_2_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_cn_leg_05_2_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_cn_leg_05_2_size`](../math.lm2#L5177):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5875 (cn_leg_05_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5875)

Источник: [lmx_stroud.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L83) · [stroud_rule.c:5917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5917) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_47f8576b21f5750a"></a>
## `lmx_stroud_cn_leg_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `expon` | `int_array_parameter` | [in] Степени. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_cn_leg_monomial_integral ( int n , int expon [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_cn_leg_monomial_integral`](../math.lm2#L7025):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cn_leg_monomial_integral(input_n input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5932 (cn_leg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5932)

Источник: [lmx_stroud.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L84) · [stroud_rule.c:5964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5964) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:5962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5962)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fb8d50ab928dedf6"></a>
## `lmx_stroud_cone_unit_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_cone_unit_3d_func_callback` | [in] Имя пользовательской функции, вычисляющей F(X,Y,Z). |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_cone_unit_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_cone_unit_3d`](../math.lm2#L5557):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cone_unit_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:5986 (cone_unit_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5986)

Источник: [lmx_stroud.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L85) · [stroud_rule.c:6030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6030) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_572cf84ee3cf5792"></a>
## `lmx_stroud_cone_volume_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус основания конуса. |
| `h` | `double` | [in] Высота конуса. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_cone_volume_3d ( double r , double h )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_cone_volume_3d`](../math.lm2#L4955):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cone_volume_3d(input_r input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6143 (cone_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6143)

Источник: [lmx_stroud.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L86) · [stroud_rule.c:6167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6167) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6165)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_db7fddc183a5a1aa"></a>
## `lmx_stroud_cube_shell_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем функции. |
| `n` | `int` | [in] Размерность пространства. |
| `r1` | `double` | [in] Внутренний и внешний радиусы cubical shell. Сторона внешнего куба равна 2*R2; сторона отсутствующего внутреннего куба — 2*R1. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Внутренний и внешний радиусы cubical shell. Сторона внешнего куба равна 2*R2; сторона отсутствующего внутреннего куба — 2*R1. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_cube_shell_nd ( double func ( int n , double x [ ] ) , int n , double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_cube_shell_nd`](../math.lm2#L6449):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_shell_nd(input_func input_n input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6183 (cube_shell_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6183)

Источник: [lmx_stroud.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L87) · [stroud_rule.c:6222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6222) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6225) · [stroud_rule.c:6227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6227)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3ad2d3904aa03331"></a>
## `lmx_stroud_cube_shell_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `r1` | `double` | [in] Внутренний и внешний радиусы cubic shell. Сторона внешнего куба равна 2*R2; сторона отсутствующего внутреннего куба — 2*R1. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Внутренний и внешний радиусы cubic shell. Сторона внешнего куба равна 2*R2; сторона отсутствующего внутреннего куба — 2*R1. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_cube_shell_volume_nd ( int n , double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_cube_shell_volume_nd`](../math.lm2#L6795):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_shell_volume_nd(input_n input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6297 (cube_shell_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6297)

Источник: [lmx_stroud.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L89) · [stroud_rule.c:6323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6323) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6325)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c8c34e0e241c1059"></a>
## `lmx_stroud_cube_unit_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_cube_unit_3d_func_callback` | [in] Имя пользовательской routine для вычисления F(X,Y,Z). |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_cube_unit_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_cube_unit_3d`](../math.lm2#L5578):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_unit_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6344 (cube_unit_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6344)

Источник: [lmx_stroud.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L90) · [stroud_rule.c:6386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6386) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_908f661e789c0d11"></a>
## `lmx_stroud_cube_unit_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `qa` | `double_array_parameter` | [out] Два набора оценок интеграла. Entries QB получаются из entries QA с помощью Richardson extrapolation; QB(K) — лучшая оценка интеграла. (Аргумент 1 исходной группы `qa, qb`.) |
| `qb` | `double_array_parameter` | [out] Два набора оценок интеграла. Entries QB получаются из entries QA с помощью Richardson extrapolation; QB(K) — лучшая оценка интеграла. (Аргумент 2 исходной группы `qa, qb`.) |
| `n` | `int` | [in] Размерность куба. |
| `k` | `int` | [in] Наивысший порядок интегрирования и порядок Richardson extrapolation. K не может превышать 10. |

```c
void lmx_stroud_cube_unit_nd ( double func ( int n , double x [ ] ) , double qa [ ] , double qb [ ] , int n , int k )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_cube_unit_nd`](../math.lm2#L6269):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_unit_nd(input_func input_qa input_qb input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6423 (cube_unit_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6423)

Источник: [lmx_stroud.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L91) · [stroud_rule.c:6468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6468) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6473) · [stroud_rule.c:6471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6471) · [stroud_rule.c:6478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6478)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a050f42cffbcd016"></a>
## `lmx_stroud_cube_unit_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_cube_unit_volume_nd ( int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_cube_unit_volume_nd`](../math.lm2#L5302):**

```lm2
math\integrate\stroud_rule\lmx_stroud_cube_unit_volume_nd(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6573 (cube_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6573)

Источник: [lmx_stroud.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L93) · [stroud_rule.c:6599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6599) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b6d5faaaa754c9b1"></a>
## `lmx_stroud_ellipse_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r1` | `double` | [in] Большая и малая полуоси. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Большая и малая полуоси. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ellipse_area_2d ( double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ellipse_area_2d`](../math.lm2#L4828):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipse_area_2d(input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6615 (ellipse_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6615)

Источник: [lmx_stroud.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L94) · [stroud_rule.c:6641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6641) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1d7a5a3499cf6da3"></a>
## `lmx_stroud_ellipse_circumference_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r1` | `double` | [in] Большая и малая полуоси. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Большая и малая полуоси. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ellipse_circumference_2d ( double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ellipse_circumference_2d`](../math.lm2#L4834):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipse_circumference_2d(input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6657 (ellipse_circumference_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6657)

Источник: [lmx_stroud.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L95) · [stroud_rule.c:6707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6707) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98e3616312addd46"></a>
## `lmx_stroud_ellipse_eccentricity_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r1` | `double` | [in] Большая и малая полуоси. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Большая и малая полуоси. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ellipse_eccentricity_2d ( double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ellipse_eccentricity_2d`](../math.lm2#L4840):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipse_eccentricity_2d(input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6754 (ellipse_eccentricity_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6754)

Источник: [lmx_stroud.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L96) · [stroud_rule.c:6780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6780) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0f2da83b17aa628c"></a>
## `lmx_stroud_ellipsoid_volume_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r1` | `double` | [in] Полуоси эллипсоида. (Аргумент 1 исходной группы `r1, r2, r3`.) |
| `r2` | `double` | [in] Полуоси эллипсоида. (Аргумент 2 исходной группы `r1, r2, r3`.) |
| `r3` | `double` | [in] Полуоси эллипсоида. (Аргумент 3 исходной группы `r1, r2, r3`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ellipsoid_volume_3d ( double r1 , double r2 , double r3 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ellipsoid_volume_3d`](../math.lm2#L4877):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ellipsoid_volume_3d(input_r1 input_r2 input_r3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6807 (ellipsoid_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6807)

Источник: [lmx_stroud.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L97) · [stroud_rule.c:6840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6840) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_17888aa5a879320f"></a>
## `lmx_stroud_en_r2_01_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_01_1`](../math.lm2#L7163):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_01_1(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6856 (en_r2_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6856)

Источник: [lmx_stroud.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L99) · [stroud_rule.c:6896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6896) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:6898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6898) · [stroud_rule.c:6904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6904) · [stroud_rule.c:6902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6902)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_69e6e1d6ee7836de"></a>
## `lmx_stroud_en_r2_01_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_01_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_01_1_size`](../math.lm2#L5182):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_01_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6925 (en_r2_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6925)

Источник: [lmx_stroud.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L98) · [stroud_rule.c:6959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6959) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c567f3e65d243d98"></a>
## `lmx_stroud_en_r2_02_xiu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_02_xiu`](../math.lm2#L7171):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:6974 (en_r2_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6974)

Источник: [lmx_stroud.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L101) · [stroud_rule.c:7015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7015) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7017) · [stroud_rule.c:7023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7023) · [stroud_rule.c:7021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7021)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_66643105b2f99693"></a>
## `lmx_stroud_en_r2_02_xiu_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_02_xiu_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_02_xiu_size`](../math.lm2#L5187):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:7081 (en_r2_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7081)

Источник: [lmx_stroud.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L100) · [stroud_rule.c:7114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7114) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98a32c2f5121d91a"></a>
## `lmx_stroud_en_r2_03_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_03_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_03_1`](../math.lm2#L7179):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_1(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:7129 (en_r2_03_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7129)

Источник: [lmx_stroud.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L103) · [stroud_rule.c:7169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7169) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7171) · [stroud_rule.c:7177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7177) · [stroud_rule.c:7175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7175)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c64c3f7c9569ad5d"></a>
## `lmx_stroud_en_r2_03_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_03_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_03_1_size`](../math.lm2#L5192):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:7212 (en_r2_03_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7212)

Источник: [lmx_stroud.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L102) · [stroud_rule.c:7246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7246) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_52647cba0eabab94"></a>
## `lmx_stroud_en_r2_03_2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_03_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_03_2`](../math.lm2#L7187):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_2(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:7261 (en_r2_03_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7261)

Источник: [lmx_stroud.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L105) · [stroud_rule.c:7301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7301) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7303) · [stroud_rule.c:7309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7309) · [stroud_rule.c:7307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7307)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3624c52ef1c6345f"></a>
## `lmx_stroud_en_r2_03_2_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_03_2_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_03_2_size`](../math.lm2#L5197):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_2_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:7367 (en_r2_03_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7367)

Источник: [lmx_stroud.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L104) · [stroud_rule.c:7401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7401) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f6f5e2bc311479f6"></a>
## `lmx_stroud_en_r2_03_xiu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_03_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_03_xiu`](../math.lm2#L7195):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:7416 (en_r2_03_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7416)

Источник: [lmx_stroud.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L106) · [stroud_rule.c:7457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7457) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7459) · [stroud_rule.c:7465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7465) · [stroud_rule.c:7463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7463)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_63f3037f3b547b7c"></a>
## `lmx_stroud_en_r2_03_xiu_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_03_xiu_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_03_xiu_size`](../math.lm2#L5202):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:7507 (en_r2_03_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7507)

Источник: [lmx_stroud.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L107) · [stroud_rule.c:7548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7548) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8ccec4fb63a43774"></a>
## `lmx_stroud_en_r2_05_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. 2 <= N <= 7. |
| `option` | `int` | [in] Выбирает option 1 или 2. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_05_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_05_1`](../math.lm2#L7448):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_1(input_n input_option input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:7563 (en_r2_05_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7563)

Источник: [lmx_stroud.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L109) · [stroud_rule.c:7614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7614) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7619) · [stroud_rule.c:7617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7617) · [stroud_rule.c:7625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7625) · [stroud_rule.c:7623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7623)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_638308d5b8f5843a"></a>
## `lmx_stroud_en_r2_05_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_05_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_05_1_size`](../math.lm2#L5207):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:7842 (en_r2_05_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7842)

Источник: [lmx_stroud.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L108) · [stroud_rule.c:7876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7876) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_148bc8672ed345c8"></a>
## `lmx_stroud_en_r2_05_2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_05_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_05_2`](../math.lm2#L7203):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_2(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:7891 (en_r2_05_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7891)

Источник: [lmx_stroud.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L111) · [stroud_rule.c:7931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7931) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:7933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7933) · [stroud_rule.c:7939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7939) · [stroud_rule.c:7937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7937)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8c8d0718769b0286"></a>
## `lmx_stroud_en_r2_05_2_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_05_2_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_05_2_size`](../math.lm2#L5212):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_2_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:8012 (en_r2_05_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8012)

Источник: [lmx_stroud.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L110) · [stroud_rule.c:8046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8046) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_24535b1adbda406e"></a>
## `lmx_stroud_en_r2_05_3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. 3 <= N. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_05_3 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_05_3`](../math.lm2#L7211):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_3(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:8061 (en_r2_05_3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8061)

Источник: [lmx_stroud.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L113) · [stroud_rule.c:8103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8103) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8106) · [stroud_rule.c:8112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8112) · [stroud_rule.c:8110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8110)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7af75b64601b26aa"></a>
## `lmx_stroud_en_r2_05_3_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_05_3_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_05_3_size`](../math.lm2#L5217):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_3_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:8194 (en_r2_05_3_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8194)

Источник: [lmx_stroud.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L112) · [stroud_rule.c:8228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8228) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8afeefe2beb54ab2"></a>
## `lmx_stroud_en_r2_05_4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_05_4 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_05_4`](../math.lm2#L7219):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_4(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:8243 (en_r2_05_4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8243)

Источник: [lmx_stroud.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L115) · [stroud_rule.c:8283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8283) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8285) · [stroud_rule.c:8291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8291) · [stroud_rule.c:8289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8289)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9c9b47f9bce50b38"></a>
## `lmx_stroud_en_r2_05_4_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_05_4_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_05_4_size`](../math.lm2#L5222):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_4_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:8364 (en_r2_05_4_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8364)

Источник: [lmx_stroud.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L114) · [stroud_rule.c:8398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8398) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6d92c734d6d36a58"></a>
## `lmx_stroud_en_r2_05_5`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_05_5 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_05_5`](../math.lm2#L7227):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_5(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:8413 (en_r2_05_5)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8413)

Источник: [lmx_stroud.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L117) · [stroud_rule.c:8456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8456) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8458) · [stroud_rule.c:8464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8464) · [stroud_rule.c:8462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8462)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_711539856ebe7055"></a>
## `lmx_stroud_en_r2_05_5_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_05_5_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_05_5_size`](../math.lm2#L5227):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_5_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:8561 (en_r2_05_5_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8561)

Источник: [lmx_stroud.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L116) · [stroud_rule.c:8595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8595) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4771dc46dacec44a"></a>
## `lmx_stroud_en_r2_05_6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. 5 <= N. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_05_6 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_05_6`](../math.lm2#L7235):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_6(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:8610 (en_r2_05_6)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8610)

Источник: [lmx_stroud.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L119) · [stroud_rule.c:8652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8652) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8655) · [stroud_rule.c:8661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8661) · [stroud_rule.c:8659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8659)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_5e6799fe509d509b"></a>
## `lmx_stroud_en_r2_05_6_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_05_6_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_05_6_size`](../math.lm2#L5232):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_05_6_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:8778 (en_r2_05_6_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8778)

Источник: [lmx_stroud.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L118) · [stroud_rule.c:8812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8812) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_906238075cd2e91c"></a>
## `lmx_stroud_en_r2_07_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. N = 3, 4, 6 или 7. |
| `option` | `int` | [in] Выбирает option 1 или 2 для rule. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_07_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_07_1`](../math.lm2#L7457):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_1(input_n input_option input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:8827 (en_r2_07_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8827)

Источник: [lmx_stroud.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L121) · [stroud_rule.c:8873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8873) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:8878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8878) · [stroud_rule.c:8876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8876) · [stroud_rule.c:8884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8884) · [stroud_rule.c:8882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8882)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f44cedbb0e53b6aa"></a>
## `lmx_stroud_en_r2_07_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_07_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_07_1_size`](../math.lm2#L5237):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:9044 (en_r2_07_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9044)

Источник: [lmx_stroud.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L120) · [stroud_rule.c:9078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9078) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cc261d05297fb562"></a>
## `lmx_stroud_en_r2_07_2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. 3 <= N. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_07_2 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_07_2`](../math.lm2#L7243):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_2(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:9093 (en_r2_07_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9093)

Источник: [lmx_stroud.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L123) · [stroud_rule.c:9144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9144) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:9147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9147) · [stroud_rule.c:9153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9153) · [stroud_rule.c:9151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9151)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8ce2d02c52774653"></a>
## `lmx_stroud_en_r2_07_2_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_07_2_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_07_2_size`](../math.lm2#L5242):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_2_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:9320 (en_r2_07_2_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9320)

Источник: [lmx_stroud.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L122) · [stroud_rule.c:9354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9354) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c3ed75496d716a88"></a>
## `lmx_stroud_en_r2_07_3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. 3 <= N <= 6. |
| `option` | `int` | [in] Выбирает option 1 или 2 для rule. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_07_3 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_07_3`](../math.lm2#L7466):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_3(input_n input_option input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:9369 (en_r2_07_3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9369)

Источник: [lmx_stroud.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L125) · [stroud_rule.c:9430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9430) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:9435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9435) · [stroud_rule.c:9433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9433) · [stroud_rule.c:9441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9441) · [stroud_rule.c:9439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9439)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4a28ab7452a942d8"></a>
## `lmx_stroud_en_r2_07_3_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_07_3_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_07_3_size`](../math.lm2#L5247):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_07_3_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:9700 (en_r2_07_3_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9700)

Источник: [lmx_stroud.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L124) · [stroud_rule.c:9734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9734) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_81b97906a7509ec2"></a>
## `lmx_stroud_en_r2_09_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. 3 <= N <= 6. |
| `option` | `int` | [in] Выбирает option 1 или 2 для rule. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_09_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_09_1`](../math.lm2#L7475):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_09_1(input_n input_option input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:9749 (en_r2_09_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9749)

Источник: [lmx_stroud.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L127) · [stroud_rule.c:9802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9802) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:9807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9807) · [stroud_rule.c:9805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9805) · [stroud_rule.c:9813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9813) · [stroud_rule.c:9811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9811)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7af94166149cd83d"></a>
## `lmx_stroud_en_r2_09_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_09_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_09_1_size`](../math.lm2#L5252):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_09_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:10290 (en_r2_09_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-10290)

Источник: [lmx_stroud.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L126) · [stroud_rule.c:10324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10324) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c6701baf8424a524"></a>
## `lmx_stroud_en_r2_11_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. 3 <= N <= 5. |
| `option` | `int` | [in] Выбирает option 1 или 2 для rule. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_en_r2_11_1 ( int n , int option , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_en_r2_11_1`](../math.lm2#L7484):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_11_1(input_n input_option input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:10343 (en_r2_11_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-10343)

Источник: [lmx_stroud.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L129) · [stroud_rule.c:10397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10397) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:10402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10402) · [stroud_rule.c:10400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10400) · [stroud_rule.c:10408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10408) · [stroud_rule.c:10406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10406)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_47247b31203b552f"></a>
## `lmx_stroud_en_r2_11_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_en_r2_11_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_en_r2_11_1_size`](../math.lm2#L5257):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_11_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:11547 (en_r2_11_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11547)

Источник: [lmx_stroud.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L128) · [stroud_rule.c:11582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11582) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a23250b88bb97457"></a>
## `lmx_stroud_en_r2_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `int_array_parameter` | [in] Степени polynomial. 0 <= ALPHA[*]. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_en_r2_monomial_integral ( int n , int alpha [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_en_r2_monomial_integral`](../math.lm2#L7014):**

```lm2
math\integrate\stroud_rule\lmx_stroud_en_r2_monomial_integral(input_n input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:11602 (en_r2_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11602)

Источник: [lmx_stroud.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L130) · [stroud_rule.c:11647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11647) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11645)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_832770604fa2bd8d"></a>
## `lmx_stroud_ep1_glg_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `expon` | `int` | [in] Степень. 0 <= EXPON. |
| `alpha` | `double` | [in] Степень X в weight function. -1.0 < ALPHA. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ep1_glg_monomial_integral ( int expon , double alpha )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ep1_glg_monomial_integral`](../math.lm2#L6486):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ep1_glg_monomial_integral(input_expon input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:11689 (ep1_glg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11689)

Источник: [lmx_stroud.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L131) · [stroud_rule.c:11722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11722) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11719)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_46d810aa43eb3a4b"></a>
## `lmx_stroud_ep1_lag_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `expon` | `int` | [in] Степень. 0 <= EXPON. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_ep1_lag_monomial_integral ( int expon )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_ep1_lag_monomial_integral`](../math.lm2#L5106):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ep1_lag_monomial_integral(input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:11741 (ep1_lag_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11741)

Источник: [lmx_stroud.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L132) · [stroud_rule.c:11771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11771) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d687654142b67731"></a>
## `lmx_stroud_epn_glg_00_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Степень X в weight function. -1.0 < ALPHA. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_epn_glg_00_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_epn_glg_00_1`](../math.lm2#L6984):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1(input_n input_alpha input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:11787 (epn_glg_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11787)

Источник: [lmx_stroud.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L133) · [stroud_rule.c:11822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11822) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11820) · [stroud_rule.c:11825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11825) · [stroud_rule.c:11831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11831) · [stroud_rule.c:11829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11829)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_04676ed7c50d81b5"></a>
## `lmx_stroud_epn_glg_00_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Степень X в weight function. -1.0 < ALPHA. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_epn_glg_00_1_size ( int n , double alpha )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_epn_glg_00_1_size`](../math.lm2#L6521):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1_size(input_n input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:11868 (epn_glg_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11868)

Источник: [lmx_stroud.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L134) · [stroud_rule.c:11903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11903) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11901)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c2c387d25b1e8a37"></a>
## `lmx_stroud_epn_glg_01_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Степень X в weight function. -1.0 < ALPHA. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_epn_glg_01_1 ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_epn_glg_01_1`](../math.lm2#L6993):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1(input_n input_alpha input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:11927 (epn_glg_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11927)

Источник: [lmx_stroud.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L135) · [stroud_rule.c:11962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11962) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:11960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11960) · [stroud_rule.c:11965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11965) · [stroud_rule.c:11971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11971) · [stroud_rule.c:11969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11969)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d491621c48e71016"></a>
## `lmx_stroud_epn_glg_01_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Степень X в weight function. -1.0 < ALPHA. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_epn_glg_01_1_size ( int n , double alpha )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_epn_glg_01_1_size`](../math.lm2#L6527):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1_size(input_n input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12013 (epn_glg_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12013)

Источник: [lmx_stroud.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L136) · [stroud_rule.c:12048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12048) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12046)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9ac5c1040a023ff1"></a>
## `lmx_stroud_epn_glg_02_xiu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Степень X в weight function. -1.0 < ALPHA. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_epn_glg_02_xiu ( int n , double alpha , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_epn_glg_02_xiu`](../math.lm2#L7002):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu(input_n input_alpha input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12072 (epn_glg_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12072)

Источник: [lmx_stroud.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L137) · [stroud_rule.c:12116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12116) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12114) · [stroud_rule.c:12119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12119) · [stroud_rule.c:12125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12125) · [stroud_rule.c:12123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12123)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6179eacb9bf67af0"></a>
## `lmx_stroud_epn_glg_02_xiu_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `alpha` | `double` | [in] Степень X в weight function. -1.0 < ALPHA. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_epn_glg_02_xiu_size ( int n , double alpha )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_epn_glg_02_xiu_size`](../math.lm2#L6533):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu_size(input_n input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12193 (epn_glg_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12193)

Источник: [lmx_stroud.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L138) · [stroud_rule.c:12237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12237) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12235)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4833be718d34293e"></a>
## `lmx_stroud_epn_glg_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `expon` | `int_array_parameter` | [in] Степени. |
| `alpha` | `double` | [in] Степень X в weight function. -1.0 < ALPHA. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_epn_glg_monomial_integral ( int n , int expon [ ] , double alpha )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_epn_glg_monomial_integral`](../math.lm2#L7077):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_glg_monomial_integral(input_n input_expon input_alpha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12261 (epn_glg_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12261)

Источник: [lmx_stroud.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L139) · [stroud_rule.c:12297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12297) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12295) · [stroud_rule.c:12293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12293)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_50fda1e14f50a70f"></a>
## `lmx_stroud_epn_lag_00_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_epn_lag_00_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_epn_lag_00_1`](../math.lm2#L7251):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12320 (epn_lag_00_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12320)

Источник: [lmx_stroud.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L140) · [stroud_rule.c:12353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12353) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12355) · [stroud_rule.c:12361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12361) · [stroud_rule.c:12359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12359)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0ae0895581218962"></a>
## `lmx_stroud_epn_lag_00_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_epn_lag_00_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_epn_lag_00_1_size`](../math.lm2#L5262):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12390 (epn_lag_00_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12390)

Источник: [lmx_stroud.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L141) · [stroud_rule.c:12423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12423) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c09ff87ac4bdb54f"></a>
## `lmx_stroud_epn_lag_01_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_epn_lag_01_1 ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_epn_lag_01_1`](../math.lm2#L7259):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12438 (epn_lag_01_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12438)

Источник: [lmx_stroud.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L142) · [stroud_rule.c:12471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12471) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12473) · [stroud_rule.c:12479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12479) · [stroud_rule.c:12477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12477)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9e7c38d44f7e35a8"></a>
## `lmx_stroud_epn_lag_01_1_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_epn_lag_01_1_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_epn_lag_01_1_size`](../math.lm2#L5267):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12513 (epn_lag_01_1_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12513)

Источник: [lmx_stroud.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L143) · [stroud_rule.c:12546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12546) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6fe157419b928b12"></a>
## `lmx_stroud_epn_lag_02_xiu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_epn_lag_02_xiu ( int n , int o , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_epn_lag_02_xiu`](../math.lm2#L7267):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu(input_n input_o input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12561 (epn_lag_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12561)

Источник: [lmx_stroud.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L144) · [stroud_rule.c:12603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12603) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12605) · [stroud_rule.c:12611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12611) · [stroud_rule.c:12609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12609)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_78bc9c4a16e01b94"></a>
## `lmx_stroud_epn_lag_02_xiu_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_epn_lag_02_xiu_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_epn_lag_02_xiu_size`](../math.lm2#L5272):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12670 (epn_lag_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12670)

Источник: [lmx_stroud.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L145) · [stroud_rule.c:12712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12712) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dd81d3b068254bfe"></a>
## `lmx_stroud_epn_lag_monomial_integral`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `expon` | `int_array_parameter` | [in] Степени. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_epn_lag_monomial_integral ( int n , int expon [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_epn_lag_monomial_integral`](../math.lm2#L7031):**

```lm2
math\integrate\stroud_rule\lmx_stroud_epn_lag_monomial_integral(input_n input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12727 (epn_lag_monomial_integral)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12727)

Источник: [lmx_stroud.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L146) · [stroud_rule.c:12761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12761) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12759)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0e8382774b43c3a0"></a>
## `lmx_stroud_gw_02_xiu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `o` | `int` | [in] Используемый order. |
| `gamma0` | `double` | [in] Отношение 1 / A0. |
| `delta0` | `double` | [in] Отношение B0 / A0. |
| `c1` | `double` | [in] Коэффициент P(0,X) в определении P(2,X). |
| `volume_1d` | `double` | [in] 1D интеграл V(X). |
| `x` | `double_array_parameter` | [out] Абсциссы. |
| `w` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_gw_02_xiu ( int n , int o , double gamma0 , double delta0 , double c1 , double volume_1d , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_gw_02_xiu`](../math.lm2#L7388):**

```lm2
math\integrate\stroud_rule\lmx_stroud_gw_02_xiu(input_n input_o input_gamma0 input_delta0 input_c1 input_volume_1d input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12783 (gw_02_xiu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12783)

Источник: [lmx_stroud.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L147) · [stroud_rule.c:12942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12942) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:12940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12940) · [stroud_rule.c:12938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12938) · [stroud_rule.c:12934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12934) · [stroud_rule.c:12936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12936) · [stroud_rule.c:12944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12944) · [stroud_rule.c:12950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12950) · [stroud_rule.c:12948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12948)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f4de8928e99cfac6"></a>
## `lmx_stroud_gw_02_xiu_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_gw_02_xiu_size ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_gw_02_xiu_size`](../math.lm2#L5277):**

```lm2
math\integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:12999 (gw_02_xiu_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12999)

Источник: [lmx_stroud.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L149) · [stroud_rule.c:13032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13032) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c76c47c23ddadf36"></a>
## `lmx_stroud_hexagon_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус шестиугольника. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_hexagon_area_2d ( double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_hexagon_area_2d`](../math.lm2#L4802):**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_area_2d(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13047 (hexagon_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13047)

Источник: [lmx_stroud.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L150) · [stroud_rule.c:13075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13075) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1a913caf6954ba3d"></a>
## `lmx_stroud_hexagon_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_hexagon_sum_func_callback` | [in] Имя предоставленной пользователем функции двух переменных для интегрирования. |
| `center` | `double_array_2_parameter` | [in] Центр шестиугольника. |
| `r` | `double` | [in] Радиус шестиугольника. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [in] Веса rule. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_hexagon_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_hexagon_sum`](../math.lm2#L7683):**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13090 (hexagon_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13090)

Источник: [lmx_stroud.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L151) · [stroud_rule.c:13136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13136) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13133) · [stroud_rule.c:13140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13140) · [stroud_rule.c:13138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13138) · [stroud_rule.c:13144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13144) · [stroud_rule.c:13142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13142)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cff0bee98231bf5e"></a>
## `lmx_stroud_hexagon_unit_area_2d`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
double lmx_stroud_hexagon_unit_area_2d ( void )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_hexagon_unit_area_2d`](../math.lm2#L8142):**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_unit_area_2d()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [stroud_rule.c:13173 (hexagon_unit_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13173)

Источник: [lmx_stroud.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_91a9f7639092519d"></a>
## `lmx_stroud_hexagon_unit_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Выбираемая квадратурная формула: 1 — 1 узел, степень 1; 2 — 4 узла, степень 3; 3 — 7 узлов, степень 3; 4 — 7 узлов, степень 5. |
| `order` | `int` | [in] Order требуемого rule. |
| `xtab` | `double_array_parameter` | [out] Абсциссы rule. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [out] Абсциссы rule. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [out] Веса rule. |

```c
void lmx_stroud_hexagon_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_hexagon_unit_set`](../math.lm2#L7320):**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_unit_set(input_rule input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13220 (hexagon_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13220)

Источник: [lmx_stroud.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L154) · [stroud_rule.c:13277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13277) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13271) · [stroud_rule.c:13283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13283) · [stroud_rule.c:13281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13281)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_efe95e54e83b627b"></a>
## `lmx_stroud_hexagon_unit_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Выбираемая квадратурная формула: 1 — 1 узел, степень 1; 2 — 4 узла, степень 3; 3 — 7 узлов, степень 3; 4 — 7 узлов, степень 5. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_hexagon_unit_size ( int rule )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_hexagon_unit_size`](../math.lm2#L5377):**

```lm2
math\integrate\stroud_rule\lmx_stroud_hexagon_unit_size(input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13407 (hexagon_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13407)

Источник: [lmx_stroud.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L156) · [stroud_rule.c:13457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13457) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_55c7d37256505edc"></a>
## `lmx_stroud_i4_factorial`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Аргумент функции factorial. 0 <= N. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_i4_factorial ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_i4_factorial`](../math.lm2#L5282):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_factorial(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13505 (i4_factorial)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13505)

Источник: [lmx_stroud.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L157) · [stroud_rule.c:13531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13531) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_686766daeca40dcd"></a>
## `lmx_stroud_i4_factorial2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Аргумент функции double factorial. Если N меньше 1, I4_FACTORIAL2 возвращается как 1. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_i4_factorial2 ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_i4_factorial2`](../math.lm2#L5288):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_factorial2(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13563 (i4_factorial2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13563)

Источник: [lmx_stroud.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L158) · [stroud_rule.c:13590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13590) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ec4b8edab8b710f0"></a>
## `lmx_stroud_i4_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i1` | `int` | [in] Два сравниваемых integers. (Аргумент 1 исходной группы `i1, i2`.) |
| `i2` | `int` | [in] Два сравниваемых integers. (Аргумент 2 исходной группы `i1, i2`.) |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_i4_max ( int i1 , int i2 )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_i4_max`](../math.lm2#L5117):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_max(input_i1 input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13619 (i4_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13619)

Источник: [lmx_stroud.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L159) · [stroud_rule.c:13641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13641) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6da25bda5604ac78"></a>
## `lmx_stroud_i4_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i1` | `int` | [in] Два сравниваемых integers. (Аргумент 1 исходной группы `i1, i2`.) |
| `i2` | `int` | [in] Два сравниваемых integers. (Аргумент 2 исходной группы `i1, i2`.) |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_i4_min ( int i1 , int i2 )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_i4_min`](../math.lm2#L5123):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_min(input_i1 input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13662 (i4_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13662)

Источник: [lmx_stroud.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L160) · [stroud_rule.c:13684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13684) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_79b18c5f020905a4"></a>
## `lmx_stroud_i4_power`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `int` | [in] Основание и степень. J должен быть неотрицательным. (Аргумент 1 исходной группы `i, j`.) |
| `j` | `int` | [in] Основание и степень. J должен быть неотрицательным. (Аргумент 2 исходной группы `i, j`.) |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_i4_power ( int i , int j )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_i4_power`](../math.lm2#L5143):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4_power(input_i input_j)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13705 (i4_power)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13705)

Источник: [lmx_stroud.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L161) · [stroud_rule.c:13727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13727) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_70de51bb5a33c4ea"></a>
## `lmx_stroud_i4vec_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `int_array_parameter` | [in] Суммируемый vector. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_i4vec_sum ( int n , int a [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_i4vec_sum`](../math.lm2#L7042):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4vec_sum(input_n input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13785 (i4vec_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13785)

Источник: [lmx_stroud.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L162) · [stroud_rule.c:13823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13823) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13821)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dbf365fb3b64ed62"></a>
## `lmx_stroud_i4vec_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `int_array_parameter` | [out] Vector нулей. |

```c
void lmx_stroud_i4vec_zero ( int n , int a [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_i4vec_zero`](../math.lm2#L7052):**

```lm2
math\integrate\stroud_rule\lmx_stroud_i4vec_zero(input_n input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13843 (i4vec_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13843)

Источник: [lmx_stroud.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L163) · [stroud_rule.c:13873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13873) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13869)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_98eb53ce6a889d55"></a>
## `lmx_stroud_ksub_next2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размер set, из которого выбираются subsets. N должен быть положительным. |
| `k` | `int` | [in] Размер нужного subset. K должен быть между 0 и N. |
| `a` | `int_array_parameter` | Упорядоченное подмножество из k индексов от 1 до n, заменяемое на месте следующим подмножеством. † |
| `in` | `@int` | [out] Элемент выходного subset, отсутствовавший во входном set. Каждый новый subset отличается от предыдущего добавлением одного элемента и удалением другого. |
| `iout` | `@int` | [out] Элемент входного subset, отсутствующий в выходном subset. |

```c
void lmx_stroud_ksub_next2 ( int n , int k , int a [ ] , int * in , int * iout )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_ksub_next2`](../math.lm2#L7421):**

```lm2
math\integrate\stroud_rule\lmx_stroud_ksub_next2(input_n input_k input_a input_in input_iout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:13886 (ksub_next2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13886)

Источник: [lmx_stroud.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L164) · [stroud_rule.c:13938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13938) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:13942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13942) · [stroud_rule.c:13927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13927) · [stroud_rule.c:13924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13924)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_437361ec9b788f1a"></a>
## `lmx_stroud_legendre_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `order` | `int` | [in] Order rule. N должен быть от 1 до 33 либо равен 63, 64, 65, 127 или 255. |
| `xtab` | `double_array_parameter` | [out] Абсциссы rule. |
| `weight` | `double_array_parameter` | [out] Веса rule. Веса положительны, симметричны и должны в сумме давать 2. |

```c
void lmx_stroud_legendre_set ( int order , double xtab [ ] , double weight [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_legendre_set`](../math.lm2#L6675):**

```lm2
math\integrate\stroud_rule\lmx_stroud_legendre_set(input_order input_xtab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:14031 (legendre_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-14031)

Источник: [lmx_stroud.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L165) · [stroud_rule.c:14101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L14101) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:14108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L14108) · [stroud_rule.c:14106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L14106)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3b68b120f764242d"></a>
## `lmx_stroud_legendre_set_x1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `order` | `int` | [in] Order rule. ORDER должен быть между 1 и 9. |
| `xtab` | `double_array_parameter` | [out] Абсциссы rule. |
| `weight` | `double_array_parameter` | [out] Веса rule. |

```c
void lmx_stroud_legendre_set_x1 ( int order , double xtab [ ] , double weight [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_legendre_set_x1`](../math.lm2#L6682):**

```lm2
math\integrate\stroud_rule\lmx_stroud_legendre_set_x1(input_order input_xtab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:16416 (legendre_set_x1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16416)

Источник: [lmx_stroud.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L166) · [stroud_rule.c:16459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16459) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:16466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16466) · [stroud_rule.c:16464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16464)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6e9bb3a75ea5d683"></a>
## `lmx_stroud_legendre_set_x2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `order` | `int` | [in] Order rule. ORDER должен быть между 1 и 9. |
| `xtab` | `double_array_parameter` | [out] Абсциссы rule. |
| `weight` | `double_array_parameter` | [out] Веса rule. |

```c
void lmx_stroud_legendre_set_x2 ( int order , double xtab [ ] , double weight [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_legendre_set_x2`](../math.lm2#L6689):**

```lm2
math\integrate\stroud_rule\lmx_stroud_legendre_set_x2(input_order input_xtab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:16606 (legendre_set_x2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16606)

Источник: [lmx_stroud.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L167) · [stroud_rule.c:16649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16649) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:16656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16656) · [stroud_rule.c:16654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16654)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_688a31987eff7ef5"></a>
## `lmx_stroud_lens_half_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_lens_half_2d_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `center` | `double_array_2_parameter` | [in] Центр круга. |
| `r` | `double` | [in] Радиус круга. |
| `theta1` | `double` | [in] Углы лучей, задающих начало и конец дуги. (Аргумент 1 исходной группы `theta1, theta2`.) |
| `theta2` | `double` | [in] Углы лучей, задающих начало и конец дуги. (Аргумент 2 исходной группы `theta1, theta2`.) |
| `order` | `int` | [in] Order используемого Gauss-Legendre rule. Допустимы значения от 1 до 20, а также 32 или 64. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_lens_half_2d ( double func ( double x , double y ) , double center [ 2 ] , double r , double theta1 , double theta2 , int order )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_lens_half_2d`](../math.lm2#L7706):**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_2d(input_func input_center input_r input_theta1 input_theta2 input_order)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:16796 (lens_half_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16796)

Источник: [lmx_stroud.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L168) · [stroud_rule.c:16848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16848) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:16845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16845) · [stroud_rule.c:16855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16855) · [stroud_rule.c:16850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16850) · [stroud_rule.c:16852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16852)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_135a24308bbb4716"></a>
## `lmx_stroud_lens_half_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус круга. |
| `theta1` | `double` | [in] Углы лучей, задающих начало и конец дуги. (Аргумент 1 исходной группы `theta1, theta2`.) |
| `theta2` | `double` | [in] Углы лучей, задающих начало и конец дуги. (Аргумент 2 исходной группы `theta1, theta2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_lens_half_area_2d ( double r , double theta1 , double theta2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_lens_half_area_2d`](../math.lm2#L4910):**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_area_2d(input_r input_theta1 input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:16977 (lens_half_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16977)

Источник: [lmx_stroud.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L170) · [stroud_rule.c:17004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17004) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17006)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_354fd849422721c6"></a>
## `lmx_stroud_lens_half_h_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус круга. |
| `h` | `double` | [in] Высота области half lens. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_lens_half_h_area_2d ( double r , double h )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_lens_half_h_area_2d`](../math.lm2#L4961):**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(input_r input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17026 (lens_half_h_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17026)

Источник: [lmx_stroud.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L171) · [stroud_rule.c:17059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17059) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17057)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_176d780814271bbe"></a>
## `lmx_stroud_lens_half_w_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус круга. |
| `w` | `double` | [in] Ширина области half lens. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_lens_half_w_area_2d ( double r , double w )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_lens_half_w_area_2d`](../math.lm2#L5002):**

```lm2
math\integrate\stroud_rule\lmx_stroud_lens_half_w_area_2d(input_r input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17093 (lens_half_w_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17093)

Источник: [lmx_stroud.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L172) · [stroud_rule.c:17124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17124) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17126)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9a3a7e6df36aa051"></a>
## `lmx_stroud_monomial_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | [in] Размерность пространства. |
| `point_num` | `int` | [in] Число точек, в которых требуется вычислить monomial. |
| `x` | `double_array_parameter` | [in] Координаты точки. |
| `expon` | `int_array_parameter` | [in] Степени. |

**Тип результата LMX:** `@double`.

```c
double * lmx_stroud_monomial_value ( int dim_num , int point_num , double x [ ] , int expon [ ] )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_stroud_monomial_value`](../math.lm2#L7365):**

```lm2
math\integrate\stroud_rule\lmx_stroud_monomial_value(input_dim_num input_point_num input_x input_expon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17162 (monomial_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17162)

Источник: [lmx_stroud.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L173) · [stroud_rule.c:17194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17194) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17201) · [stroud_rule.c:17196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17196) · [stroud_rule.c:17199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17199)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2fac9c4d461dade6"></a>
## `lmx_stroud_octahedron_unit_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность октаэдра. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_octahedron_unit_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_octahedron_unit_nd`](../math.lm2#L6295):**

```lm2
math\integrate\stroud_rule\lmx_stroud_octahedron_unit_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17234 (octahedron_unit_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17234)

Источник: [lmx_stroud.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L174) · [stroud_rule.c:17272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17272) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17275)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8c758c9e35d8c67a"></a>
## `lmx_stroud_octahedron_unit_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_octahedron_unit_volume_nd ( int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_octahedron_unit_volume_nd`](../math.lm2#L5307):**

```lm2
math\integrate\stroud_rule\lmx_stroud_octahedron_unit_volume_nd(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17324 (octahedron_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17324)

Источник: [lmx_stroud.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L175) · [stroud_rule.c:17350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17350) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3dffc84cf54a6eda"></a>
## `lmx_stroud_parallelipiped_volume_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double_array_4_parameter` | [in] Координаты одной вершины параллелепипеда и её 3 непосредственных соседей. (Аргумент 1 исходной группы `x, y, z`.) |
| `y` | `double_array_4_parameter` | [in] Координаты одной вершины параллелепипеда и её 3 непосредственных соседей. (Аргумент 2 исходной группы `x, y, z`.) |
| `z` | `double_array_4_parameter` | [in] Координаты одной вершины параллелепипеда и её 3 непосредственных соседей. (Аргумент 3 исходной группы `x, y, z`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_parallelipiped_volume_3d ( double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_parallelipiped_volume_3d`](../math.lm2#L5049):**

```lm2
math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_3d(input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17371 (parallelipiped_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17371)

Источник: [lmx_stroud.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L176) · [stroud_rule.c:17393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17393) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_e1fc1a8b15d4f862"></a>
## `lmx_stroud_parallelipiped_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `v` | `double_array_parameter` | [in] N+1 columns матрицы V содержат координаты "corners" параллелепипеда. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_parallelipiped_volume_nd ( int n , double v [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_parallelipiped_volume_nd`](../math.lm2#L6583):**

```lm2
math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_nd(input_n input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17416 (parallelipiped_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17416)

Источник: [lmx_stroud.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L177) · [stroud_rule.c:17438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17438) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17440)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_231bbb7d10dc87a6"></a>
## `lmx_stroud_polygon_1_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число вершин многоугольника. Для ненулевого результата N должен быть не меньше 3. |
| `x` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 1 исходной группы `x, y`.) |
| `y` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 2 исходной группы `x, y`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_polygon_1_2d ( int n , double x [ ] , double y [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_polygon_1_2d`](../math.lm2#L6618):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_1_2d(input_n input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17491 (polygon_1_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17491)

Источник: [lmx_stroud.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L178) · [stroud_rule.c:17535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17535) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17538)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_41634e90b2cc5f99"></a>
## `lmx_stroud_polygon_x_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число вершин многоугольника. Для ненулевого результата N должен быть не меньше 3. |
| `x` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 1 исходной группы `x, y`.) |
| `y` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 2 исходной группы `x, y`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_polygon_x_2d ( int n , double x [ ] , double y [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_polygon_x_2d`](../math.lm2#L6627):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_x_2d(input_n input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17577 (polygon_x_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17577)

Источник: [lmx_stroud.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L179) · [stroud_rule.c:17617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17617) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17620)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a86e0cfa2f39a577"></a>
## `lmx_stroud_polygon_xx_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число вершин многоугольника. Для ненулевого результата N должен быть не меньше 3. |
| `x` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 1 исходной группы `x, y`.) |
| `y` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 2 исходной группы `x, y`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_polygon_xx_2d ( int n , double x [ ] , double y [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_polygon_xx_2d`](../math.lm2#L6636):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_xx_2d(input_n input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17663 (polygon_xx_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17663)

Источник: [lmx_stroud.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L180) · [stroud_rule.c:17704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17704) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17707)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1b8c9cb3a4110e5c"></a>
## `lmx_stroud_polygon_xy_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число вершин многоугольника. Для ненулевого результата N должен быть не меньше 3. |
| `x` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 1 исходной группы `x, y`.) |
| `y` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 2 исходной группы `x, y`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_polygon_xy_2d ( int n , double x [ ] , double y [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_polygon_xy_2d`](../math.lm2#L6645):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_xy_2d(input_n input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17753 (polygon_xy_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17753)

Источник: [lmx_stroud.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L181) · [stroud_rule.c:17795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17795) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17798)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_28164b187a8b5a70"></a>
## `lmx_stroud_polygon_y_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число вершин многоугольника. Для ненулевого результата N должен быть не меньше 3. |
| `x` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 1 исходной группы `x, y`.) |
| `y` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 2 исходной группы `x, y`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_polygon_y_2d ( int n , double x [ ] , double y [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_polygon_y_2d`](../math.lm2#L6654):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_y_2d(input_n input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17845 (polygon_y_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17845)

Источник: [lmx_stroud.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L182) · [stroud_rule.c:17885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17885) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17888)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_560f1d80c8ae6ecc"></a>
## `lmx_stroud_polygon_yy_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число вершин многоугольника. Для ненулевого результата N должен быть не меньше 3. |
| `x` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 1 исходной группы `x, y`.) |
| `y` | `double_array_parameter` | [in] Координаты вершин многоугольника. Вершины должны быть заданы против часовой стрелки. (Аргумент 2 исходной группы `x, y`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_polygon_yy_2d ( int n , double x [ ] , double y [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_polygon_yy_2d`](../math.lm2#L6663):**

```lm2
math\integrate\stroud_rule\lmx_stroud_polygon_yy_2d(input_n input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:17933 (polygon_yy_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17933)

Источник: [lmx_stroud.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L183) · [stroud_rule.c:17974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17974) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:17977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17977)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2862f92b6a919883"></a>
## `lmx_stroud_pyramid_unit_monomial_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alpha` | `int` | [in] Степени X, Y и Z в monomial. (Аргумент 1 исходной группы `alpha, beta, gamma`.) |
| `beta` | `int` | [in] Степени X, Y и Z в monomial. (Аргумент 2 исходной группы `alpha, beta, gamma`.) |
| `gamma` | `int` | [in] Степени X, Y и Z в monomial. (Аргумент 3 исходной группы `alpha, beta, gamma`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_monomial_3d ( int alpha , int beta , int gamma )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_monomial_3d`](../math.lm2#L5083):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_monomial_3d(input_alpha input_beta input_gamma)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:19426 (pyramid_unit_monomial_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19426)

Источник: [lmx_stroud.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L194) · [stroud_rule.c:19467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19467) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b754b34389ee17f3"></a>
## `lmx_stroud_pyramid_unit_o01_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o01_3d_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_o01_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_o01_3d`](../math.lm2#L5619):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o01_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:18026 (pyramid_unit_o01_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18026)

Источник: [lmx_stroud.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L184) · [stroud_rule.c:18071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18071) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_64711bbda706d308"></a>
## `lmx_stroud_pyramid_unit_o05_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o05_3d_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_o05_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_o05_3d`](../math.lm2#L5640):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o05_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:18110 (pyramid_unit_o05_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18110)

Источник: [lmx_stroud.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L185) · [stroud_rule.c:18154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18154) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_daec2873563bffa7"></a>
## `lmx_stroud_pyramid_unit_o06_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o06_3d_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_o06_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_o06_3d`](../math.lm2#L5661):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o06_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:18213 (pyramid_unit_o06_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18213)

Источник: [lmx_stroud.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L186) · [stroud_rule.c:18257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18257) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_23726ee6f65dcb20"></a>
## `lmx_stroud_pyramid_unit_o08_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o08_3d_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_o08_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_o08_3d`](../math.lm2#L5682):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:18320 (pyramid_unit_o08_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18320)

Источник: [lmx_stroud.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L187) · [stroud_rule.c:18364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18364) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_311c62b98ae4404f"></a>
## `lmx_stroud_pyramid_unit_o08b_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o08b_3d_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_o08b_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_o08b_3d`](../math.lm2#L5703):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08b_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:18435 (pyramid_unit_o08b_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18435)

Источник: [lmx_stroud.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L188) · [stroud_rule.c:18479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18479) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_df9f4d7e26f96214"></a>
## `lmx_stroud_pyramid_unit_o09_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o09_3d_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_o09_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_o09_3d`](../math.lm2#L5724):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o09_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:18550 (pyramid_unit_o09_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18550)

Источник: [lmx_stroud.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L189) · [stroud_rule.c:18594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18594) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_74de34f117fb6478"></a>
## `lmx_stroud_pyramid_unit_o13_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o13_3d_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_o13_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_o13_3d`](../math.lm2#L5745):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o13_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:18669 (pyramid_unit_o13_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18669)

Источник: [lmx_stroud.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L190) · [stroud_rule.c:18713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18713) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_66bd758422c2ceaf"></a>
## `lmx_stroud_pyramid_unit_o18_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o18_3d_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_o18_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_o18_3d`](../math.lm2#L5766):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o18_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:18804 (pyramid_unit_o18_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18804)

Источник: [lmx_stroud.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L191) · [stroud_rule.c:18848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18848) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0a9fb039e4efcc89"></a>
## `lmx_stroud_pyramid_unit_o27_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o27_3d_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_o27_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_o27_3d`](../math.lm2#L5787):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o27_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:18959 (pyramid_unit_o27_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18959)

Источник: [lmx_stroud.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L192) · [stroud_rule.c:19003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19003) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_846ce70db78c96ee"></a>
## `lmx_stroud_pyramid_unit_o48_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_pyramid_unit_o48_3d_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_o48_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_o48_3d`](../math.lm2#L5808):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o48_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:19150 (pyramid_unit_o48_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19150)

Источник: [lmx_stroud.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L193) · [stroud_rule.c:19195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19195) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_825a9f718ccc554b"></a>
## `lmx_stroud_pyramid_unit_volume_3d`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_unit_volume_3d ( void )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_unit_volume_3d`](../math.lm2#L8147):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_unit_volume_3d()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [stroud_rule.c:19500 (pyramid_unit_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19500)

Источник: [lmx_stroud.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L195)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2ddb6f4bcca9dbfc"></a>
## `lmx_stroud_pyramid_volume_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] "radius" пирамиды: половина длины одной из сторон квадратного основания. |
| `h` | `double` | [in] Высота пирамиды. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_pyramid_volume_3d ( double r , double h )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_pyramid_volume_3d`](../math.lm2#L4967):**

```lm2
math\integrate\stroud_rule\lmx_stroud_pyramid_volume_3d(input_r input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:19543 (pyramid_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19543)

Источник: [lmx_stroud.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L196) · [stroud_rule.c:19579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19579) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19576)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_91fbaec1439513f6"></a>
## `lmx_stroud_qmdpt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность куба. |
| `nsub` | `int` | [in] Число subdivisions по каждой размерности. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_qmdpt ( double func ( int n , double x [ ] ) , int n , int nsub )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_qmdpt`](../math.lm2#L6463):**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmdpt(input_func input_n input_nsub)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:19594 (qmdpt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19594)

Источник: [lmx_stroud.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L197) · [stroud_rule.c:19628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19628) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19631) · [stroud_rule.c:19633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19633)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0d077bca53284fc9"></a>
## `lmx_stroud_qmult_1d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_qmult_1d_func_callback` | [in] Имя пользовательской функции, вычисляющей F(X). |
| `a` | `double` | [in] Нижний и верхний пределы интегрирования. (Аргумент 1 исходной группы `a, b`.) |
| `b` | `double` | [in] Нижний и верхний пределы интегрирования. (Аргумент 2 исходной группы `a, b`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_qmult_1d ( double func ( double x ) , double a , double b )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_qmult_1d`](../math.lm2#L7720):**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmult_1d(input_func input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:19681 (qmult_1d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19681)

Источник: [lmx_stroud.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L198) · [stroud_rule.c:19722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19722) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19719)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_eb2606fb3163c367"></a>
## `lmx_stroud_qmult_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_qmult_2d_func_callback` | [in] Имя пользовательской функции, вычисляющей F(X,Y). |
| `a` | `double` | [in] Нижний и верхний пределы интегрирования по X. (Аргумент 1 исходной группы `a, b`.) |
| `b` | `double` | [in] Нижний и верхний пределы интегрирования по X. (Аргумент 2 исходной группы `a, b`.) |
| `fup` | `lmx_stroud_qmult_2d_fup_callback` | [in] double FLO ( double x ): имена пользовательских функций, вычисляющих верхнюю и нижнюю границы интегрирования по Y. |
| `flo` | `lmx_stroud_qmult_2d_flo_callback` | Функция нижнего предела интегрирования по y при текущем x. † |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_qmult_2d ( double func ( double x , double y ) , double a , double b , double fup ( double x ) , double flo ( double x ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_qmult_2d`](../math.lm2#L7739):**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmult_2d(input_func input_a input_b input_fup input_flo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:19761 (qmult_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19761)

Источник: [lmx_stroud.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L199) · [stroud_rule.c:19814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19814) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19811) · [stroud_rule.c:19816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19816)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b156f6c65a98dbd2"></a>
## `lmx_stroud_qmult_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_qmult_3d_func_callback` | [in] Имя пользовательской функции, вычисляющей F(X,Y,Z). |
| `a` | `double` | [in] Нижний и верхний пределы интегрирования по X. (Аргумент 1 исходной группы `a, b`.) |
| `b` | `double` | [in] Нижний и верхний пределы интегрирования по X. (Аргумент 2 исходной группы `a, b`.) |
| `fup1` | `lmx_stroud_qmult_3d_fup1_callback` | [in] double FLO1 ( double x ): имена пользовательских функций, вычисляющих верхнюю и нижнюю границы интегрирования по Y. |
| `flo1` | `lmx_stroud_qmult_3d_flo1_callback` | Функция нижнего предела интегрирования по y при текущем x. † |
| `fup2` | `lmx_stroud_qmult_3d_fup2_callback` | Функция верхнего предела интегрирования по z при текущих x и y. † |
| `flo2` | `lmx_stroud_qmult_3d_flo2_callback` | [in] Имена пользовательских функций, вычисляющих верхнюю и нижнюю границы интегрирования по Z. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_qmult_3d ( double func ( double x , double y , double z ) , double a , double b , double fup1 ( double x ) , double flo1 ( double x ) , double fup2 ( double x , double y ) , double flo2 ( double x , double y ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_qmult_3d`](../math.lm2#L7764):**

```lm2
math\integrate\stroud_rule\lmx_stroud_qmult_3d(input_func input_a input_b input_fup1 input_flo1 input_fup2 input_flo2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:19866 (qmult_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19866)

Источник: [lmx_stroud.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L201) · [stroud_rule.c:19914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19914) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:19921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19921) · [stroud_rule.c:19911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19911) · [stroud_rule.c:19916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19916)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_06d730f60840ade4"></a>
## `lmx_stroud_r8_asin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `double` | [in] Аргумент. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_r8_asin ( double s )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_r8_asin`](../math.lm2#L5011):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_asin(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:19991 (r8_asin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19991)

Источник: [lmx_stroud.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L204) · [stroud_rule.c:20022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20022) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dafb17e3da67d36c"></a>
## `lmx_stroud_r8_choose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Значения N и K. (Аргумент 1 исходной группы `n, k`.) |
| `k` | `int` | [in] Значения N и K. (Аргумент 2 исходной группы `n, k`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_r8_choose ( int n , int k )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_r8_choose`](../math.lm2#L5339):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_choose(input_n input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:20040 (r8_choose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20040)

Источник: [lmx_stroud.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L205) · [stroud_rule.c:20079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20079) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_878fdb997abdcda7"></a>
## `lmx_stroud_r8_factorial`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Аргумент функции factorial. Если N меньше 1, значение функции возвращается как 1. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_r8_factorial ( int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_r8_factorial`](../math.lm2#L5313):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_factorial(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:20117 (r8_factorial)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20117)

Источник: [lmx_stroud.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L206) · [stroud_rule.c:20143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20143) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_df817a91b497b93a"></a>
## `lmx_stroud_r8_hyper_2f1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | [in] Аргументы функции. C не должен быть неположительным integer. X < 1. (Аргумент 1 исходной группы `a, b, c, x`.) |
| `b` | `double` | [in] Аргументы функции. C не должен быть неположительным integer. X < 1. (Аргумент 2 исходной группы `a, b, c, x`.) |
| `c` | `double` | [in] Аргументы функции. C не должен быть неположительным integer. X < 1. (Аргумент 3 исходной группы `a, b, c, x`.) |
| `x` | `double` | [in] Аргументы функции. C не должен быть неположительным integer. X < 1. (Аргумент 4 исходной группы `a, b, c, x`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_r8_hyper_2f1 ( double a , double b , double c , double x )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_r8_hyper_2f1`](../math.lm2#L4783):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_hyper_2f1(input_a input_b input_c input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:20165 (r8_hyper_2f1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20165)

Источник: [lmx_stroud.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L207) · [stroud_rule.c:20213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20213) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a8f58ed01db375c3"></a>
## `lmx_stroud_r8_mop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i` | `int` | [in] Степень -1. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_r8_mop ( int i )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_r8_mop`](../math.lm2#L5132):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_mop(input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:20622 (r8_mop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20622)

Источник: [lmx_stroud.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L208) · [stroud_rule.c:20648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20648) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_594e080715f4c13e"></a>
## `lmx_stroud_r8_psi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xx` | `double` | [in] Аргумент функции. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_r8_psi ( double xx )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_r8_psi`](../math.lm2#L5020):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_psi(input_xx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:20670 (r8_psi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20670)

Источник: [lmx_stroud.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L209) · [stroud_rule.c:20716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20716) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe1904e4d45e6e4a"></a>
## `lmx_stroud_r8_swap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@double` | [in] *Y: значения для перестановки. |
| `y` | `@double` | Изменяемое скалярное значение для попарного обмена либо циклической перестановки трёх значений. † |

```c
void lmx_stroud_r8_swap ( double * x , double * y )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_r8_swap`](../math.lm2#L8183):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_swap(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:20913 (r8_swap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20913)

Источник: [lmx_stroud.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L210) · [stroud_rule.c:20935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20935) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b372d6b809fb2caf"></a>
## `lmx_stroud_r8_swap3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@double` | [in] *Y, *Z: три значения для перестановки. |
| `y` | `@double` | Изменяемое скалярное значение для попарного обмена либо циклической перестановки трёх значений. † |
| `z` | `@double` | Изменяемое скалярное значение для попарного обмена либо циклической перестановки трёх значений. † |

```c
void lmx_stroud_r8_swap3 ( double * x , double * y , double * z )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_r8_swap3`](../math.lm2#L8195):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_swap3(input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:20952 (r8_swap3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20952)

Источник: [lmx_stroud.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L211) · [stroud_rule.c:20984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20984) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_113be0e0bd81cd96"></a>
## `lmx_stroud_r8_uniform_01`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `@int` | [in] Seed для random number generator. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_r8_uniform_01 ( int * seed )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_r8_uniform_01`](../math.lm2#L8205):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8_uniform_01(input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21002 (r8_uniform_01)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21002)

Источник: [lmx_stroud.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L212) · [stroud_rule.c:21047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21047) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_78311f7283ee1eaa"></a>
## `lmx_stroud_r8ge_det`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Order матрицы. N должен быть положительным. |
| `a_lu` | `double_array_parameter` | [in] LU factors, полученные от R8GE_FA или R8GE_TRF. |
| `pivot` | `int_array_parameter` | [in] Вычисленные R8GE_FA или R8GE_TRF. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_r8ge_det ( int n , double a_lu [ ] , int pivot [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_r8ge_det`](../math.lm2#L6703):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8ge_det(input_n input_a_lu input_pivot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21075 (r8ge_det)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21075)

Источник: [lmx_stroud.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L213) · [stroud_rule.c:21113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21113) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21110) · [stroud_rule.c:21115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21115)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3654498da42fab71"></a>
## `lmx_stroud_r8ge_fa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Order матрицы. N должен быть положительным. |
| `a` | `double_array_parameter` | [in] Матрица для factorization. |
| `pivot` | `int_array_parameter` | [out] Vector pivot indices. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_r8ge_fa ( int n , double a [ ] , int pivot [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_r8ge_fa`](../math.lm2#L6716):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8ge_fa(input_n input_a input_pivot)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21140 (r8ge_fa)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21140)

Источник: [lmx_stroud.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L214) · [stroud_rule.c:21183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21183) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21180) · [stroud_rule.c:21192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21192)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_291939d55f6b2d0d"></a>
## `lmx_stroud_r8vec_dot_product`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vectors. |
| `a1` | `double_array_parameter` | [in] Два рассматриваемых vectors. (Аргумент 1 исходной группы `a1, a2`.) |
| `a2` | `double_array_parameter` | [in] Два рассматриваемых vectors. (Аргумент 2 исходной группы `a1, a2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_r8vec_dot_product`](../math.lm2#L6603):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_dot_product(input_n input_a1 input_a2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21282 (r8vec_dot_product)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21282)

Источник: [lmx_stroud.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L215) · [stroud_rule.c:21310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21310) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21308)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a83af54682d689ff"></a>
## `lmx_stroud_r8vec_even_select`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число значений. |
| `xlo` | `double` | [in] Нижнее и верхнее значения. (Аргумент 1 исходной группы `xlo, xhi`.) |
| `xhi` | `double` | [in] Нижнее и верхнее значения. (Аргумент 2 исходной группы `xlo, xhi`.) |
| `ival` | `int` | [in] Index нужной точки. IVAL обычно находится между 1 и N, но может быть любым integer. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_r8vec_even_select ( int n , double xlo , double xhi , int ival )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_r8vec_even_select`](../math.lm2#L6846):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_even_select(input_n input_xlo input_xhi input_ival)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21329 (r8vec_even_select)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21329)

Источник: [lmx_stroud.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L216) · [stroud_rule.c:21359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21359) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21355) · [stroud_rule.c:21357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21357)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7385b5e6bc48357d"></a>
## `lmx_stroud_r8vec_mirror_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `double_array_parameter` | [in] Vector действительных чисел. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_r8vec_mirror_next ( int n , double a [ ] )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_r8vec_mirror_next`](../math.lm2#L6562):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_mirror_next(input_n input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21387 (r8vec_mirror_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21387)

Источник: [lmx_stroud.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L217) · [stroud_rule.c:21465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21465) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21463)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_03e5a330d4dbcb28"></a>
## `lmx_stroud_r8vec_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число компонентов vector. |
| `a` | `double_array_parameter` | [in] Vector для печати. |
| `title` | `@char` | [in] Заголовок. |

```c
void lmx_stroud_r8vec_print ( int n , double a [ ] , char * title )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_r8vec_print`](../math.lm2#L6729):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_print(input_n input_a input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21517 (r8vec_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21517)

Источник: [lmx_stroud.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L218) · [stroud_rule.c:21545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21545) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21543) · [stroud_rule.c:21547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21547)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe3874572f45b73b"></a>
## `lmx_stroud_r8vec_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Число entries в vector. |
| `a` | `double_array_parameter` | [out] Vector нулей. |

```c
void lmx_stroud_r8vec_zero ( int n , double a [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_r8vec_zero`](../math.lm2#L6572):**

```lm2
math\integrate\stroud_rule\lmx_stroud_r8vec_zero(input_n input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21564 (r8vec_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21564)

Источник: [lmx_stroud.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L219) · [stroud_rule.c:21594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21594) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21590)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cc8e623267a53e7a"></a>
## `lmx_stroud_rectangle_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_rectangle_3d_func_callback` | [in] Имя предоставленной пользователем функции. |
| `a` | `double_array_3_parameter` | [in] Нижние и верхние пределы для X, Y и Z. (Аргумент 1 исходной группы `a, b`.) |
| `b` | `double_array_3_parameter` | [in] Нижние и верхние пределы для X, Y и Z. (Аргумент 2 исходной группы `a, b`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_rectangle_3d ( double func ( double x , double y , double z ) , double a [ 3 ] , double b [ 3 ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_rectangle_3d`](../math.lm2#L7778):**

```lm2
math\integrate\stroud_rule\lmx_stroud_rectangle_3d(input_func input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21607 (rectangle_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21607)

Источник: [lmx_stroud.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L220) · [stroud_rule.c:21653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21653) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21650)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7886309de41437ad"></a>
## `lmx_stroud_rectangle_sub_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_rectangle_sub_2d_func_callback` | [in] Имя интегрируемой функции. |
| `xval` | `double_array_2_parameter` | [in] Левая и правая координаты X. |
| `yval` | `double_array_2_parameter` | [in] Нижняя и верхняя координаты Y. |
| `nsub` | `int_array_2_parameter` | [in] Число subintervals по направлениям X и Y. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [in] Веса rule. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_rectangle_sub_2d ( double func ( double x , double y ) , double xval [ 2 ] , double yval [ 2 ] , int nsub [ 2 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_rectangle_sub_2d`](../math.lm2#L7802):**

```lm2
math\integrate\stroud_rule\lmx_stroud_rectangle_sub_2d(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21704 (rectangle_sub_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21704)

Источник: [lmx_stroud.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L222) · [stroud_rule.c:21734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21734) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21741) · [stroud_rule.c:21744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21744) · [stroud_rule.c:21748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21748) · [stroud_rule.c:21746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21746) · [stroud_rule.c:21737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21737) · [stroud_rule.c:21739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21739)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6b1e9ebcdcbfdfc7"></a>
## `lmx_stroud_rule_adjust`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | [in] Концы interval определения. (Аргумент 1 исходной группы `a, b`.) |
| `b` | `double` | [in] Концы interval определения. (Аргумент 2 исходной группы `a, b`.) |
| `c` | `double` | [in] Концы interval интегрирования. (Аргумент 1 исходной группы `c, d`.) |
| `d` | `double` | [in] Концы interval интегрирования. (Аргумент 2 исходной группы `c, d`.) |
| `order` | `int` | [in] Число абсцисс и весов. |
| `x` | `double_array_parameter` | [in] Абсциссы и веса. (Аргумент 1 исходной группы `x, w`.) |
| `w` | `double_array_parameter` | [in] Абсциссы и веса. (Аргумент 2 исходной группы `x, w`.) |

```c
void lmx_stroud_rule_adjust ( double a , double b , double c , double d , int order , double x [ ] , double w [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_rule_adjust`](../math.lm2#L6208):**

```lm2
math\integrate\stroud_rule\lmx_stroud_rule_adjust(input_a input_b input_c input_d input_order input_x input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21835 (rule_adjust)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21835)

Источник: [lmx_stroud.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L225) · [stroud_rule.c:21868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21868) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21870) · [stroud_rule.c:21872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21872) · [stroud_rule.c:21874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21874)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_2db24fdd5bc2ff0a"></a>
## `lmx_stroud_s_len_trim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@char` | [in] Pointer на string. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_s_len_trim ( char * s )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_s_len_trim`](../math.lm2#L8172):**

```lm2
math\integrate\stroud_rule\lmx_stroud_s_len_trim(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21899 (s_len_trim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21899)

Источник: [lmx_stroud.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L227) · [stroud_rule.c:21925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21925) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_638bc8fd28783e1b"></a>
## `lmx_stroud_simplex_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя пользовательской функции, вычисляющей F(X). |
| `n` | `int` | [in] Размерность пространства. |
| `v` | `double_array_parameter` | Координаты n+1 вершин симплекса в массиве n на (n+1); при вычислении интеграла и объёма массив перезаписывается. † |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_simplex_nd ( double func ( int n , double x [ ] ) , int n , double v [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_simplex_nd`](../math.lm2#L6369):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_nd(input_func input_n input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:21953 (simplex_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21953)

Источник: [lmx_stroud.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L228) · [stroud_rule.c:21990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21990) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:21993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21993)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9bcf273291216dd1"></a>
## `lmx_stroud_simplex_unit_01_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_simplex_unit_01_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_simplex_unit_01_nd`](../math.lm2#L6301):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_01_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:22057 (simplex_unit_01_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22057)

Источник: [lmx_stroud.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L229) · [stroud_rule.c:22102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22102) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22105)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7c167de3555ea3ab"></a>
## `lmx_stroud_simplex_unit_03_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_simplex_unit_03_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_simplex_unit_03_nd`](../math.lm2#L6307):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_03_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:22138 (simplex_unit_03_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22138)

Источник: [lmx_stroud.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L230) · [stroud_rule.c:22183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22183) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22186)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_50f44660c03a5bbe"></a>
## `lmx_stroud_simplex_unit_05_2_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_simplex_unit_05_2_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_simplex_unit_05_2_nd`](../math.lm2#L6313):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_2_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:22534 (simplex_unit_05_2_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22534)

Источник: [lmx_stroud.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L232) · [stroud_rule.c:22569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22569) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22572)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_087efc5f0be7edfa"></a>
## `lmx_stroud_simplex_unit_05_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем функции для интегрирования. |
| `n` | `int` | [in] Размерность пространства. Для этой функции требуется 2 <= N <= 16. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_simplex_unit_05_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_simplex_unit_05_nd`](../math.lm2#L6319):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:22240 (simplex_unit_05_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22240)

Источник: [lmx_stroud.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L231) · [stroud_rule.c:22283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22283) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22286)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1cade9a6934b73dd"></a>
## `lmx_stroud_simplex_unit_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_simplex_unit_volume_nd ( int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_simplex_unit_volume_nd`](../math.lm2#L5318):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_unit_volume_nd(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:22677 (simplex_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22677)

Источник: [lmx_stroud.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L233) · [stroud_rule.c:22705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22705) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d86937e6bd9efc46"></a>
## `lmx_stroud_simplex_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `v` | `double_array_parameter` | [in] Координаты вершин. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_simplex_volume_nd ( int n , double v [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_simplex_volume_nd`](../math.lm2#L6589):**

```lm2
math\integrate\stroud_rule\lmx_stroud_simplex_volume_nd(input_n input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:22721 (simplex_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22721)

Источник: [lmx_stroud.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L234) · [stroud_rule.c:22747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22747) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22749)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f741d67df8d64840"></a>
## `lmx_stroud_sin_power_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `double` | [in] Пределы интегрирования. (Аргумент 1 исходной группы `a, b`.) |
| `b` | `double` | [in] Пределы интегрирования. (Аргумент 2 исходной группы `a, b`.) |
| `n` | `int` | [in] Степень sine function. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sin_power_int ( double a , double b , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sin_power_int`](../math.lm2#L6222):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sin_power_int(input_a input_b input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:22800 (sin_power_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22800)

Источник: [lmx_stroud.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L235) · [stroud_rule.c:22833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22833) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22835)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_f6d68dd0260c559b"></a>
## `lmx_stroud_sphere_05_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. |
| `center` | `double_array_parameter` | [in] Центр сферы. |
| `r` | `double` | [in] Радиус сферы. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_05_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_05_nd`](../math.lm2#L6403):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_05_nd(input_func input_n input_center input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:22887 (sphere_05_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22887)

Источник: [lmx_stroud.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L236) · [stroud_rule.c:22931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22931) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:22926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22926) · [stroud_rule.c:22929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22929) · [stroud_rule.c:22933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22933)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6258ae52432076ba"></a>
## `lmx_stroud_sphere_07_1_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. |
| `center` | `double_array_parameter` | [in] Центр сферы. |
| `r` | `double` | [in] Радиус сферы. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_07_1_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_07_1_nd`](../math.lm2#L6411):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_07_1_nd(input_func input_n input_center input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23007 (sphere_07_1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23007)

Источник: [lmx_stroud.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L238) · [stroud_rule.c:23051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23051) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23046) · [stroud_rule.c:23049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23049) · [stroud_rule.c:23053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23053)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_20f9091bcc02157d"></a>
## `lmx_stroud_sphere_area_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус сферы. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_area_3d ( double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_area_3d`](../math.lm2#L4807):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_area_3d(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23167 (sphere_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23167)

Источник: [lmx_stroud.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L240) · [stroud_rule.c:23193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23193) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_56ce6b37a0fcb9ac"></a>
## `lmx_stroud_sphere_area_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `r` | `double` | [in] Радиус сферы. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_area_nd ( int n , double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_area_nd`](../math.lm2#L6550):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_area_nd(input_n input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23209 (sphere_area_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23209)

Источник: [lmx_stroud.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L241) · [stroud_rule.c:23246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23246) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23248)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_dfd9ab89bdd8c37e"></a>
## `lmx_stroud_sphere_cap_area_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус сферы. |
| `h` | `double` | [in] "height" сферического сегмента. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_cap_area_2d ( double r , double h )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_cap_area_2d`](../math.lm2#L4973):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_2d(input_r input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23263 (sphere_cap_area_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23263)

Источник: [lmx_stroud.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L242) · [stroud_rule.c:23297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23297) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23295)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cdba077df56ae8f6"></a>
## `lmx_stroud_sphere_cap_area_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус сферы. |
| `h` | `double` | [in] "height" сферического сегмента. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_cap_area_3d ( double r , double h )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_cap_area_3d`](../math.lm2#L4979):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_3d(input_r input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23332 (sphere_cap_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23332)

Источник: [lmx_stroud.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L243) · [stroud_rule.c:23366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23366) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23364)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0bcae6515d3cd37d"></a>
## `lmx_stroud_sphere_cap_area_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | [in] Размерность пространства. |
| `r` | `double` | [in] Радиус сферы. |
| `h` | `double` | [in] "thickness" сферического сегмента, обычно между 0 и 2 * R. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_cap_area_nd ( int dim_num , double r , double h )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_cap_area_nd`](../math.lm2#L6743):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_nd(input_dim_num input_r input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23393 (sphere_cap_area_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23393)

Источник: [lmx_stroud.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L244) · [stroud_rule.c:23430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23430) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23434) · [stroud_rule.c:23432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23432)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d64fe6462b34a6a8"></a>
## `lmx_stroud_sphere_cap_volume_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус сферы. |
| `h` | `double` | [in] "height" сферического сегмента. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_cap_volume_2d ( double r , double h )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_cap_volume_2d`](../math.lm2#L4985):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_2d(input_r input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23508 (sphere_cap_volume_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23508)

Источник: [lmx_stroud.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L245) · [stroud_rule.c:23541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23541) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23539)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_e0310a682ecdf295"></a>
## `lmx_stroud_sphere_cap_volume_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус сферы. |
| `h` | `double` | [in] "height" сферического сегмента. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_cap_volume_3d ( double r , double h )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_cap_volume_3d`](../math.lm2#L4991):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_3d(input_r input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23573 (sphere_cap_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23573)

Источник: [lmx_stroud.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L246) · [stroud_rule.c:23607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23607) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23605)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_46e051d0c7410440"></a>
## `lmx_stroud_sphere_cap_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | Размерность пространства, содержащего сферический сегмент. † |
| `r` | `double` | [in] Радиус сферы. |
| `h` | `double` | [in] "thickness" сферического сегмента, обычно между 0 и 2 * R. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_cap_volume_nd ( int dim_num , double r , double h )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_cap_volume_nd`](../math.lm2#L6750):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_nd(input_dim_num input_r input_h)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23633 (sphere_cap_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23633)

Источник: [lmx_stroud.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L247) · [stroud_rule.c:23690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23690) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23688)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe859a2408942225"></a>
## `lmx_stroud_sphere_k`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_k ( int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_k`](../math.lm2#L5323):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_k(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23744 (sphere_k)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23744)

Источник: [lmx_stroud.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L248) · [stroud_rule.c:23773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23773) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_92a76218d04791e6"></a>
## `lmx_stroud_sphere_monomial_int_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `r` | `double` | [in] Радиус сферы. |
| `e` | `int_array_parameter` | [in] Степени X, Y и Z в monomial. Каждая степень должна быть неотрицательной. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_monomial_int_nd ( int n , double r , int e [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_monomial_int_nd`](../math.lm2#L6931):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_monomial_int_nd(input_n input_r input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23797 (sphere_monomial_int_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23797)

Источник: [lmx_stroud.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L249) · [stroud_rule.c:23845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23845) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23841) · [stroud_rule.c:23843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23843)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fcda054ab246c9c9"></a>
## `lmx_stroud_sphere_shell_03_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. |
| `center` | `double_array_parameter` | [in] Центр сфер. |
| `r1` | `double` | [in] Внутренний и внешний радиусы, определяющие сферический слой. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Внутренний и внешний радиусы, определяющие сферический слой. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_shell_03_nd ( double func ( int n , double x [ ] ) , int n , double center [ ] , double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_shell_03_nd`](../math.lm2#L6431):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_shell_03_nd(input_func input_n input_center input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:23926 (sphere_shell_03_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23926)

Источник: [lmx_stroud.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L250) · [stroud_rule.c:23970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23970) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:23965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23965) · [stroud_rule.c:23968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23968) · [stroud_rule.c:23972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23972)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3ca30e418d302981"></a>
## `lmx_stroud_sphere_shell_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `r1` | `double` | [in] Радиусы внутренней и внешней сфер. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Радиусы внутренней и внешней сфер. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_shell_volume_nd ( int n , double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_shell_volume_nd`](../math.lm2#L6802):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_shell_volume_nd(input_n input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:24028 (sphere_shell_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24028)

Источник: [lmx_stroud.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L252) · [stroud_rule.c:24054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24054) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24056)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c50d53e96bf97df7"></a>
## `lmx_stroud_sphere_unit_03_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_03_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_03_nd`](../math.lm2#L6325):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_03_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:24073 (sphere_unit_03_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24073)

Источник: [lmx_stroud.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L253) · [stroud_rule.c:24111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24111) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24114)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c7c6da63ea9848c9"></a>
## `lmx_stroud_sphere_unit_04_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_04_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_04_nd`](../math.lm2#L6331):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_04_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:24155 (sphere_unit_04_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24155)

Источник: [lmx_stroud.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L254) · [stroud_rule.c:24193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24193) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24196)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1423c40ad1d67950"></a>
## `lmx_stroud_sphere_unit_05_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_05_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_05_nd`](../math.lm2#L6337):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_05_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:24270 (sphere_unit_05_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24270)

Источник: [lmx_stroud.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L255) · [stroud_rule.c:24308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24308) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24311)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_a6ca06bb237fd880"></a>
## `lmx_stroud_sphere_unit_07_1_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_07_1_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_07_1_nd`](../math.lm2#L6343):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_1_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:24500 (sphere_unit_07_1_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24500)

Источник: [lmx_stroud.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L257) · [stroud_rule.c:24538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24538) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24541)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_575bbaa38ca64ab5"></a>
## `lmx_stroud_sphere_unit_07_2_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_07_2_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_07_2_nd`](../math.lm2#L6349):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_2_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:24652 (sphere_unit_07_2_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24652)

Источник: [lmx_stroud.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L258) · [stroud_rule.c:24692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24692) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24695)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_3dac4e9fdca2523f"></a>
## `lmx_stroud_sphere_unit_07_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_sphere_unit_07_3d_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_07_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_07_3d`](../math.lm2#L5939):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:24386 (sphere_unit_07_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24386)

Источник: [lmx_stroud.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L256) · [stroud_rule.c:24424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24424) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0c8ec1c4811ba231"></a>
## `lmx_stroud_sphere_unit_11_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_sphere_unit_11_3d_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_11_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_11_3d`](../math.lm2#L5960):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:24784 (sphere_unit_11_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24784)

Источник: [lmx_stroud.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L259) · [stroud_rule.c:24826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24826) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7f99ba9f88c2a9e6"></a>
## `lmx_stroud_sphere_unit_11_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `double_to_int_n_and_double_x_array` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `n` | `int` | [in] Размерность пространства. Для этой функции требуется 3 <= N <= 16. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_11_nd ( double func ( int n , double x [ ] ) , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_11_nd`](../math.lm2#L6355):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_nd(input_func input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:24934 (sphere_unit_11_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24934)

Источник: [lmx_stroud.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L260) · [stroud_rule.c:24990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24990) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:24993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24993)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_26d176bf0a272d2d"></a>
## `lmx_stroud_sphere_unit_14_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_sphere_unit_14_3d_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_14_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_14_3d`](../math.lm2#L5981):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_14_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:25321 (sphere_unit_14_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25321)

Источник: [lmx_stroud.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L261) · [stroud_rule.c:25363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25363) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_cece0dc1fde58636"></a>
## `lmx_stroud_sphere_unit_15_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_sphere_unit_15_3d_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_15_3d ( double func ( double x , double y , double z ) )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_15_3d`](../math.lm2#L6002):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_15_3d(input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:25445 (sphere_unit_15_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25445)

Источник: [lmx_stroud.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L262) · [stroud_rule.c:25483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25483) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d931db6581491aa1"></a>
## `lmx_stroud_sphere_unit_area_3d`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_area_3d ( void )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_area_3d`](../math.lm2#L8152):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_3d()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [stroud_rule.c:25540 (sphere_unit_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25540)

Источник: [lmx_stroud.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L263)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_54f14aebc41f176f"></a>
## `lmx_stroud_sphere_unit_area_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_area_nd ( int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_area_nd`](../math.lm2#L5328):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_nd(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:25578 (sphere_unit_area_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25578)

Источник: [lmx_stroud.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L264) · [stroud_rule.c:25615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25615) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8bb4df016378959e"></a>
## `lmx_stroud_sphere_unit_area_values`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_data` | `@int` | Курсор таблицы: начать с нуля и сохранять обновляемое значение; ноль после последней записи означает завершение. † |
| `n` | `@int` | [out] Размерность пространства. |
| `area` | `@double` | [out] Площадь единичной сферы в этой размерности. |

```c
void lmx_stroud_sphere_unit_area_values ( int * n_data , int * n , double * area )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_sphere_unit_area_values`](../math.lm2#L8116):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_values(input_n_data input_n input_area)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:25650 (sphere_unit_area_values)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25650)

Источник: [lmx_stroud.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L265) · [stroud_rule.c:25714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25714) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:25712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25712)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_5068d79d710a9bac"></a>
## `lmx_stroud_sphere_unit_monomial_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Размерность пространства. |
| `p` | `int_array_parameter` | [in] Степени X(1) … X(N) в monomial. Степени P(N) должны быть неотрицательными. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_monomial_nd ( int n , int p [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_monomial_nd`](../math.lm2#L7063):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_monomial_nd(input_n input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:25788 (sphere_unit_monomial_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25788)

Источник: [lmx_stroud.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L266) · [stroud_rule.c:25821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25821) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:25823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25823)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_686734ce6906027f"></a>
## `lmx_stroud_sphere_unit_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | [in] Размерность пространства. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_unit_volume_nd ( int dim_num )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_unit_volume_nd`](../math.lm2#L5092):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_nd(input_dim_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:25864 (sphere_unit_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25864)

Источник: [lmx_stroud.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L267) · [stroud_rule.c:25909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25909) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_63d6ed83ea9d4736"></a>
## `lmx_stroud_sphere_unit_volume_values`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n_data` | `@int` | Курсор таблицы: начать с нуля и сохранять обновляемое значение; ноль после последней записи означает завершение. † |
| `n` | `@int` | [out] Размерность пространства. |
| `volume` | `@double` | [out] Объём единичной сферы в этой размерности. |

```c
void lmx_stroud_sphere_unit_volume_values ( int * n_data , int * n , double * volume )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_sphere_unit_volume_values`](../math.lm2#L8128):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_values(input_n_data input_n input_volume)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:25943 (sphere_unit_volume_values)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25943)

Источник: [lmx_stroud.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L268) · [stroud_rule.c:26009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26009) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26011)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_26031916c88d5fff"></a>
## `lmx_stroud_sphere_volume_2d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус сферы. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_volume_2d ( double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_volume_2d`](../math.lm2#L4812):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_volume_2d(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:26075 (sphere_volume_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26075)

Источник: [lmx_stroud.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L269) · [stroud_rule.c:26103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26103) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_519591a25f865f06"></a>
## `lmx_stroud_sphere_volume_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `double` | [in] Радиус сферы. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_volume_3d ( double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_volume_3d`](../math.lm2#L4817):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_volume_3d(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:26119 (sphere_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26119)

Источник: [lmx_stroud.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L270) · [stroud_rule.c:26147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26147) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_6d9280d2623df6ef"></a>
## `lmx_stroud_sphere_volume_nd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | [in] Размерность пространства. |
| `r` | `double` | [in] Радиус сферы. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_sphere_volume_nd ( int dim_num , double r )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_sphere_volume_nd`](../math.lm2#L6475):**

```lm2
math\integrate\stroud_rule\lmx_stroud_sphere_volume_nd(input_dim_num input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:26163 (sphere_volume_nd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26163)

Источник: [lmx_stroud.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L271) · [stroud_rule.c:26204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26204) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26206)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_513cecbaf69d35f0"></a>
## `lmx_stroud_square_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_square_sum_func_callback` | [in] Имя интегрируемой функции. |
| `center` | `double_array_2_parameter` | [in] Центр квадрата. |
| `r` | `double` | [in] Радиус квадрата. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы rule. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы rule. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [in] Веса rule. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_square_sum ( double func ( double x , double y ) , double center [ 2 ] , double r , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_square_sum`](../math.lm2#L7824):**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:26221 (square_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26221)

Источник: [lmx_stroud.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L272) · [stroud_rule.c:26253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26253) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26250) · [stroud_rule.c:26257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26257) · [stroud_rule.c:26255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26255) · [stroud_rule.c:26262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26262) · [stroud_rule.c:26259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26259)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c36fd3100a8ccda2"></a>
## `lmx_stroud_square_unit_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Номер rule. 1 — rule с order 1 и degree 1. 2 — rule с order 4 и degree 3. 3 — rule с order 9 и degree 5. 4 — rule с order 12 и degree 7, номер Stroud C2:7-1. 5 — rule с order 13 и degree 7, номер Stroud C2:7-3. 6 — product rule с order 64 и degree 15. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [out] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [out] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_square_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_square_unit_set`](../math.lm2#L7331):**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_unit_set(input_rule input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:26291 (square_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26291)

Источник: [lmx_stroud.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L274) · [stroud_rule.c:26347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26347) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26339) · [stroud_rule.c:26353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26353) · [stroud_rule.c:26351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26351)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_4cdb1c8af4b16393"></a>
## `lmx_stroud_square_unit_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Номер rule. 1 — rule из 1 точки 1-й степени. 2 — rule из 4 точек 3-й степени. 3 — rule из 9 точек 5-й степени. 4 — rule из 12 точек 7-й степени, номер Stroud C2:7-1. 5 — rule из 13 точек 7-й степени, номер Stroud C2:7-3. 6 — product rule из 64 точек 15-й степени. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_square_unit_size ( int rule )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_square_unit_size`](../math.lm2#L5384):**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_unit_size(input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:26573 (square_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26573)

Источник: [lmx_stroud.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L276) · [stroud_rule.c:26615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26615) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fd3bffe810130ae9"></a>
## `lmx_stroud_square_unit_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_square_unit_sum_func_callback` | [in] Имя интегрируемой функции. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [in] Веса. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_square_unit_sum ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_square_unit_sum`](../math.lm2#L7842):**

```lm2
math\integrate\stroud_rule\lmx_stroud_square_unit_sum(input_func input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:26663 (square_unit_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26663)

Источник: [lmx_stroud.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L277) · [stroud_rule.c:26692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26692) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26695) · [stroud_rule.c:26699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26699) · [stroud_rule.c:26697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26697)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_db077263fe2bcc74"></a>
## `lmx_stroud_subset_gray_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Order полного set, из которого выбираются subsets. |
| `a` | `int_array_parameter` | Двоичный вектор принадлежности текущему подмножеству; переход по коду Грея меняет один элемент. † |
| `more` | `@int` | Состояние перебора: установить ложь перед первым вызовом; выходной флаг показывает, остались ли следующие векторы или подмножества. † |
| `ncard` | `@int` | [in] Число элементов текущего возвращаемого множества. |
| `iadd` | `@int` | [out] Элемент, добавленный к предыдущему subset или удалённый из него для получения текущего. Исключение: первый call возвращает empty set и устанавливает IADD в -1. |

```c
void lmx_stroud_subset_gray_next ( int n , int a [ ] , int * more , int * ncard , int * iadd )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_subset_gray_next`](../math.lm2#L7108):**

```lm2
math\integrate\stroud_rule\lmx_stroud_subset_gray_next(input_n input_a input_more input_ncard input_iadd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:26724 (subset_gray_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26724)

Источник: [lmx_stroud.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L279) · [stroud_rule.c:26791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26791) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26769) · [stroud_rule.c:26778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26778)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_34093cdb29fe3e68"></a>
## `lmx_stroud_tetra_07`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_tetra_07_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `x` | `double_array_parameter` | [in] Координаты вершин. (Аргумент 1 исходной группы `x, y, z`.) |
| `y` | `double_array_parameter` | [in] Координаты вершин. (Аргумент 2 исходной группы `x, y, z`.) |
| `z` | `double_array_parameter` | [in] Координаты вершин. (Аргумент 3 исходной группы `x, y, z`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_tetra_07 ( double func ( double x , double y , double z ) , double x [ ] , double y [ ] , double z [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_tetra_07`](../math.lm2#L7859):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_07(input_func input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:26844 (tetra_07)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26844)

Источник: [lmx_stroud.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L280) · [stroud_rule.c:26889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26889) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:26892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26892)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d7f8213cbca89d4b"></a>
## `lmx_stroud_tetra_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_tetra_sum_func_callback` | [in] Имя предоставленной пользователем функции, которую требуется интегрировать. |
| `x` | `double_array_4_parameter` | [in] Вершины. (Аргумент 1 исходной группы `x, y, z`.) |
| `y` | `double_array_4_parameter` | [in] Вершины. (Аргумент 2 исходной группы `x, y, z`.) |
| `z` | `double_array_4_parameter` | [in] Вершины. (Аргумент 3 исходной группы `x, y, z`.) |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab, ztab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab, ztab`.) |
| `ztab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 3 исходной группы `xtab, ytab, ztab`.) |
| `weight` | `double_array_parameter` | [in] Веса. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_tetra_sum ( double func ( double x , double y , double z ) , double x [ 4 ] , double y [ 4 ] , double z [ 4 ] , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_tetra_sum`](../math.lm2#L7886):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_sum(input_func input_x input_y input_z input_order input_xtab input_ytab input_ztab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:26979 (tetra_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26979)

Источник: [lmx_stroud.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L282) · [stroud_rule.c:27007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27007) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27012) · [stroud_rule.c:27017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27017) · [stroud_rule.c:27010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27010) · [stroud_rule.c:27014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27014)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fff4421576ecd1d0"></a>
## `lmx_stroud_tetra_tproduct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_tetra_tproduct_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `order` | `int` | [in] Order основных quadrature rules. ORDER должен быть между 1 и 9. |
| `x` | `double_array_4_parameter` | [in] Вершины тетраэдра. (Аргумент 1 исходной группы `x, y, z`.) |
| `y` | `double_array_4_parameter` | [in] Вершины тетраэдра. (Аргумент 2 исходной группы `x, y, z`.) |
| `z` | `double_array_4_parameter` | [in] Вершины тетраэдра. (Аргумент 3 исходной группы `x, y, z`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_tetra_tproduct ( double func ( double x , double y , double z ) , int order , double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_tetra_tproduct`](../math.lm2#L7905):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_tproduct(input_func input_order input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:27059 (tetra_tproduct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27059)

Источник: [lmx_stroud.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L285) · [stroud_rule.c:27104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27104) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27107) · [stroud_rule.c:27110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27110)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_228cc93902b1a2d5"></a>
## `lmx_stroud_tetra_unit_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Index rule. 1, order 1, precision 0, формула Newton Cotes #0, Zienkiewicz #1. 2, order 4, precision 1, формула Newton Cotes #1. 3, order 4, precision 2, Zienkiewicz #2. 4, order 10, precision 2, формула Newton Cotes #2. 5, order 5, precision 3, Zienkiewicz #3. 6, order 8, precision 3, формула Newton Cotes #3. 7, order 35, precision 4, формула Newton Cotes #4. 8, order 11, precision 4, Keast rule. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [out] ZTAB[ORDER], абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [out] ZTAB[ORDER], абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `ztab` | `double_array_parameter` | Выходные координаты z квадратурных узлов единичного тетраэдра. † |
| `weight` | `double_array_parameter` | [out] Веса. |

```c
void lmx_stroud_tetra_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_tetra_unit_set`](../math.lm2#L7289):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_set(input_rule input_order input_xtab input_ytab input_ztab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:27232 (tetra_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27232)

Источник: [lmx_stroud.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L288) · [stroud_rule.c:27295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27295) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27285) · [stroud_rule.c:27302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27302) · [stroud_rule.c:27299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27299)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_17bdfe1fcdbaefee"></a>
## `lmx_stroud_tetra_unit_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Index rule. 1, order 1, precision 0, формула Newton Cotes #0, Zienkiewicz #1. 2, order 4, precision 1, формула Newton Cotes #1. 3, order 4, precision 2, Zienkiewicz #2. 4, order 10, precision 2, формула Newton Cotes #2. 5, order 5, precision 3, Zienkiewicz #3. 6, order 8, precision 3, формула Newton Cotes #3. 7, order 35, precision 4, формула Newton Cotes #4. 8, order 11, precision 4, Keast rule. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_tetra_unit_size ( int rule )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_tetra_unit_size`](../math.lm2#L5392):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_size(input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:27752 (tetra_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27752)

Источник: [lmx_stroud.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L287) · [stroud_rule.c:27804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27804) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_d6594da25572b01a"></a>
## `lmx_stroud_tetra_unit_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_tetra_unit_sum_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab, ztab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab, ztab`.) |
| `ztab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 3 исходной группы `xtab, ytab, ztab`.) |
| `weight` | `double_array_parameter` | [in] Веса. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_tetra_unit_sum ( double func ( double x , double y , double z ) , int order , double xtab [ ] , double ytab [ ] , double ztab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_tetra_unit_sum`](../math.lm2#L7926):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_sum(input_func input_order input_xtab input_ytab input_ztab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:27889 (tetra_unit_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27889)

Источник: [lmx_stroud.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L290) · [stroud_rule.c:27922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27922) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:27925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27925) · [stroud_rule.c:27930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27930) · [stroud_rule.c:27927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27927)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_9fcfb641ec13ff33"></a>
## `lmx_stroud_tetra_unit_volume`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
double lmx_stroud_tetra_unit_volume ( void )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_tetra_unit_volume`](../math.lm2#L8157):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_unit_volume()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [stroud_rule.c:27956 (tetra_unit_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27956)

Источник: [lmx_stroud.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L292)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0a6bdeb3a26cdad1"></a>
## `lmx_stroud_tetra_volume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double_array_4_parameter` | [in] Вершины. (Аргумент 1 исходной группы `x, y, z`.) |
| `y` | `double_array_4_parameter` | [in] Вершины. (Аргумент 2 исходной группы `x, y, z`.) |
| `z` | `double_array_4_parameter` | [in] Вершины. (Аргумент 3 исходной группы `x, y, z`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_tetra_volume ( double x [ 4 ] , double y [ 4 ] , double z [ 4 ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_tetra_volume`](../math.lm2#L5056):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tetra_volume(input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:27998 (tetra_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27998)

Источник: [lmx_stroud.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L293) · [stroud_rule.c:28024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28024) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c913fc611506bfef"></a>
## `lmx_stroud_torus_1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_torus_1_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `r1` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 2 исходной группы `r1, r2`.) |
| `n` | `int` | [in] Задаёт степень формулы, используемой для приближения интеграла. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_torus_1 ( double func ( double x , double y , double z ) , double r1 , double r2 , int n )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_torus_1`](../math.lm2#L7958):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_1(input_func input_r1 input_r2 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28041 (torus_1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28041)

Источник: [lmx_stroud.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L294) · [stroud_rule.c:28080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28080) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28085) · [stroud_rule.c:28083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28083)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0574f5136588a64a"></a>
## `lmx_stroud_torus_14s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_torus_14s_func_callback` | [in] Имя пользовательской функции, которую требуется интегрировать. |
| `r1` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_torus_14s ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_torus_14s`](../math.lm2#L7941):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_14s(input_func input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28135 (torus_14s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28135)

Источник: [lmx_stroud.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L296) · [stroud_rule.c:28174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28174) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28177)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fca3c2110183fe58"></a>
## `lmx_stroud_torus_5s2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_torus_5s2_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `r1` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_torus_5s2 ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_torus_5s2`](../math.lm2#L7973):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_5s2(input_func input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28238 (torus_5s2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28238)

Источник: [lmx_stroud.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L298) · [stroud_rule.c:28277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28277) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28280)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fe5bd0d78b5a7ca5"></a>
## `lmx_stroud_torus_6s2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_torus_6s2_func_callback` | [in] Имя интегрируемой пользовательской функции. |
| `r1` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_torus_6s2 ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_torus_6s2`](../math.lm2#L7987):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_6s2(input_func input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28345 (torus_6s2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28345)

Источник: [lmx_stroud.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L300) · [stroud_rule.c:28384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28384) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28387)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_edbef63f63cdb301"></a>
## `lmx_stroud_torus_area_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r1` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_torus_area_3d ( double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_torus_area_3d`](../math.lm2#L4846):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_area_3d(input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28467 (torus_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28467)

Источник: [lmx_stroud.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L302) · [stroud_rule.c:28493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28493) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b5a1f00e7c2d3b84"></a>
## `lmx_stroud_torus_square_14c`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_torus_square_14c_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `r1` | `double` | [in] Радиусы, определяющие тор. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Радиусы, определяющие тор. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_torus_square_14c ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_torus_square_14c`](../math.lm2#L8002):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_14c(input_func input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28509 (torus_square_14c)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28509)

Источник: [lmx_stroud.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L303) · [stroud_rule.c:28550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28550) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28553)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_898ca0376dff73c3"></a>
## `lmx_stroud_torus_square_5c2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_torus_square_5c2_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `r1` | `double` | [in] Основной радиус тора. |
| `r2` | `double` | [in] Половина длины стороны квадратного поперечного сечения. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_torus_square_5c2 ( double func ( double x , double y , double z ) , double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_torus_square_5c2`](../math.lm2#L8017):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_5c2(input_func input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28617 (torus_square_5c2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28617)

Источник: [lmx_stroud.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L305) · [stroud_rule.c:28658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28658) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28661) · [stroud_rule.c:28663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28663)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_053e897b2ea2ce93"></a>
## `lmx_stroud_torus_square_area_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r1` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_torus_square_area_3d ( double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_torus_square_area_3d`](../math.lm2#L4852):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_area_3d(input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28729 (torus_square_area_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28729)

Источник: [lmx_stroud.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L307) · [stroud_rule.c:28757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28757) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_51aeec639df46f93"></a>
## `lmx_stroud_torus_square_volume_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r1` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_torus_square_volume_3d ( double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_torus_square_volume_3d`](../math.lm2#L4858):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_square_volume_3d(input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28773 (torus_square_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28773)

Источник: [lmx_stroud.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L308) · [stroud_rule.c:28801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28801) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_7285e9a2c0927a6b"></a>
## `lmx_stroud_torus_volume_3d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r1` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 1 исходной группы `r1, r2`.) |
| `r2` | `double` | [in] Два радиуса, определяющих тор. (Аргумент 2 исходной группы `r1, r2`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_torus_volume_3d ( double r1 , double r2 )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_torus_volume_3d`](../math.lm2#L4864):**

```lm2
math\integrate\stroud_rule\lmx_stroud_torus_volume_3d(input_r1 input_r2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28817 (torus_volume_3d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28817)

Источник: [lmx_stroud.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L309) · [stroud_rule.c:28843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28843) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b6d422f34e77a568"></a>
## `lmx_stroud_triangle_rule_adjust`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xval` | `double_array_3_parameter` | [in] Координаты узлов. (Аргумент 1 исходной группы `xval, yval`.) |
| `yval` | `double_array_3_parameter` | [in] Координаты узлов. (Аргумент 2 исходной группы `xval, yval`.) |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы для единичного треугольника. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы для единичного треугольника. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [in] Веса для единичного треугольника. |
| `xtab2` | `double_array_parameter` | [out] Скорректированные абсциссы. (Аргумент 1 исходной группы `xtab2, ytab2`.) |
| `ytab2` | `double_array_parameter` | [out] Скорректированные абсциссы. (Аргумент 2 исходной группы `xtab2, ytab2`.) |
| `weight2` | `double_array_parameter` | [out] Скорректированные веса. |

```c
void lmx_stroud_triangle_rule_adjust ( double xval [ 3 ] , double yval [ 3 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] , double xtab2 [ ] , double ytab2 [ ] , double weight2 [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_triangle_rule_adjust`](../math.lm2#L6187):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_rule_adjust(input_xval input_yval input_order input_xtab input_ytab input_weight input_xtab2 input_ytab2 input_weight2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28859 (triangle_rule_adjust)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28859)

Источник: [lmx_stroud.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L310) · [stroud_rule.c:28904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28904) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28909) · [stroud_rule.c:28916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28916) · [stroud_rule.c:28906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28906) · [stroud_rule.c:28913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28913) · [stroud_rule.c:28902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28902)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_34b7a4f599c158a3"></a>
## `lmx_stroud_triangle_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_triangle_sub_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `xval` | `double_array_3_parameter` | [in] Координаты вершин треугольника. (Аргумент 1 исходной группы `xval, yval`.) |
| `yval` | `double_array_parameter` | [in] Координаты вершин треугольника. (Аргумент 2 исходной группы `xval, yval`.) |
| `nsub` | `int` | [in] Число subdivisions каждой стороны входного треугольника. NSUB = 1 означает отсутствие подразделения. При NSUB = 3 каждая сторона делится на три части, а исходный треугольник — на NSUB * NSUB треугольников. NSUB должен быть не меньше 1. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [in] Веса rule. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_triangle_sub ( double func ( double x , double y ) , double xval [ 3 ] , double yval [ ] , int nsub , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_triangle_sub`](../math.lm2#L8045):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_sub(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:28941 (triangle_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28941)

Источник: [lmx_stroud.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L313) · [stroud_rule.c:28975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28975) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:28980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28980) · [stroud_rule.c:28986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28986) · [stroud_rule.c:28990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28990) · [stroud_rule.c:28988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28988) · [stroud_rule.c:28978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28978)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ec049ef3a0729dca"></a>
## `lmx_stroud_triangle_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_triangle_sum_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `xval` | `double_array_3_parameter` | [in] Координаты узлов. (Аргумент 1 исходной группы `xval, yval`.) |
| `yval` | `double_array_3_parameter` | [in] Координаты узлов. (Аргумент 2 исходной группы `xval, yval`.) |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [in] Веса rule. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_triangle_sum ( double func ( double x , double y ) , double xval [ 3 ] , double yval [ 3 ] , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_triangle_sum`](../math.lm2#L8085):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_sum(input_func input_xval input_yval input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:29089 (triangle_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29089)

Источник: [lmx_stroud.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L316) · [stroud_rule.c:29123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29123) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29128) · [stroud_rule.c:29132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29132) · [stroud_rule.c:29130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29130) · [stroud_rule.c:29126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29126)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_8b1f78284e0ef887"></a>
## `lmx_stroud_triangle_sum_adjusted`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_triangle_sum_adjusted_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [in] Веса rule. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_triangle_sum_adjusted ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_triangle_sum_adjusted`](../math.lm2#L8063):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_sum_adjusted(input_func input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:29168 (triangle_sum_adjusted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29168)

Источник: [lmx_stroud.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L319) · [stroud_rule.c:29207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29207) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29210) · [stroud_rule.c:29214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29214) · [stroud_rule.c:29212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29212)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_bfdfcb41539082bd"></a>
## `lmx_stroud_triangle_unit_product_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Order 1D rule. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [out] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [out] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [out] Веса rule. |

```c
void lmx_stroud_triangle_unit_product_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_triangle_unit_product_set`](../math.lm2#L7340):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_set(input_rule input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:29235 (triangle_unit_product_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29235)

Источник: [lmx_stroud.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L321) · [stroud_rule.c:29285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29285) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29283) · [stroud_rule.c:29291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29291) · [stroud_rule.c:29289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29289)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_815d8b0d1fb82cd7"></a>
## `lmx_stroud_triangle_unit_product_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Order 1D rule. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_triangle_unit_product_size ( int rule )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_triangle_unit_product_size`](../math.lm2#L5397):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_size(input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:29347 (triangle_unit_product_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29347)

Источник: [lmx_stroud.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L323) · [stroud_rule.c:29387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29387) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_1220b55eedb438ac"></a>
## `lmx_stroud_triangle_unit_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Index rule. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [out] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [out] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [out] Веса rule. |

```c
void lmx_stroud_triangle_unit_set ( int rule , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_triangle_unit_set`](../math.lm2#L7349):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_set(input_rule input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:29402 (triangle_unit_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29402)

Источник: [lmx_stroud.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L324) · [stroud_rule.c:29537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29537) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:29535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29535) · [stroud_rule.c:29543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29543) · [stroud_rule.c:29541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29541)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_aa91749e92415a8e"></a>
## `lmx_stroud_triangle_unit_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rule` | `int` | [in] Index rule. 1, ORDER = 1, precision 1, Zienkiewicz #1. 2, ORDER = 2, precision 1, ("vertex rule"). 3, ORDER = 3, precision 2, формула Strang and Fix #1. 4, ORDER = 3, precision 2, формула Strang and Fix #2, Zienkiewicz #2. 5, ORDER = 4, precision 3, формула Strang and Fix #3, Zienkiewicz #3. 6, ORDER = 6, precision 3, формула Strang and Fix #4. 7, ORDER = 6, precision 3, формула Stroud T2:3-1. 8, ORDER = 6, precision 4, формула Strang and Fix #5. 9, ORDER = 7, precision 4, формула Strang and Fix #6. 10, ORDER = 7, precision 5, формула Strang and Fix #7, формула Stroud T2:5-1, Zienkiewicz #4, Schwarz Table 2.2. 11, ORDER = 9, precision 6, формула Strang and Fix #8. 12, ORDER = 12, precision 6, формула Strang and Fix #9. 13, ORDER = 13, precision 7, формула Strang and Fix #10. 14, ORDER = 7, precision ?. 15, ORDER = 16, precision 7, conical product Gauss, формула Stroud T2:7-1. 16, ORDER = 64, precision 15, triangular product Gauss rule. 17, ORDER = 19, precision 8, из CUBTRI, ACM TOMS #584. 18, ORDER = 19, precision 9, из TRIEX, Lyness and Jespersen. 19, ORDER = 28, precision 11, из TRIEX, Lyness and Jespersen. 20, ORDER = 37, precision 13, из ACM TOMS #706. |

**Тип результата LMX:** `int`.

```c
int lmx_stroud_triangle_unit_size ( int rule )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_stroud_triangle_unit_size`](../math.lm2#L5413):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_size(input_rule)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:30660 (triangle_unit_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30660)

Источник: [lmx_stroud.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L326) · [stroud_rule.c:30731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30731) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_76ff4808627daff9"></a>
## `lmx_stroud_triangle_unit_sum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `lmx_stroud_triangle_unit_sum_func_callback` | [in] Имя предоставленной пользователем интегрируемой функции. |
| `order` | `int` | [in] Order rule. |
| `xtab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 1 исходной группы `xtab, ytab`.) |
| `ytab` | `double_array_parameter` | [in] Абсциссы. (Аргумент 2 исходной группы `xtab, ytab`.) |
| `weight` | `double_array_parameter` | [in] Веса rule. |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_triangle_unit_sum ( double func ( double x , double y ) , int order , double xtab [ ] , double ytab [ ] , double weight [ ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_triangle_unit_sum`](../math.lm2#L8103):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_sum(input_func input_order input_xtab input_ytab input_weight)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:30850 (triangle_unit_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30850)

Источник: [lmx_stroud.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L327) · [stroud_rule.c:30879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30879) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:30882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30882) · [stroud_rule.c:30886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30886) · [stroud_rule.c:30884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30884)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_df9cad8b7a94296e"></a>
## `lmx_stroud_triangle_unit_volume`

### Аргументы

Без аргументов.

**Тип результата LMX:** `double`.

```c
double lmx_stroud_triangle_unit_volume ( void )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_triangle_unit_volume`](../math.lm2#L8162):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_unit_volume()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [stroud_rule.c:30911 (triangle_unit_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30911)

Источник: [lmx_stroud.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L329)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_ba67fe1070d93816"></a>
## `lmx_stroud_triangle_volume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double_array_3_parameter` | [in] Вершины треугольника. (Аргумент 1 исходной группы `x, y`.) |
| `y` | `double_array_3_parameter` | [in] Вершины треугольника. (Аргумент 2 исходной группы `x, y`.) |

**Тип результата LMX:** `double`.

```c
double lmx_stroud_triangle_volume ( double x [ 3 ] , double y [ 3 ] )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_stroud_triangle_volume`](../math.lm2#L5032):**

```lm2
math\integrate\stroud_rule\lmx_stroud_triangle_volume(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:30957 (triangle_volume)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30957)

Источник: [lmx_stroud.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L330) · [stroud_rule.c:30979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30979) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_53c913ac511ebbec"></a>
## `lmx_stroud_tvec_even`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nt` | `int` | [in] Число вычисляемых значений. |

**Тип результата LMX:** `@double`.

```c
double * lmx_stroud_tvec_even ( int nt )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_stroud_tvec_even`](../math.lm2#L5348):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even(input_nt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:30997 (tvec_even)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30997)

Источник: [lmx_stroud.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L331) · [stroud_rule.c:31029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31029) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_b961159c5b0d5022"></a>
## `lmx_stroud_tvec_even2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nt` | `int` | [in] Число вычисляемых значений. |

**Тип результата LMX:** `@double`.

```c
double * lmx_stroud_tvec_even2 ( int nt )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_stroud_tvec_even2`](../math.lm2#L5353):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even2(input_nt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:31056 (tvec_even2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31056)

Источник: [lmx_stroud.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L332) · [stroud_rule.c:31089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31089) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c04d0a8f01ab0803"></a>
## `lmx_stroud_tvec_even3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nt` | `int` | [in] Число вычисляемых значений. |

**Тип результата LMX:** `@double`.

```c
double * lmx_stroud_tvec_even3 ( int nt )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_stroud_tvec_even3`](../math.lm2#L5358):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even3(input_nt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:31116 (tvec_even3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31116)

Источник: [lmx_stroud.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L333) · [stroud_rule.c:31148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31148) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_692f4b29891587f9"></a>
## `lmx_stroud_tvec_even_bracket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nt` | `int` | [in] Число вычисляемых значений. |
| `theta1` | `double` | [in] Граничные углы. (Аргумент 1 исходной группы `theta1, theta2`.) |
| `theta2` | `double` | [in] Граничные углы. (Аргумент 2 исходной группы `theta1, theta2`.) |

**Тип результата LMX:** `@double`.

```c
double * lmx_stroud_tvec_even_bracket ( int nt , double theta1 , double theta2 )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_stroud_tvec_even_bracket`](../math.lm2#L6815):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket(input_nt input_theta1 input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:31182 (tvec_even_bracket)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31182)

Источник: [lmx_stroud.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L334) · [stroud_rule.c:31219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31219) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31221)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_0422b1d89e5a14c9"></a>
## `lmx_stroud_tvec_even_bracket2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nt` | `int` | [in] Число вычисляемых значений. |
| `theta1` | `double` | [in] Граничные углы. (Аргумент 1 исходной группы `theta1, theta2`.) |
| `theta2` | `double` | [in] Граничные углы. (Аргумент 2 исходной группы `theta1, theta2`.) |

**Тип результата LMX:** `@double`.

```c
double * lmx_stroud_tvec_even_bracket2 ( int nt , double theta1 , double theta2 )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_stroud_tvec_even_bracket2`](../math.lm2#L6822):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket2(input_nt input_theta1 input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:31256 (tvec_even_bracket2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31256)

Источник: [lmx_stroud.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L335) · [stroud_rule.c:31292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31292) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31294)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_fa87ef4031b567f2"></a>
## `lmx_stroud_tvec_even_bracket3`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nt` | `int` | [in] Число вычисляемых значений. |
| `theta1` | `double` | [in] Граничные углы. (Аргумент 1 исходной группы `theta1, theta2`.) |
| `theta2` | `double` | [in] Граничные углы. (Аргумент 2 исходной группы `theta1, theta2`.) |

**Тип результата LMX:** `@double`.

```c
double * lmx_stroud_tvec_even_bracket3 ( int nt , double theta1 , double theta2 )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_stroud_tvec_even_bracket3`](../math.lm2#L6829):**

```lm2
math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket3(input_nt input_theta1 input_theta2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:31322 (tvec_even_bracket3)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31322)

Источник: [lmx_stroud.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L336) · [stroud_rule.c:31358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31358) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31360)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)


<a id="method-capi_c132bc5496d5f0bb"></a>
## `lmx_stroud_vec_lex_next`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | [in] Размер используемых vectors. |
| `base` | `int` | [in] Используемое основание. Например, BASE = 2 даст vectors из 0 и 1. |
| `a` | `int_array_parameter` | [out] Следующий vector. |
| `more` | `@int` | Состояние перебора: установить ложь перед первым вызовом; выходной флаг показывает, остались ли следующие векторы или подмножества. † |

```c
void lmx_stroud_vec_lex_next ( int dim_num , int base , int a [ ] , int * more )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_stroud_vec_lex_next`](../math.lm2#L7403):**

```lm2
math\integrate\stroud_rule\lmx_stroud_vec_lex_next(input_dim_num input_base input_a input_more)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [stroud_rule.c:31383 (vec_lex_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31383)

Источник: [lmx_stroud.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L337) · [stroud_rule.c:31438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31438) · [Quadrature.cmake:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/Quadrature.cmake#L42) · [QuadratureSymbols.cmake:2](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/cmake/QuadratureSymbols.cmake#L2) · [stroud_rule.c:31430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31430) · [stroud_rule.c:31428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31428)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)
