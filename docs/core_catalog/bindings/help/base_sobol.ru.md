# base:sobol — справка по методам

Закреплённая версия исходников: `upstream-snapshot-2026-11-25`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_e2f2b23ce8df5e52"></a>
## `lmx_sobol_i4_bit_hi1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Измеряемый integer. N должен быть неотрицательным. Если N неположителен, I4_BIT_HI1 всегда равен 0. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_i4_bit_hi1 ( int n )
```

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(1024)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 11. Пример не запускался (NOT_RUN).

**Форма вызова [`lmx_sobol_i4_bit_hi1`](../random.lm2#L3291):**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-36)

Источник: [lmx_sobol.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L8) · [sobol_c99.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L84)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_4293619bb2990ed0"></a>
## `lmx_sobol_i4_bit_lo0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Измеряемый integer. N должен быть неотрицательным. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_i4_bit_lo0 ( int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_i4_bit_lo0`](../random.lm2#L3296):**

```lm2
random\sobol\lmx_sobol_i4_bit_lo0(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-105)

Источник: [lmx_sobol.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L9) · [sobol_c99.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L153)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_21a3a5887bf50a42"></a>
## `lmx_sobol_i4_sobol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | Размерность каждой точки последовательности Соболя с низкой невязкой распределения. † |
| `seed` | `@int` | Индекс запрашиваемой точки Соболя, обновляемый для следующего вызова; это не seed генератора случайных чисел. † |
| `quasi` | `float_array_parameter` | Выходные координаты точки Соболя: dim_num компонент. † |

```c
void lmx_sobol_i4_sobol ( int dim_num , int * seed , float quasi [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sobol_i4_sobol`](../random.lm2#L3370):**

```lm2
random\sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:28523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28523)

Источник: [lmx_sobol.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L10)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_eaecd999e5c8238f"></a>
## `lmx_sobol_i4_sobol_generate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Число координат каждой генерируемой точки Соболя. † |
| `n` | `int` | Число генерируемых точек Соболя. † |
| `skip` | `int` | Число начальных точек Соболя, пропускаемых перед генерацией набора. † |

**Тип результата LMX:** `@float`.

```c
float * lmx_sobol_i4_sobol_generate ( int m , int n , int skip )
```

**Нативный результат:** `float *`.

**Форма вызова [`lmx_sobol_i4_sobol_generate`](../random.lm2#L3281):**

```lm2
random\sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:28537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28537)

Источник: [lmx_sobol.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L11)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_1bb9e7eb8ef21eb4"></a>
## `lmx_sobol_i4_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `int` | [in] Границы interval. (Аргумент 1 исходной группы `a, b`.) |
| `c` | `int` | [in] Границы interval. (Аргумент 2 исходной группы `a, b`.) |
| `seed` | `@int` | [in,out] Значение "seed", которое НЕ должно быть 0. На выходе SEED обновлён. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_i4_uniform ( int b , int c , int * seed )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_i4_uniform`](../random.lm2#L3357):**

```lm2
random\sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:13893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13893)

Источник: [lmx_sobol.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L12) · [sobol_c99.c:13944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L13944) · [sobol_c99.c:13946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L13946)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_4bf5803722066863"></a>
## `lmx_sobol_i8_bit_hi1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `longlong` | Целое, в котором ищется старший установленный или младший нулевой бит. † |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_i8_bit_hi1 ( long long int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_i8_bit_hi1`](../random.lm2#L3323):**

```lm2
random\sobol\lmx_sobol_i8_bit_hi1(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:13991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-13991)

Источник: [lmx_sobol.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L14)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_6aec9f78144493d4"></a>
## `lmx_sobol_i8_bit_lo0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `longlong` | Целое, в котором ищется старший установленный или младший нулевой бит. † |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_i8_bit_lo0 ( long long int n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_i8_bit_lo0`](../random.lm2#L3328):**

```lm2
random\sobol\lmx_sobol_i8_bit_lo0(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:14060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-14060)

Источник: [lmx_sobol.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L15)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_5d89d35b53330372"></a>
## `lmx_sobol_i8_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i1` | `longlong` | Одно из двух целых, сравниваемых для выбора максимума или минимума. † |
| `i2` | `longlong` | Одно из двух целых, сравниваемых для выбора максимума или минимума. † |

**Тип результата LMX:** `longlong`.

```c
long long int lmx_sobol_i8_max ( long long int i1 , long long int i2 )
```

**Нативный результат:** `long long int`.

**Форма вызова [`lmx_sobol_i8_max`](../random.lm2#L3308):**

```lm2
random\sobol\lmx_sobol_i8_max(input_i1 input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:27858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27858)

Источник: [lmx_sobol.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L16)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_c7432dabe4d0b62b"></a>
## `lmx_sobol_i8_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i1` | `longlong` | Одно из двух целых, сравниваемых для выбора максимума или минимума. † |
| `i2` | `longlong` | Одно из двух целых, сравниваемых для выбора максимума или минимума. † |

**Тип результата LMX:** `longlong`.

```c
long long int lmx_sobol_i8_min ( long long int i1 , long long int i2 )
```

**Нативный результат:** `long long int`.

**Форма вызова [`lmx_sobol_i8_min`](../random.lm2#L3314):**

```lm2
random\sobol\lmx_sobol_i8_min(input_i1 input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:27897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27897)

Источник: [lmx_sobol.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L17)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_ecc1af41f18c7ad4"></a>
## `lmx_sobol_i8_sobol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | Размерность каждой точки последовательности Соболя с низкой невязкой распределения. † |
| `seed` | `@longlong` | Индекс запрашиваемой точки Соболя, обновляемый для следующего вызова; это не seed генератора случайных чисел. † |
| `quasi` | `double_array_parameter` | Выходные координаты точки Соболя: dim_num компонент. † |

```c
void lmx_sobol_i8_sobol ( int dim_num , long long int * seed , double quasi [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sobol_i8_sobol`](../random.lm2#L3383):**

```lm2
random\sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:28530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28530)

Источник: [lmx_sobol.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L18)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_a3d3f56dd0689856"></a>
## `lmx_sobol_i8_sobol_generate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | Число координат каждой генерируемой точки Соболя. † |
| `n` | `int` | Число генерируемых точек Соболя. † |
| `skip` | `int` | Число начальных точек Соболя, пропускаемых перед генерацией набора. † |

**Тип результата LMX:** `@double`.

```c
double * lmx_sobol_i8_sobol_generate ( int m , int n , int skip )
```

**Нативный результат:** `double *`.

**Форма вызова [`lmx_sobol_i8_sobol_generate`](../random.lm2#L3268):**

```lm2
random\sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:28546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28546)

Источник: [lmx_sobol.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L19)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_1fb22e8da2737599"></a>
## `lmx_sobol_i8_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `longlong` | Один конец включительного диапазона генерируемого псевдослучайного целого; концы могут быть заданы в любом порядке. † |
| `c` | `longlong` | Один конец включительного диапазона генерируемого псевдослучайного целого; концы могут быть заданы в любом порядке. † |
| `seed` | `@int` | [in,out] Значение "seed", которое НЕ должно быть 0. На выходе SEED обновлён. |

**Тип результата LMX:** `longlong`.

```c
long long int lmx_sobol_i8_uniform ( long long int b , long long int c , int * seed )
```

**Нативный результат:** `long long int`.

**Форма вызова [`lmx_sobol_i8_uniform`](../random.lm2#L3397):**

```lm2
random\sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:27936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-27936)

Источник: [lmx_sobol.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L20) · [sobol_c99.c:27989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L27989)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_ee6516435c4caafb"></a>
## `lmx_sobol_r4_nint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | [in] Значение. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_r4_nint ( float x )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_r4_nint`](../random.lm2#L3245):**

```lm2
random\sobol\lmx_sobol_r4_nint(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:28034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28034)

Источник: [lmx_sobol.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L22) · [sobol_c99.c:28069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28069)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_7b372a982e3c3a3b"></a>
## `lmx_sobol_r4_uniform_01`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `@int` | [in,out] Значение "seed". Обычно оно не должно быть 0. На выходе SEED обновлён. |

**Тип результата LMX:** `float`.

```c
float lmx_sobol_r4_uniform_01 ( int * seed )
```

**Нативный результат:** `float`.

**Форма вызова [`lmx_sobol_r4_uniform_01`](../random.lm2#L3418):**

```lm2
random\sobol\lmx_sobol_r4_uniform_01(input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:28089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28089)

Источник: [lmx_sobol.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L23) · [sobol_c99.c:28154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28154)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_9703ea58babe1d68"></a>
## `lmx_sobol_r8_nint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | [in] Значение. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_r8_nint ( double x )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_r8_nint`](../random.lm2#L3235):**

```lm2
random\sobol\lmx_sobol_r8_nint(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:28190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28190)

Источник: [lmx_sobol.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L25) · [sobol_c99.c:28225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28225)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_0de5ce3d6c26ad63"></a>
## `lmx_sobol_r8_uniform_01`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `@int` | [in,out] Значение "seed". Обычно оно не должно быть 0. На выходе SEED обновлён. |

**Тип результата LMX:** `double`.

```c
double lmx_sobol_r8_uniform_01 ( int * seed )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_sobol_r8_uniform_01`](../random.lm2#L3408):**

```lm2
random\sobol\lmx_sobol_r8_uniform_01(input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:28245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28245)

Источник: [lmx_sobol.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L26) · [sobol_c99.c:28310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28310)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Непрерывное равномерное распределение](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%BF%D1%80%D0%B5%D1%80%D1%8B%D0%B2%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D0%B2%D0%BD%D0%BE%D0%BC%D0%B5%D1%80%D0%BD%D0%BE%D0%B5_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%B5%D0%B4%D0%B5%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_31fbb99a05d7ccf8"></a>
## `lmx_sobol_r8mat_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output_filename` | `const_char_ptr` | [in] Имя выходного файла. |
| `m` | `int` | [in] Размерность пространства. |
| `n` | `int` | [in] количество очков. |
| `table` | `double_array_parameter` | [in] Данные table. |

```c
void lmx_sobol_r8mat_write ( const char * output_filename , int m , int n , double table [ ] )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_sobol_r8mat_write`](../random.lm2#L3343):**

```lm2
random\sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:28346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28346)

Источник: [lmx_sobol.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L28) · [sobol_c99.c:28374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28374) · [sobol_c99.c:28376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28376) · [sobol_c99.c:28372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28372) · [sobol_c99.c:28378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28378)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_336debb95638c716"></a>
## `lmx_sobol_tau_sobol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | [in] Spatial dimension. Полезные ответы получаются только для значений от 1 до 13. |

**Тип результата LMX:** `int`.

```c
int lmx_sobol_tau_sobol ( int dim_num )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_sobol_tau_sobol`](../random.lm2#L3255):**

```lm2
random\sobol\lmx_sobol_tau_sobol(input_dim_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sobol_c99.c:28398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=ru#line-28398)

Источник: [lmx_sobol.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L30) · [sobol_c99.c:28468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28468)

**По теме:** [DevDocs: Псевдослучайные числа: справочник C](https://devdocs.io/c/numeric/random) · [Википедия: Sobol sequence (англ.)](https://en.wikipedia.org/wiki/Sobol_sequence) · [Википедия: Последовательность с низким расхождением](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%81%D0%BB%D0%B5%D0%B4%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D1%81_%D0%BD%D0%B8%D0%B7%D0%BA%D0%B8%D0%BC_%D1%80%D0%B0%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%D0%BC) · [Исходники автора: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)
