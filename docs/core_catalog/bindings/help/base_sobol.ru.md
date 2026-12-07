# base:sobol — справка по методам

Закреплённая версия исходников: `upstream-snapshot-2026-11-25`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_e2f2b23ce8df5e52"></a>
## `lmx_sobol_i4_bit_hi1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Измеряемый integer. N должен быть неотрицательным. Если N неположителен, I4_BIT_HI1 всегда равен 0. |

```c
int lmx_sobol_i4_bit_hi1 ( int n )
```

**Native result:** `int`.

**Пример LMX:**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(1024)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 11. Пример не запускался (NOT_RUN).

**Форма вызова [`lmx_sobol_i4_bit_hi1`](../random.lm2#L2992):**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L8) · [sobol_c99.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L84)


<a id="method-capi_4293619bb2990ed0"></a>
## `lmx_sobol_i4_bit_lo0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | [in] Измеряемый integer. N должен быть неотрицательным. |

```c
int lmx_sobol_i4_bit_lo0 ( int n )
```

**Native result:** `int`.

**Форма вызова [`lmx_sobol_i4_bit_lo0`](../random.lm2#L2997):**

```lm2
random\sobol\lmx_sobol_i4_bit_lo0(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L9) · [sobol_c99.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L153)


<a id="method-capi_21a3a5887bf50a42"></a>
## `lmx_sobol_i4_sobol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | — |
| `seed` | `@int` | — |
| `quasi` | `c.lmx_base_sobol_float_2198e14e15` | — |

```c
void lmx_sobol_i4_sobol ( int dim_num , int * seed , float quasi [ ] )
```

**Native result:** `void`.

**Форма вызова [`lmx_sobol_i4_sobol`](../random.lm2#L3066):**

```lm2
random\sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L10)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eaecd999e5c8238f"></a>
## `lmx_sobol_i4_sobol_generate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `skip` | `int` | — |

```c
float * lmx_sobol_i4_sobol_generate ( int m , int n , int skip )
```

**Native result:** `float *`.

**Форма вызова [`lmx_sobol_i4_sobol_generate`](../random.lm2#L2983):**

```lm2
random\sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L11)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bb9e7eb8ef21eb4"></a>
## `lmx_sobol_i4_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `int` | [in] Границы interval. (Аргумент 1 исходной группы `a, b`.) |
| `c` | `int` | [in] Границы interval. (Аргумент 2 исходной группы `a, b`.) |
| `seed` | `@int` | [in,out] Значение "seed", которое НЕ должно быть 0. На выходе SEED обновлён. |

```c
int lmx_sobol_i4_uniform ( int b , int c , int * seed )
```

**Native result:** `int`.

**Форма вызова [`lmx_sobol_i4_uniform`](../random.lm2#L3053):**

```lm2
random\sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L12) · [sobol_c99.c:13944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L13944) · [sobol_c99.c:13946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L13946)


<a id="method-capi_4bf5803722066863"></a>
## `lmx_sobol_i8_bit_hi1`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `c.lmx_base_sobol_long_long_int_6042f5167c` | — |

```c
int lmx_sobol_i8_bit_hi1 ( long long int n )
```

**Native result:** `int`.

**Форма вызова [`lmx_sobol_i8_bit_hi1`](../random.lm2#L2922):**

```lm2
random\sobol\lmx_sobol_i8_bit_hi1(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6aec9f78144493d4"></a>
## `lmx_sobol_i8_bit_lo0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `c.lmx_base_sobol_long_long_int_6042f5167c` | — |

```c
int lmx_sobol_i8_bit_lo0 ( long long int n )
```

**Native result:** `int`.

**Форма вызова [`lmx_sobol_i8_bit_lo0`](../random.lm2#L2927):**

```lm2
random\sobol\lmx_sobol_i8_bit_lo0(input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d89d35b53330372"></a>
## `lmx_sobol_i8_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i1` | `c.lmx_base_sobol_long_long_int_6042f5167c` | — |
| `i2` | `c.lmx_base_sobol_long_long_int_6042f5167c` | — |

```c
long long int lmx_sobol_i8_max ( long long int i1 , long long int i2 )
```

**Native result:** `long long int`.

**Форма вызова [`lmx_sobol_i8_max`](../random.lm2#L2907):**

```lm2
random\sobol\lmx_sobol_i8_max(input_i1 input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7432dabe4d0b62b"></a>
## `lmx_sobol_i8_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `i1` | `c.lmx_base_sobol_long_long_int_6042f5167c` | — |
| `i2` | `c.lmx_base_sobol_long_long_int_6042f5167c` | — |

```c
long long int lmx_sobol_i8_min ( long long int i1 , long long int i2 )
```

**Native result:** `long long int`.

**Форма вызова [`lmx_sobol_i8_min`](../random.lm2#L2913):**

```lm2
random\sobol\lmx_sobol_i8_min(input_i1 input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ecc1af41f18c7ad4"></a>
## `lmx_sobol_i8_sobol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | — |
| `seed` | `c.lmx_base_sobol_long_long_int_62532b666f` | — |
| `quasi` | `c.lmx_base_sobol_double_0738b3c8e5` | — |

```c
void lmx_sobol_i8_sobol ( int dim_num , long long int * seed , double quasi [ ] )
```

**Native result:** `void`.

**Форма вызова [`lmx_sobol_i8_sobol`](../random.lm2#L3039):**

```lm2
random\sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3d3f56dd0689856"></a>
## `lmx_sobol_i8_sobol_generate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `int` | — |
| `n` | `int` | — |
| `skip` | `int` | — |

```c
double * lmx_sobol_i8_sobol_generate ( int m , int n , int skip )
```

**Native result:** `double *`.

**Форма вызова [`lmx_sobol_i8_sobol_generate`](../random.lm2#L2970):**

```lm2
random\sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1fb22e8da2737599"></a>
## `lmx_sobol_i8_uniform`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `b` | `c.lmx_base_sobol_long_long_int_6042f5167c` | — |
| `c` | `c.lmx_base_sobol_long_long_int_6042f5167c` | — |
| `seed` | `@int` | [in,out] Значение "seed", которое НЕ должно быть 0. На выходе SEED обновлён. |

```c
long long int lmx_sobol_i8_uniform ( long long int b , long long int c , int * seed )
```

**Native result:** `long long int`.

**Форма вызова [`lmx_sobol_i8_uniform`](../random.lm2#L3011):**

```lm2
random\sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L20) · [sobol_c99.c:27989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L27989)


<a id="method-capi_ee6516435c4caafb"></a>
## `lmx_sobol_r4_nint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `float` | [in] Значение. |

```c
int lmx_sobol_r4_nint ( float x )
```

**Native result:** `int`.

**Форма вызова [`lmx_sobol_r4_nint`](../random.lm2#L2947):**

```lm2
random\sobol\lmx_sobol_r4_nint(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L22) · [sobol_c99.c:28069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28069)


<a id="method-capi_7b372a982e3c3a3b"></a>
## `lmx_sobol_r4_uniform_01`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `@int` | [in,out] Значение "seed". Обычно оно не должно быть 0. На выходе SEED обновлён. |

```c
float lmx_sobol_r4_uniform_01 ( int * seed )
```

**Native result:** `float`.

**Форма вызова [`lmx_sobol_r4_uniform_01`](../random.lm2#L3085):**

```lm2
random\sobol\lmx_sobol_r4_uniform_01(input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L23) · [sobol_c99.c:28154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28154)


<a id="method-capi_9703ea58babe1d68"></a>
## `lmx_sobol_r8_nint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `double` | [in] Значение. |

```c
int lmx_sobol_r8_nint ( double x )
```

**Native result:** `int`.

**Форма вызова [`lmx_sobol_r8_nint`](../random.lm2#L2937):**

```lm2
random\sobol\lmx_sobol_r8_nint(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L25) · [sobol_c99.c:28225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28225)


<a id="method-capi_0de5ce3d6c26ad63"></a>
## `lmx_sobol_r8_uniform_01`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `@int` | [in,out] Значение "seed". Обычно оно не должно быть 0. На выходе SEED обновлён. |

```c
double lmx_sobol_r8_uniform_01 ( int * seed )
```

**Native result:** `double`.

**Форма вызова [`lmx_sobol_r8_uniform_01`](../random.lm2#L3076):**

```lm2
random\sobol\lmx_sobol_r8_uniform_01(input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L26) · [sobol_c99.c:28310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28310)


<a id="method-capi_31fbb99a05d7ccf8"></a>
## `lmx_sobol_r8mat_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `output_filename` | `c.lmx_base_sobol_readonly_char_e1e8393f87` | [in] Имя выходного файла. |
| `m` | `int` | [in] Размерность пространства. |
| `n` | `int` | [in] количество очков. |
| `table` | `c.lmx_base_sobol_double_0738b3c8e5` | [in] Данные table. |

```c
void lmx_sobol_r8mat_write ( const char * output_filename , int m , int n , double table [ ] )
```

**Native result:** `void`.

**Форма вызова [`lmx_sobol_r8mat_write`](../random.lm2#L3026):**

```lm2
random\sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L28) · [sobol_c99.c:28374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28374) · [sobol_c99.c:28376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28376) · [sobol_c99.c:28372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28372) · [sobol_c99.c:28378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28378)


<a id="method-capi_336debb95638c716"></a>
## `lmx_sobol_tau_sobol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dim_num` | `int` | [in] Spatial dimension. Полезные ответы получаются только для значений от 1 до 13. |

```c
int lmx_sobol_tau_sobol ( int dim_num )
```

**Native result:** `int`.

**Форма вызова [`lmx_sobol_tau_sobol`](../random.lm2#L2957):**

```lm2
random\sobol\lmx_sobol_tau_sobol(input_dim_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L30) · [sobol_c99.c:28468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28468)
