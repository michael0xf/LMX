# bundles_extra:ea_libc — справка по методам

Закреплённая версия исходников: `snapshot 6f23cc0848d1`. Лицензия: MIT AND BSD-2-Clause AND BSD-3-Clause AND ISC AND TCL.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_611d815c6d5a9e84"></a>
## `lmx_ea_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `int` | — |

```c
int lmx_ea_abs ( int value )
```

**Native result:** `int`.

**Пример LMX:**

```lm2
math\ea_libc\lmx_ea_abs(-17)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 17. Пример не запускался (NOT_RUN).

**Форма вызова [`lmx_ea_abs`](../math.lm2#L1388):**

```lm2
math\ea_libc\lmx_ea_abs(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_582f7d6d42446691"></a>
## `lmx_ea_bsearch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `c.lmx_bundles_extra_ea_libc_readonly_void_977e1835b1` | — |
| `base` | `c.lmx_bundles_extra_ea_libc_readonly_void_977e1835b1` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |
| `compare` | `c.lmx_bundles_extra_ea_libc_int_readonly_void_readonly_void_bdd57819e8` | — |

```c
void * lmx_ea_bsearch ( const void * key , const void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `void *`.

**Форма вызова [`lmx_ea_bsearch`](../seq.lm2#L1945):**

```lm2
seq\ea_libc\lmx_ea_bsearch(input_key input_base input_count input_size input_compare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d19b0ee2943cd26"></a>
## `lmx_ea_calloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `count` | `size_t` | — |
| `size` | `size_t` | — |

```c
void * lmx_ea_calloc ( size_t count , size_t size )
```

**Native result:** `void *`.

**Форма вызова [`lmx_ea_calloc`](../os.lm2#L3685):**

```lm2
os\memory\ea_libc\lmx_ea_calloc(input_count input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a9c6b5ec7388ce2"></a>
## `lmx_ea_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `int` | — |
| `b` | `int` | — |

```c
div_t lmx_ea_div ( int a , int b )
```

**Native result:** `div_t`.

**Форма вызова [`lmx_ea_div`](../math.lm2#L1379):**

```lm2
math\ea_libc\lmx_ea_div(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81358cc9833f4734"></a>
## `lmx_ea_fabs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `double` | — |

```c
double lmx_ea_fabs ( double value )
```

**Native result:** `double`.

**Форма вызова [`lmx_ea_fabs`](../math.lm2#L1357):**

```lm2
math\ea_libc\lmx_ea_fabs(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_deabe52783243778"></a>
## `lmx_ea_fabsf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `float` | — |

```c
float lmx_ea_fabsf ( float value )
```

**Native result:** `float`.

**Форма вызова [`lmx_ea_fabsf`](../math.lm2#L1367):**

```lm2
math\ea_libc\lmx_ea_fabsf(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f11f474f4e7dff2e"></a>
## `lmx_ea_fls`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `int` | — |

```c
int lmx_ea_fls ( int value )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_fls`](../math.lm2#L1393):**

```lm2
math\ea_libc\lmx_ea_fls(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d108501493de904"></a>
## `lmx_ea_flsl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.long` | — |

```c
int lmx_ea_flsl ( long value )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_flsl`](../math.lm2#L1347):**

```lm2
math\ea_libc\lmx_ea_flsl(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e92da7a5a91c5453"></a>
## `lmx_ea_flsll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.lmx_bundles_extra_ea_libc_long_long_83c60dc631` | — |

```c
int lmx_ea_flsll ( long long value )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_flsll`](../math.lm2#L1317):**

```lm2
math\ea_libc\lmx_ea_flsll(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5469bac945ea6632"></a>
## `lmx_ea_heapsort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |
| `compare` | `c.lmx_bundles_extra_ea_libc_int_readonly_void_readonly_void_bdd57819e8` | — |

```c
int lmx_ea_heapsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_heapsort`](../seq.lm2#L1961):**

```lm2
seq\ea_libc\lmx_ea_heapsort(input_base input_count input_size input_compare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c1457398634b472"></a>
## `lmx_ea_heapsort_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |
| `context` | `@` | — |
| `compare` | `c.lmx_bundles_extra_ea_libc_int_void_readonly_void_readonly_void_23ac475e4e` | — |

```c
int lmx_ea_heapsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_heapsort_r`](../seq.lm2#L1993):**

```lm2
seq\ea_libc\lmx_ea_heapsort_r(input_base input_count input_size input_context input_compare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2948e57fe591eb2"></a>
## `lmx_ea_imaxabs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.intmax_t` | — |

```c
intmax_t lmx_ea_imaxabs ( intmax_t value )
```

**Native result:** `intmax_t`.

**Форма вызова [`lmx_ea_imaxabs`](../math.lm2#L1287):**

```lm2
math\ea_libc\lmx_ea_imaxabs(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_23d06dff8a7bf394"></a>
## `lmx_ea_imaxdiv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.intmax_t` | — |
| `b` | `c.intmax_t` | — |

```c
imaxdiv_t lmx_ea_imaxdiv ( intmax_t a , intmax_t b )
```

**Native result:** `imaxdiv_t`.

**Форма вызова [`lmx_ea_imaxdiv`](../math.lm2#L1278):**

```lm2
math\ea_libc\lmx_ea_imaxdiv(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5bc4b24504078cb"></a>
## `lmx_ea_isalnum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_isalnum ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_isalnum`](../text.lm2#L1307):**

```lm2
text\ea_libc\lmx_ea_isalnum(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L18)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b4535afa504ce1c"></a>
## `lmx_ea_isalpha`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_isalpha ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_isalpha`](../text.lm2#L1312):**

```lm2
text\ea_libc\lmx_ea_isalpha(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L19)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd2e82028847f303"></a>
## `lmx_ea_isascii`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_isascii ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_isascii`](../text.lm2#L1317):**

```lm2
text\ea_libc\lmx_ea_isascii(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_387a25d37a5c0768"></a>
## `lmx_ea_isblank`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_isblank ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_isblank`](../text.lm2#L1322):**

```lm2
text\ea_libc\lmx_ea_isblank(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L21)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68c5efc446c2355c"></a>
## `lmx_ea_iscntrl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_iscntrl ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iscntrl`](../text.lm2#L1327):**

```lm2
text\ea_libc\lmx_ea_iscntrl(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a2aed75c5c48fc4"></a>
## `lmx_ea_isdigit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_isdigit ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_isdigit`](../text.lm2#L1332):**

```lm2
text\ea_libc\lmx_ea_isdigit(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L23)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88d2a49b6601dc3d"></a>
## `lmx_ea_isgraph`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_isgraph ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_isgraph`](../text.lm2#L1337):**

```lm2
text\ea_libc\lmx_ea_isgraph(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L24)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dae5ed49158f2718"></a>
## `lmx_ea_islower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_islower ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_islower`](../text.lm2#L1342):**

```lm2
text\ea_libc\lmx_ea_islower(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_444249b92f83877b"></a>
## `lmx_ea_isprint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_isprint ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_isprint`](../text.lm2#L1347):**

```lm2
text\ea_libc\lmx_ea_isprint(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4837bc69ae28d6db"></a>
## `lmx_ea_ispunct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_ispunct ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_ispunct`](../text.lm2#L1352):**

```lm2
text\ea_libc\lmx_ea_ispunct(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70b7e7aaec43040c"></a>
## `lmx_ea_isspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_isspace ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_isspace`](../text.lm2#L1357):**

```lm2
text\ea_libc\lmx_ea_isspace(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c06fee2119988cf1"></a>
## `lmx_ea_isupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_isupper ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_isupper`](../text.lm2#L1362):**

```lm2
text\ea_libc\lmx_ea_isupper(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6eeefe0602ba068d"></a>
## `lmx_ea_iswalnum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswalnum ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswalnum`](../text.lm2#L8489):**

```lm2
text\unicode\ea_libc\lmx_ea_iswalnum(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_948646d5de508299"></a>
## `lmx_ea_iswalpha`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswalpha ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswalpha`](../text.lm2#L8494):**

```lm2
text\unicode\ea_libc\lmx_ea_iswalpha(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6962c9adda983a8a"></a>
## `lmx_ea_iswblank`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswblank ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswblank`](../text.lm2#L8499):**

```lm2
text\unicode\ea_libc\lmx_ea_iswblank(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c4d278fdc6084fe"></a>
## `lmx_ea_iswcntrl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswcntrl ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswcntrl`](../text.lm2#L8504):**

```lm2
text\unicode\ea_libc\lmx_ea_iswcntrl(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_925fe7e90e803d0c"></a>
## `lmx_ea_iswdigit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswdigit ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswdigit`](../text.lm2#L8509):**

```lm2
text\unicode\ea_libc\lmx_ea_iswdigit(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2807173db2507c60"></a>
## `lmx_ea_iswgraph`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswgraph ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswgraph`](../text.lm2#L8514):**

```lm2
text\unicode\ea_libc\lmx_ea_iswgraph(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d928da308b2070e"></a>
## `lmx_ea_iswlower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswlower ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswlower`](../text.lm2#L8519):**

```lm2
text\unicode\ea_libc\lmx_ea_iswlower(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1829053fbb0edc07"></a>
## `lmx_ea_iswprint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswprint ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswprint`](../text.lm2#L8524):**

```lm2
text\unicode\ea_libc\lmx_ea_iswprint(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_324696f2076e537b"></a>
## `lmx_ea_iswpunct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswpunct ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswpunct`](../text.lm2#L8529):**

```lm2
text\unicode\ea_libc\lmx_ea_iswpunct(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c343c25b57e928b5"></a>
## `lmx_ea_iswspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswspace ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswspace`](../text.lm2#L8534):**

```lm2
text\unicode\ea_libc\lmx_ea_iswspace(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_882686ad9b257eb6"></a>
## `lmx_ea_iswupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswupper ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswupper`](../text.lm2#L8539):**

```lm2
text\unicode\ea_libc\lmx_ea_iswupper(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba7b1015a91ce359"></a>
## `lmx_ea_iswxdigit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
int lmx_ea_iswxdigit ( lmx_ea_wint_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_iswxdigit`](../text.lm2#L8544):**

```lm2
text\unicode\ea_libc\lmx_ea_iswxdigit(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a0ad1e46f99deb5a"></a>
## `lmx_ea_isxdigit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_isxdigit ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_isxdigit`](../text.lm2#L1367):**

```lm2
text\ea_libc\lmx_ea_isxdigit(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b72175bf5ca4bcf3"></a>
## `lmx_ea_labs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.long` | — |

```c
long lmx_ea_labs ( long value )
```

**Native result:** `long`.

**Форма вызова [`lmx_ea_labs`](../math.lm2#L1338):**

```lm2
math\ea_libc\lmx_ea_labs(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5988ffbe970a835a"></a>
## `lmx_ea_ldiv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.long` | — |
| `b` | `c.long` | — |

```c
ldiv_t lmx_ea_ldiv ( long a , long b )
```

**Native result:** `ldiv_t`.

**Форма вызова [`lmx_ea_ldiv`](../math.lm2#L1329):**

```lm2
math\ea_libc\lmx_ea_ldiv(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_50165eb495cd789e"></a>
## `lmx_ea_llabs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `c.lmx_bundles_extra_ea_libc_long_long_83c60dc631` | — |

```c
long long lmx_ea_llabs ( long long value )
```

**Native result:** `long long`.

**Форма вызова [`lmx_ea_llabs`](../math.lm2#L1308):**

```lm2
math\ea_libc\lmx_ea_llabs(input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d958d9728488890"></a>
## `lmx_ea_lldiv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_bundles_extra_ea_libc_long_long_83c60dc631` | — |
| `b` | `c.lmx_bundles_extra_ea_libc_long_long_83c60dc631` | — |

```c
lldiv_t lmx_ea_lldiv ( long long a , long long b )
```

**Native result:** `lldiv_t`.

**Форма вызова [`lmx_ea_lldiv`](../math.lm2#L1299):**

```lm2
math\ea_libc\lmx_ea_lldiv(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b3ba37911e6f72b"></a>
## `lmx_ea_memchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_bundles_extra_ea_libc_readonly_void_977e1835b1` | — |
| `value` | `int` | — |
| `n` | `size_t` | — |

```c
void * lmx_ea_memchr ( const void * src , int value , size_t n )
```

**Native result:** `void *`.

**Форма вызова [`lmx_ea_memchr`](../os.lm2#L3615):**

```lm2
os\memory\ea_libc\lmx_ea_memchr(input_src input_value input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e3d3c92578b9a147"></a>
## `lmx_ea_memcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_bundles_extra_ea_libc_readonly_void_977e1835b1` | — |
| `b` | `c.lmx_bundles_extra_ea_libc_readonly_void_977e1835b1` | — |
| `n` | `size_t` | — |

```c
int lmx_ea_memcmp ( const void * a , const void * b , size_t n )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_memcmp`](../os.lm2#L3601):**

```lm2
os\memory\ea_libc\lmx_ea_memcmp(input_a input_b input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_195a6386dbe920a8"></a>
## `lmx_ea_memcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | — |
| `src` | `c.lmx_bundles_extra_ea_libc_readonly_void_977e1835b1` | — |
| `n` | `size_t` | — |

```c
void * lmx_ea_memcpy ( void * dst , const void * src , size_t n )
```

**Native result:** `void *`.

**Форма вызова [`lmx_ea_memcpy`](../os.lm2#L3652):**

```lm2
os\memory\ea_libc\lmx_ea_memcpy(input_dst input_src input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d3aad6999a6938d"></a>
## `lmx_ea_memmem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hay` | `c.lmx_bundles_extra_ea_libc_readonly_void_977e1835b1` | — |
| `hay_n` | `size_t` | — |
| `needle` | `c.lmx_bundles_extra_ea_libc_readonly_void_977e1835b1` | — |
| `needle_n` | `size_t` | — |

```c
void * lmx_ea_memmem ( const void * hay , size_t hay_n , const void * needle , size_t needle_n )
```

**Native result:** `void *`.

**Форма вызова [`lmx_ea_memmem`](../os.lm2#L3638):**

```lm2
os\memory\ea_libc\lmx_ea_memmem(input_hay input_hay_n input_needle input_needle_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a801a34c83a6bb99"></a>
## `lmx_ea_memmove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | — |
| `src` | `c.lmx_bundles_extra_ea_libc_readonly_void_977e1835b1` | — |
| `n` | `size_t` | — |

```c
void * lmx_ea_memmove ( void * dst , const void * src , size_t n )
```

**Native result:** `void *`.

**Форма вызова [`lmx_ea_memmove`](../os.lm2#L3659):**

```lm2
os\memory\ea_libc\lmx_ea_memmove(input_dst input_src input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9aec3123261ce331"></a>
## `lmx_ea_memrchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_bundles_extra_ea_libc_readonly_void_977e1835b1` | — |
| `value` | `int` | — |
| `n` | `size_t` | — |

```c
void * lmx_ea_memrchr ( const void * src , int value , size_t n )
```

**Native result:** `void *`.

**Форма вызова [`lmx_ea_memrchr`](../os.lm2#L3622):**

```lm2
os\memory\ea_libc\lmx_ea_memrchr(input_src input_value input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_186cf5fad08173b8"></a>
## `lmx_ea_memset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | — |
| `value` | `int` | — |
| `n` | `size_t` | — |

```c
void * lmx_ea_memset ( void * dst , int value , size_t n )
```

**Native result:** `void *`.

**Форма вызова [`lmx_ea_memset`](../os.lm2#L3673):**

```lm2
os\memory\ea_libc\lmx_ea_memset(input_dst input_value input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b8cc9503a024faf"></a>
## `lmx_ea_qsort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |
| `compare` | `c.lmx_bundles_extra_ea_libc_int_readonly_void_readonly_void_bdd57819e8` | — |

```c
void lmx_ea_qsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Native result:** `void`.

**Форма вызова [`lmx_ea_qsort`](../seq.lm2#L1975):**

```lm2
seq\ea_libc\lmx_ea_qsort(input_base input_count input_size input_compare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e095861ff5677b80"></a>
## `lmx_ea_qsort_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | — |
| `count` | `size_t` | — |
| `size` | `size_t` | — |
| `context` | `@` | — |
| `compare` | `c.lmx_bundles_extra_ea_libc_int_void_readonly_void_readonly_void_23ac475e4e` | — |

```c
void lmx_ea_qsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )
```

**Native result:** `void`.

**Форма вызова [`lmx_ea_qsort_r`](../seq.lm2#L2009):**

```lm2
seq\ea_libc\lmx_ea_qsort_r(input_base input_count input_size input_context input_compare)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a0f7e5dfb168d21"></a>
## `lmx_ea_rand`

### Аргументы

Без аргументов.

```c
int lmx_ea_rand ( void )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_rand`](../random.lm2#L207):**

```lm2
random\ea_libc\lmx_ea_rand()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [lmx_ea_libc.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f214dd7071225bf"></a>
## `lmx_ea_rand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `c.lmx_bundles_extra_ea_libc_unsigned_int_deb30ac336` | — |

```c
int lmx_ea_rand_r ( unsigned int * state )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_rand_r`](../random.lm2#L198):**

```lm2
random\ea_libc\lmx_ea_rand_r(input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_477788641df03cf1"></a>
## `lmx_ea_srand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `unsigned` | — |

```c
void lmx_ea_srand ( unsigned int seed )
```

**Native result:** `void`.

**Форма вызова [`lmx_ea_srand`](../random.lm2#L216):**

```lm2
random\ea_libc\lmx_ea_srand(input_seed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a6fd19398f31ffe"></a>
## `lmx_ea_strchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `c` | `int` | — |

```c
char * lmx_ea_strchr ( const char * s , int c )
```

**Native result:** `char *`.

**Форма вызова [`lmx_ea_strchr`](../text.lm2#L1421):**

```lm2
text\ea_libc\lmx_ea_strchr(input_s input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d5d07337858b7a6"></a>
## `lmx_ea_strchrnul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `c` | `int` | — |

```c
char * lmx_ea_strchrnul ( const char * s , int c )
```

**Native result:** `char *`.

**Форма вызова [`lmx_ea_strchrnul`](../text.lm2#L1427):**

```lm2
text\ea_libc\lmx_ea_strchrnul(input_s input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f16b3223a7de23a8"></a>
## `lmx_ea_strcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `b` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |

```c
int lmx_ea_strcmp ( const char * a , const char * b )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_strcmp`](../text.lm2#L1229):**

```lm2
text\ea_libc\lmx_ea_strcmp(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b424c41a817776bd"></a>
## `lmx_ea_strcoll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `b` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |

```c
int lmx_ea_strcoll ( const char * a , const char * b )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_strcoll`](../text.lm2#L1235):**

```lm2
text\ea_libc\lmx_ea_strcoll(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b4594aaf822e48b"></a>
## `lmx_ea_strcspn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `reject` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |

```c
size_t lmx_ea_strcspn ( const char * s , const char * reject )
```

**Native result:** `size_t`.

**Форма вызова [`lmx_ea_strcspn`](../text.lm2#L1279):**

```lm2
text\ea_libc\lmx_ea_strcspn(input_s input_reject)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c096699a7ad0c90"></a>
## `lmx_ea_strdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |

```c
char * lmx_ea_strdup ( const char * s )
```

**Native result:** `char *`.

**Форма вызова [`lmx_ea_strdup`](../text.lm2#L1288):**

```lm2
text\ea_libc\lmx_ea_strdup(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0dafa6ac0fc5efb1"></a>
## `lmx_ea_strlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |

```c
size_t lmx_ea_strlen ( const char * s )
```

**Native result:** `size_t`.

**Форма вызова [`lmx_ea_strlen`](../text.lm2#L1297):**

```lm2
text\ea_libc\lmx_ea_strlen(input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_893acb003324ce93"></a>
## `lmx_ea_strncmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `b` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `n` | `size_t` | — |

```c
int lmx_ea_strncmp ( const char * a , const char * b , size_t n )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_strncmp`](../text.lm2#L1396):**

```lm2
text\ea_libc\lmx_ea_strncmp(input_a input_b input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af70e9b7496fadeb"></a>
## `lmx_ea_strndup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `n` | `size_t` | — |

```c
char * lmx_ea_strndup ( const char * s , size_t n )
```

**Native result:** `char *`.

**Форма вызова [`lmx_ea_strndup`](../text.lm2#L1483):**

```lm2
text\ea_libc\lmx_ea_strndup(input_s input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b65c4b69b25773d0"></a>
## `lmx_ea_strnlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `max_n` | `size_t` | — |

```c
size_t lmx_ea_strnlen ( const char * s , size_t max_n )
```

**Native result:** `size_t`.

**Форма вызова [`lmx_ea_strnlen`](../text.lm2#L1472):**

```lm2
text\ea_libc\lmx_ea_strnlen(input_s input_max_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b87fbb57672d5fc6"></a>
## `lmx_ea_strnstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `needle` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `n` | `size_t` | — |

```c
char * lmx_ea_strnstr ( const char * s , const char * needle , size_t n )
```

**Native result:** `char *`.

**Форма вызова [`lmx_ea_strnstr`](../text.lm2#L1409):**

```lm2
text\ea_libc\lmx_ea_strnstr(input_s input_needle input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a052a2f5cfd18d9c"></a>
## `lmx_ea_strpbrk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `accept` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |

```c
char * lmx_ea_strpbrk ( const char * s , const char * accept )
```

**Native result:** `char *`.

**Форма вызова [`lmx_ea_strpbrk`](../text.lm2#L1246):**

```lm2
text\ea_libc\lmx_ea_strpbrk(input_s input_accept)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe23867f572ba5f5"></a>
## `lmx_ea_strrchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `c` | `int` | — |

```c
char * lmx_ea_strrchr ( const char * s , int c )
```

**Native result:** `char *`.

**Форма вызова [`lmx_ea_strrchr`](../text.lm2#L1433):**

```lm2
text\ea_libc\lmx_ea_strrchr(input_s input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4727878fa1459595"></a>
## `lmx_ea_strspn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `accept` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |

```c
size_t lmx_ea_strspn ( const char * s , const char * accept )
```

**Native result:** `size_t`.

**Форма вызова [`lmx_ea_strspn`](../text.lm2#L1257):**

```lm2
text\ea_libc\lmx_ea_strspn(input_s input_accept)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aed8f20708db2b49"></a>
## `lmx_ea_strstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `needle` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |

```c
char * lmx_ea_strstr ( const char * s , const char * needle )
```

**Native result:** `char *`.

**Форма вызова [`lmx_ea_strstr`](../text.lm2#L1268):**

```lm2
text\ea_libc\lmx_ea_strstr(input_s input_needle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c386dfe19cc64895"></a>
## `lmx_ea_strtok`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@char` | — |
| `delimiters` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |

```c
char * lmx_ea_strtok ( char * s , const char * delimiters )
```

**Native result:** `char *`.

**Форма вызова [`lmx_ea_strtok`](../text.lm2#L1495):**

```lm2
text\ea_libc\lmx_ea_strtok(input_s input_delimiters)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9c6d0a2e021197d"></a>
## `lmx_ea_strtok_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@char` | — |
| `delimiters` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `state` | `@@char` | — |

```c
char * lmx_ea_strtok_r ( char * s , const char * delimiters , char * * state )
```

**Native result:** `char *`.

**Форма вызова [`lmx_ea_strtok_r`](../text.lm2#L1509):**

```lm2
text\ea_libc\lmx_ea_strtok_r(input_s input_delimiters input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_200a47fe616baea8"></a>
## `lmx_ea_strtoll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `end` | `@@char` | — |
| `base` | `int` | — |

```c
long long lmx_ea_strtoll ( const char * s , char * * end , int base )
```

**Native result:** `long long`.

**Форма вызова [`lmx_ea_strtoll`](../text.lm2#L1447):**

```lm2
text\ea_libc\lmx_ea_strtoll(input_s input_end input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6d1f6cefc50d5e7f"></a>
## `lmx_ea_strtoull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `c.lmx_bundles_extra_ea_libc_readonly_char_4de764520c` | — |
| `end` | `@@char` | — |
| `base` | `int` | — |

```c
unsigned long long lmx_ea_strtoull ( const char * s , char * * end , int base )
```

**Native result:** `unsigned long long`.

**Форма вызова [`lmx_ea_strtoull`](../text.lm2#L1460):**

```lm2
text\ea_libc\lmx_ea_strtoull(input_s input_end input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83bf3228014ee731"></a>
## `lmx_ea_toascii`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_toascii ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_toascii`](../text.lm2#L1372):**

```lm2
text\ea_libc\lmx_ea_toascii(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ade8e04ec5676be"></a>
## `lmx_ea_tolower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_tolower ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_tolower`](../text.lm2#L1377):**

```lm2
text\ea_libc\lmx_ea_tolower(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2556c868cc855f7"></a>
## `lmx_ea_toupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | — |

```c
int lmx_ea_toupper ( int ch )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_toupper`](../text.lm2#L1382):**

```lm2
text\ea_libc\lmx_ea_toupper(input_ch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L33)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6802a02e168f542e"></a>
## `lmx_ea_towlower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
lmx_ea_wint_t lmx_ea_towlower ( lmx_ea_wint_t codepoint )
```

**Native result:** `lmx_ea_wint_t`.

**Форма вызова [`lmx_ea_towlower`](../text.lm2#L8475):**

```lm2
text\unicode\ea_libc\lmx_ea_towlower(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f3011b6e5f53d8c"></a>
## `lmx_ea_towupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wint_t` | — |

```c
lmx_ea_wint_t lmx_ea_towupper ( lmx_ea_wint_t codepoint )
```

**Native result:** `lmx_ea_wint_t`.

**Форма вызова [`lmx_ea_towupper`](../text.lm2#L8480):**

```lm2
text\unicode\ea_libc\lmx_ea_towupper(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6afd8f3ab868a826"></a>
## `lmx_ea_wcswidth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `c.lmx_bundles_extra_ea_libc_readonly_lmx_ea_wchar_t_55b07ed1d9` | — |
| `count` | `size_t` | — |

```c
int lmx_ea_wcswidth ( const lmx_ea_wchar_t * text , size_t count )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_wcswidth`](../text.lm2#L8556):**

```lm2
text\unicode\ea_libc\lmx_ea_wcswidth(input_text input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b60b4a06924be000"></a>
## `lmx_ea_wcwidth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `c.lmx_ea_wchar_t` | — |

```c
int lmx_ea_wcwidth ( lmx_ea_wchar_t codepoint )
```

**Native result:** `int`.

**Форма вызова [`lmx_ea_wcwidth`](../text.lm2#L8465):**

```lm2
text\unicode\ea_libc\lmx_ea_wcwidth(input_codepoint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_ea_libc.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
