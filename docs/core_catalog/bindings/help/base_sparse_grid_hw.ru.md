# base:sparse_grid_hw — справка по методам

Закреплённая версия исходников: `upstream-snapshot-2026-11-25`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_fa156a7169e8f8e5"></a>
## `lmx_sparse_cc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_cc ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cc(n := input_n; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L11)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3f328afa80aba66f"></a>
## `lmx_sparse_cce_order`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_cce_order ( int l )
```

**Native result:** `int`.

**Пример LMX:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cce_order(3)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 5. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_cce_order(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L8)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0bb0caf1568caef1"></a>
## `lmx_sparse_ccl_order`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_ccl_order ( int l )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L9)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a03526b6db4d8f63"></a>
## `lmx_sparse_ccs_order`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_ccs_order ( int l )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_ccs_order(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L10)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9a08dbbd164a0cd"></a>
## `lmx_sparse_fn_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `int` | Параметр исходного C-объявления. |

```c
double lmx_sparse_fn_integral ( int d )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_integral(d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_243072d639cc1dc5"></a>
## `lmx_sparse_fn_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |

```c
double * lmx_sparse_fn_value ( int d , int n , double x [ ] )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fn_value(d := input_d; n := input_n; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f5494d257c69f42e"></a>
## `lmx_sparse_fu_integral`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `int` | Параметр исходного C-объявления. |

```c
double lmx_sparse_fu_integral ( int d )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_integral(d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L14)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f034acd3ce33d027"></a>
## `lmx_sparse_fu_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |

```c
double * lmx_sparse_fu_value ( int d , int n , double x [ ] )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_fu_value(d := input_d; n := input_n; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L15)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_825e28996303e99b"></a>
## `lmx_sparse_get_seq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `int` | Параметр исходного C-объявления. |
| `norm` | `int` | Параметр исходного C-объявления. |
| `seq_num` | `int` | Параметр исходного C-объявления. |

```c
int * lmx_sparse_get_seq ( int d , int norm , int seq_num )
```

**Native result:** `int *`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_get_seq(d := input_d; norm := input_norm; seq_num := input_seq_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L16)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_054f664d7cc7334b"></a>
## `lmx_sparse_gqn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_gqn ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn(n := input_n; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae2124eb7d074bc9"></a>
## `lmx_sparse_gqn2_order`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_gqn2_order ( int l )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn2_order(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f71b55cd3e6f56bf"></a>
## `lmx_sparse_gqn_order`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_gqn_order ( int l )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqn_order(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_71a0683b022c6735"></a>
## `lmx_sparse_gqu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_gqu ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu(n := input_n; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bdbbee1ccb7cb112"></a>
## `lmx_sparse_gqu_order`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_gqu_order ( int l )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_gqu_order(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_32d2ef686613e5ab"></a>
## `lmx_sparse_i4_choose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_i4_choose ( int n , int k )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_choose(n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a4ebd4d5476d844"></a>
## `lmx_sparse_i4_factorial2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_i4_factorial2 ( int n )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_factorial2(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1098ad99975f5bd"></a>
## `lmx_sparse_i4_max`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i1` | `int` | Параметр исходного C-объявления. |
| `i2` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_i4_max ( int i1 , int i2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_max(i1 := input_i1; i2 := input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35f0ec3f3cabee4a"></a>
## `lmx_sparse_i4_min`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i1` | `int` | Параметр исходного C-объявления. |
| `i2` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_i4_min ( int i1 , int i2 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_min(i1 := input_i1; i2 := input_i2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af88064caed3e68e"></a>
## `lmx_sparse_i4_mop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_i4_mop ( int i )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_mop(i := input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2d8ab7c06fde24b"></a>
## `lmx_sparse_i4_power`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i` | `int` | Параметр исходного C-объявления. |
| `j` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_i4_power ( int i , int j )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4_power(i := input_i; j := input_j)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b748b42163c8afa5"></a>
## `lmx_sparse_i4mat_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_sparse_i4mat_print ( int m , int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print(m := input_m; n := input_n; a := input_a; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b34539324294eec9"></a>
## `lmx_sparse_i4mat_print_some`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |
| `ilo` | `int` | Параметр исходного C-объявления. |
| `jlo` | `int` | Параметр исходного C-объявления. |
| `ihi` | `int` | Параметр исходного C-объявления. |
| `jhi` | `int` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_sparse_i4mat_print_some ( int m , int n , int a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print_some(m := input_m; n := input_n; a := input_a; ilo := input_ilo; jlo := input_jlo; ihi := input_ihi; jhi := input_jhi; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d0abb9cdf9922b3"></a>
## `lmx_sparse_i4vec_cum0_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |

```c
int * lmx_sparse_i4vec_cum0_new ( int n , int a [ ] )
```

**Native result:** `int *`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_cum0_new(n := input_n; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23a5d0bfa4e94e7d"></a>
## `lmx_sparse_i4vec_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_sparse_i4vec_print ( int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_print(n := input_n; a := input_a; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c206b04bde242206"></a>
## `lmx_sparse_i4vec_product`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |

```c
int lmx_sparse_i4vec_product ( int n , int a [ ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_product(n := input_n; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc74f509b3ff66a9"></a>
## `lmx_sparse_i4vec_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |

```c
int lmx_sparse_i4vec_sum ( int n , int a [ ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_sum(n := input_n; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39df382874b79cad"></a>
## `lmx_sparse_i4vec_transpose_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `int [ ]` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_sparse_i4vec_transpose_print ( int n , int a [ ] , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_i4vec_transpose_print(n := input_n; a := input_a; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1aab498d4e8cea6"></a>
## `lmx_sparse_kpn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_kpn ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn(n := input_n; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f756b6934fee4c63"></a>
## `lmx_sparse_kpn_order`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_kpn_order ( int l )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpn_order(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de3c2cb2f132d4a4"></a>
## `lmx_sparse_kpu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_kpu ( int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu(n := input_n; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_36c3d264245cd136"></a>
## `lmx_sparse_kpu_order`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_kpu_order ( int l )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_kpu_order(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_131b799265049547"></a>
## `lmx_sparse_num_seq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_num_seq ( int n , int k )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_num_seq(n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ef60fba332a9c76"></a>
## `lmx_sparse_nwspgr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule` | `void ( int n , double x [ ] , double w [ ] )` | Параметр исходного C-объявления. |
| `rule_order` | `int ( int l )` | Параметр исходного C-объявления. |
| `dim` | `int` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `r_size` | `int` | Параметр исходного C-объявления. |
| `s_size` | `int *` | Параметр исходного C-объявления. |
| `nodes` | `double [ ]` | Параметр исходного C-объявления. |
| `weights` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_nwspgr ( void rule ( int n , double x [ ] , double w [ ] ) , int rule_order ( int l ) , int dim , int k , int r_size , int * s_size , double nodes [ ] , double weights [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr(rule := input_rule; rule_order := input_rule_order; dim := input_dim; k := input_k; r_size := input_r_size; s_size := input_s_size; nodes := input_nodes; weights := input_weights)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40334215c1498655"></a>
## `lmx_sparse_nwspgr_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rule_order` | `int ( int l )` | Параметр исходного C-объявления. |
| `dim` | `int` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |

```c
int lmx_sparse_nwspgr_size ( int rule_order ( int l ) , int dim , int k )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(rule_order := input_rule_order; dim := input_dim; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d71ee1acfcfe636"></a>
## `lmx_sparse_quad_rule_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_sparse_quad_rule_print ( int m , int n , double x [ ] , double w [ ] , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_quad_rule_print(m := input_m; n := input_n; x := input_x; w := input_w; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dfc10c309502fbe4"></a>
## `lmx_sparse_r8_uniform_01`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `seed` | `int *` | Параметр исходного C-объявления. |

```c
double lmx_sparse_r8_uniform_01 ( int * seed )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8_uniform_01(seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dded2b400a27c4fb"></a>
## `lmx_sparse_r8cvv_offset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `nr` | `int [ ]` | Параметр исходного C-объявления. |

```c
int * lmx_sparse_r8cvv_offset ( int m , int nr [ ] )
```

**Native result:** `int *`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_offset(m := input_m; nr := input_nr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7e47b9e7be4a1b6"></a>
## `lmx_sparse_r8cvv_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mn` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `roff` | `int [ ]` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_sparse_r8cvv_print ( int mn , double a [ ] , int m , int roff [ ] , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_print(mn := input_mn; a := input_a; m := input_m; roff := input_roff; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d6e703a8830ddf7"></a>
## `lmx_sparse_r8cvv_rget_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mn` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `roff` | `int [ ]` | Параметр исходного C-объявления. |
| `i` | `int` | Параметр исходного C-объявления. |

```c
double * lmx_sparse_r8cvv_rget_new ( int mn , double a [ ] , int m , int roff [ ] , int i )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rget_new(mn := input_mn; a := input_a; m := input_m; roff := input_roff; i := input_i)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_87e59a5c74bba415"></a>
## `lmx_sparse_r8cvv_rset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mn` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `roff` | `int [ ]` | Параметр исходного C-объявления. |
| `i` | `int` | Параметр исходного C-объявления. |
| `ai` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_r8cvv_rset ( int mn , double a [ ] , int m , int roff [ ] , int i , double ai [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rset(mn := input_mn; a := input_a; m := input_m; roff := input_roff; i := input_i; ai := input_ai)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d69cc6c96f475a19"></a>
## `lmx_sparse_r8mat_normal_01_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `seed` | `int *` | Параметр исходного C-объявления. |

```c
double * lmx_sparse_r8mat_normal_01_new ( int m , int n , int * seed )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_normal_01_new(m := input_m; n := input_n; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a168f806e29c712"></a>
## `lmx_sparse_r8mat_transpose_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_sparse_r8mat_transpose_print ( int m , int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print(m := input_m; n := input_n; a := input_a; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26cf9f010176a88f"></a>
## `lmx_sparse_r8mat_transpose_print_some`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |
| `ilo` | `int` | Параметр исходного C-объявления. |
| `jlo` | `int` | Параметр исходного C-объявления. |
| `ihi` | `int` | Параметр исходного C-объявления. |
| `jhi` | `int` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_sparse_r8mat_transpose_print_some ( int m , int n , double a [ ] , int ilo , int jlo , int ihi , int jhi , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print_some(m := input_m; n := input_n; a := input_a; ilo := input_ilo; jlo := input_jlo; ihi := input_ihi; jhi := input_jhi; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79507666fe5f37b4"></a>
## `lmx_sparse_r8mat_uniform_01_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `seed` | `int *` | Параметр исходного C-объявления. |

```c
double * lmx_sparse_r8mat_uniform_01_new ( int m , int n , int * seed )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8mat_uniform_01_new(m := input_m; n := input_n; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d856230c5e48b71"></a>
## `lmx_sparse_r8vec_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a1` | `double [ ]` | Параметр исходного C-объявления. |
| `a2` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_r8vec_copy ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_copy(n := input_n; a1 := input_a1; a2 := input_a2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70a197e5934a0973"></a>
## `lmx_sparse_r8vec_direct_product`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `factor_index` | `int` | Параметр исходного C-объявления. |
| `factor_order` | `int` | Параметр исходного C-объявления. |
| `factor_value` | `double [ ]` | Параметр исходного C-объявления. |
| `factor_num` | `int` | Параметр исходного C-объявления. |
| `point_num` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_r8vec_direct_product ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double x [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product(factor_index := input_factor_index; factor_order := input_factor_order; factor_value := input_factor_value; factor_num := input_factor_num; point_num := input_point_num; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c51bfc183c00966c"></a>
## `lmx_sparse_r8vec_direct_product2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `factor_index` | `int` | Параметр исходного C-объявления. |
| `factor_order` | `int` | Параметр исходного C-объявления. |
| `factor_value` | `double [ ]` | Параметр исходного C-объявления. |
| `factor_num` | `int` | Параметр исходного C-объявления. |
| `point_num` | `int` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_r8vec_direct_product2 ( int factor_index , int factor_order , double factor_value [ ] , int factor_num , int point_num , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product2(factor_index := input_factor_index; factor_order := input_factor_order; factor_value := input_factor_value; factor_num := input_factor_num; point_num := input_point_num; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ac12f74d9bc8647"></a>
## `lmx_sparse_r8vec_dot_product`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a1` | `double [ ]` | Параметр исходного C-объявления. |
| `a2` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_sparse_r8vec_dot_product ( int n , double a1 [ ] , double a2 [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_dot_product(n := input_n; a1 := input_a1; a2 := input_a2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df9e8b5ad8dfe5d4"></a>
## `lmx_sparse_r8vec_normal_01_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `seed` | `int *` | Параметр исходного C-объявления. |

```c
double * lmx_sparse_r8vec_normal_01_new ( int n , int * seed )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_normal_01_new(n := input_n; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59e36911b4825f45"></a>
## `lmx_sparse_r8vec_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_sparse_r8vec_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_print(n := input_n; a := input_a; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e1fc2a0f21cba3a"></a>
## `lmx_sparse_r8vec_sum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |

```c
double lmx_sparse_r8vec_sum ( int n , double a [ ] )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_sum(n := input_n; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c275a9d34f8ccf4a"></a>
## `lmx_sparse_r8vec_transpose_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `a` | `double [ ]` | Параметр исходного C-объявления. |
| `title` | `char *` | Параметр исходного C-объявления. |

```c
void lmx_sparse_r8vec_transpose_print ( int n , double a [ ] , char * title )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_transpose_print(n := input_n; a := input_a; title := input_title)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b451e74d53563739"></a>
## `lmx_sparse_r8vec_uniform_01_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `seed` | `int *` | Параметр исходного C-объявления. |

```c
double * lmx_sparse_r8vec_uniform_01_new ( int n , int * seed )
```

**Native result:** `double *`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_r8vec_uniform_01_new(n := input_n; seed := input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9402640310133f9"></a>
## `lmx_sparse_rule_adjust`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `double` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |
| `c` | `double` | Параметр исходного C-объявления. |
| `d` | `double` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_rule_adjust ( double a , double b , double c , double d , int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_adjust(a := input_a; b := input_b; c := input_c; d := input_d; n := input_n; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f9361a2476db9801"></a>
## `lmx_sparse_rule_sort`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `x` | `double [ ]` | Параметр исходного C-объявления. |
| `w` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_rule_sort ( int m , int n , double x [ ] , double w [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_rule_sort(m := input_m; n := input_n; x := input_x; w := input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e76b0db8c0f4d12"></a>
## `lmx_sparse_sort_heap_external`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |
| `indx` | `int *` | Параметр исходного C-объявления. |
| `i` | `int *` | Параметр исходного C-объявления. |
| `j` | `int *` | Параметр исходного C-объявления. |
| `isgn` | `int` | Параметр исходного C-объявления. |

```c
void lmx_sparse_sort_heap_external ( int n , int * indx , int * i , int * j , int isgn )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_sort_heap_external(n := input_n; indx := input_indx; i := input_i; j := input_j; isgn := input_isgn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aef59598771a4dfc"></a>
## `lmx_sparse_symmetric_sparse_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nr` | `int` | Параметр исходного C-объявления. |
| `dim` | `int` | Параметр исходного C-объявления. |
| `nodes` | `double [ ]` | Параметр исходного C-объявления. |
| `x0` | `double` | Параметр исходного C-объявления. |

```c
int lmx_sparse_symmetric_sparse_size ( int nr , int dim , double nodes [ ] , double x0 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_symmetric_sparse_size(nr := input_nr; dim := input_dim; nodes := input_nodes; x0 := input_x0)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e10068388e92b71"></a>
## `lmx_sparse_tensor_product`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `int` | Параметр исходного C-объявления. |
| `order1d` | `int [ ]` | Параметр исходного C-объявления. |
| `n1d` | `int` | Параметр исходного C-объявления. |
| `x1d` | `double [ ]` | Параметр исходного C-объявления. |
| `w1d` | `double [ ]` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `xnd` | `double [ ]` | Параметр исходного C-объявления. |
| `wnd` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_tensor_product ( int d , int order1d [ ] , int n1d , double x1d [ ] , double w1d [ ] , int n , double xnd [ ] , double wnd [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product(d := input_d; order1d := input_order1d; n1d := input_n1d; x1d := input_x1d; w1d := input_w1d; n := input_n; xnd := input_xnd; wnd := input_wnd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05de92f1b3ab9f8d"></a>
## `lmx_sparse_tensor_product_cell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nc` | `int` | Параметр исходного C-объявления. |
| `xc` | `double [ ]` | Параметр исходного C-объявления. |
| `wc` | `double [ ]` | Параметр исходного C-объявления. |
| `dim` | `int` | Параметр исходного C-объявления. |
| `nr` | `int [ ]` | Параметр исходного C-объявления. |
| `roff` | `int [ ]` | Параметр исходного C-объявления. |
| `np` | `int` | Параметр исходного C-объявления. |
| `xp` | `double [ ]` | Параметр исходного C-объявления. |
| `wp` | `double [ ]` | Параметр исходного C-объявления. |

```c
void lmx_sparse_tensor_product_cell ( int nc , double xc [ ] , double wc [ ] , int dim , int nr [ ] , int roff [ ] , int np , double xp [ ] , double wp [ ] )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
math\integrate\sparse_grid_hw\lmx_sparse_tensor_product_cell(nc := input_nc; xc := input_xc; wc := input_wc; dim := input_dim; nr := input_nr; roff := input_roff; np := input_np; xp := input_xp; wp := input_wp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_sparse_grid_hw.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
