# base:sobol — справка по методам

Закреплённая версия исходников: `upstream-snapshot-2026-11-25`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_e2f2b23ce8df5e52"></a>
## `lmx_sobol_i4_bit_hi1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sobol_i4_bit_hi1 ( int n )
```

**Native result:** `int`.

**Пример LMX:**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(1024)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 11. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L8)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4293619bb2990ed0"></a>
## `lmx_sobol_i4_bit_lo0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sobol_i4_bit_lo0 ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i4_bit_lo0(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L9)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21a3a5887bf50a42"></a>
## `lmx_sobol_i4_sobol`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dim_num` | `int` | Параметр исходного C-объявления. |
| `seed` | `int *` | Параметр исходного C-объявления. |
| `quasi` | `float [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sobol_i4_sobol ( int dim_num , int * seed , float quasi [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i4_sobol(dim_num := input_dim_num; seed := input_seed; quasi := input_quasi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L10)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eaecd999e5c8238f"></a>
## `lmx_sobol_i4_sobol_generate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `skip` | `int` | Параметр исходного C-объявления. |

```c
float * lmx_sobol_i4_sobol_generate ( int m , int n , int skip )
```

**Native result:** `float *`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i4_sobol_generate(m := input_m; n := input_n; skip := input_skip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L11)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bb9e7eb8ef21eb4"></a>
## `lmx_sobol_i4_uniform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `int` | Параметр исходного C-объявления. |
| `c` | `int` | Параметр исходного C-объявления. |
| `seed` | `int *` | Параметр исходного C-объявления. |

```c
int lmx_sobol_i4_uniform ( int b , int c , int * seed )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i4_uniform(b := input_b; c := input_c; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4bf5803722066863"></a>
## `lmx_sobol_i8_bit_hi1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `long long int` | Параметр исходного C-объявления. |

```c
int lmx_sobol_i8_bit_hi1 ( long long int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i8_bit_hi1(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6aec9f78144493d4"></a>
## `lmx_sobol_i8_bit_lo0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `long long int` | Параметр исходного C-объявления. |

```c
int lmx_sobol_i8_bit_lo0 ( long long int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i8_bit_lo0(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d89d35b53330372"></a>
## `lmx_sobol_i8_max`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i1` | `long long int` | Параметр исходного C-объявления. |
| `i2` | `long long int` | Параметр исходного C-объявления. |

```c
long long int lmx_sobol_i8_max ( long long int i1 , long long int i2 )
```

**Native result:** `long long int`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i8_max(i1 := input_i1; i2 := input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7432dabe4d0b62b"></a>
## `lmx_sobol_i8_min`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i1` | `long long int` | Параметр исходного C-объявления. |
| `i2` | `long long int` | Параметр исходного C-объявления. |

```c
long long int lmx_sobol_i8_min ( long long int i1 , long long int i2 )
```

**Native result:** `long long int`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i8_min(i1 := input_i1; i2 := input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ecc1af41f18c7ad4"></a>
## `lmx_sobol_i8_sobol`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dim_num` | `int` | Параметр исходного C-объявления. |
| `seed` | `long long int *` | Параметр исходного C-объявления. |
| `quasi` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sobol_i8_sobol ( int dim_num , long long int * seed , double quasi [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i8_sobol(dim_num := input_dim_num; seed := input_seed; quasi := input_quasi)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3d3f56dd0689856"></a>
## `lmx_sobol_i8_sobol_generate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `skip` | `int` | Параметр исходного C-объявления. |

```c
double * lmx_sobol_i8_sobol_generate ( int m , int n , int skip )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i8_sobol_generate(m := input_m; n := input_n; skip := input_skip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1fb22e8da2737599"></a>
## `lmx_sobol_i8_uniform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `b` | `long long int` | Параметр исходного C-объявления. |
| `c` | `long long int` | Параметр исходного C-объявления. |
| `seed` | `int *` | Параметр исходного C-объявления. |

```c
long long int lmx_sobol_i8_uniform ( long long int b , long long int c , int * seed )
```

**Native result:** `long long int`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_i8_uniform(b := input_b; c := input_c; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee6516435c4caafb"></a>
## `lmx_sobol_r4_nint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `float` | Параметр исходного C-объявления. |

```c
int lmx_sobol_r4_nint ( float x )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_r4_nint(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b372a982e3c3a3b"></a>
## `lmx_sobol_r4_uniform_01`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `seed` | `int *` | Параметр исходного C-объявления. |

```c
float lmx_sobol_r4_uniform_01 ( int * seed )
```

**Native result:** `float`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_r4_uniform_01(seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9703ea58babe1d68"></a>
## `lmx_sobol_r8_nint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `double` | Параметр исходного C-объявления. |

```c
int lmx_sobol_r8_nint ( double x )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_r8_nint(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0de5ce3d6c26ad63"></a>
## `lmx_sobol_r8_uniform_01`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `seed` | `int *` | Параметр исходного C-объявления. |

```c
double lmx_sobol_r8_uniform_01 ( int * seed )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_r8_uniform_01(seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31fbb99a05d7ccf8"></a>
## `lmx_sobol_r8mat_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `output_filename` | `const char *` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `table` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sobol_r8mat_write ( const char * output_filename , int m , int n , double table [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_r8mat_write(output_filename := input_output_filename; m := input_m; n := input_n; table := input_table)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_336debb95638c716"></a>
## `lmx_sobol_tau_sobol`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dim_num` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sobol_tau_sobol ( int dim_num )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
random\sobol\lmx_sobol_tau_sobol(dim_num := input_dim_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sobol.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
