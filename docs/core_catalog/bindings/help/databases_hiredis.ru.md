# databases:hiredis — справка по методам

Закреплённая версия исходников: `v1.5.1`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_cafc2c3b84540eff"></a>
## `c99_snprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
__inline int c99_snprintf ( char * str , size_t size , const char * format , ... )
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [win32.h:38](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L38)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_45d67b73f59a1b65"></a>
## `c99_vsnprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `ap` | `va_list` | Параметр исходного C-объявления. |

```c
__inline int c99_vsnprintf ( char * str , size_t size , const char * format , va_list ap )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\c99_vsnprintf(str := input_str; size := input_size; format := input_format; ap := input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [win32.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/win32.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c985de3d60a1217"></a>
## `dictAdd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ht` | `dict *` | Параметр исходного C-объявления. |
| `key` | `void *` | Параметр исходного C-объявления. |
| `val` | `void *` | Параметр исходного C-объявления. |

```c
static int dictAdd ( dict * ht , void * key , void * val )
```

Добавить элемент в целевую hash table

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\dictAdd(ht := input_ht; key := input_key; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dict.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L140) · [dict.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L117)


<a id="method-capi_b88b58751d0c0b8d"></a>
## `dictCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `dictType *` | Параметр исходного C-объявления. |
| `privDataPtr` | `void *` | Параметр исходного C-объявления. |

```c
static dict * dictCreate ( dictType * type , void * privDataPtr )
```

Создайте новую hash table

**Native result:** `dict *`.

**Форма вызова:**

```lm2
db\redis\hiredis\dictCreate(type := input_type; privDataPtr := input_privDataPtr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dict.c:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L73) · [dict.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L115)


<a id="method-capi_84f36d21d82a24e4"></a>
## `dictDelete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ht` | `dict *` | Параметр исходного C-объявления. |
| `key` | `const void *` | Параметр исходного C-объявления. |

```c
static int dictDelete ( dict * ht , const void * key )
```

Найти и удалить элемент

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\dictDelete(ht := input_ht; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dict.c:193](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L193) · [dict.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L119)


<a id="method-capi_eab6179b517c14eb"></a>
## `dictExpand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ht` | `dict *` | Параметр исходного C-объявления. |
| `size` | `unsigned long` | Параметр исходного C-объявления. |

```c
static int dictExpand ( dict * ht , unsigned long size )
```

Разверните или создайте хеш-таблицу

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\dictExpand(ht := input_ht; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dict.c:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L91) · [dict.h:116](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L116)


<a id="method-capi_44143ce98ef4e967"></a>
## `dictFind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ht` | `dict *` | Параметр исходного C-объявления. |
| `key` | `const void *` | Параметр исходного C-объявления. |

```c
static dictEntry * dictFind ( dict * ht , const void * key )
```

**Native result:** `dictEntry *`.

**Форма вызова:**

```lm2
db\redis\hiredis\dictFind(ht := input_ht; key := input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dict.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b61fc4bffd70b419"></a>
## `dictGenHashFunction`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |

```c
static unsigned int dictGenHashFunction ( const unsigned char * buf , int len )
```

API

Общая хэш-function (популярная от Бернштейна).
Я протестировал несколько, и это было лучшее.

**Native result:** `unsigned int`.

**Форма вызова:**

```lm2
db\redis\hiredis\dictGenHashFunction(buf := input_buf; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dict.c:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L52) · [dict.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L113) · [dict.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L114)


<a id="method-capi_8674c7657b82480d"></a>
## `dictInitIterator`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `dictIterator *` | Параметр исходного C-объявления. |
| `ht` | `dict *` | Параметр исходного C-объявления. |

```c
static void dictInitIterator ( dictIterator * iter , dict * ht )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\dictInitIterator(iter := input_iter; ht := input_ht)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dict.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1222f651ba47fe69"></a>
## `dictNext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iter` | `dictIterator *` | Параметр исходного C-объявления. |

```c
static dictEntry * dictNext ( dictIterator * iter )
```

**Native result:** `dictEntry *`.

**Форма вызова:**

```lm2
db\redis\hiredis\dictNext(iter := input_iter)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dict.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eec8535436eb8863"></a>
## `dictRelease`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ht` | `dict *` | Параметр исходного C-объявления. |

```c
static void dictRelease ( dict * ht )
```

Очистить и освободить hash table

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\dictRelease(ht := input_ht)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dict.c:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L249) · [dict.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L120)


<a id="method-capi_e0afef6809a7fa0e"></a>
## `dictReplace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ht` | `dict *` | Параметр исходного C-объявления. |
| `key` | `void *` | Параметр исходного C-объявления. |
| `val` | `void *` | Параметр исходного C-объявления. |

```c
static int dictReplace ( dict * ht , void * key , void * val )
```

Добавьте элемент, отбросив старый, если ключ уже существует. Верните 1, если ключ был добавлен с нуля, 0, если элемент с таким ключом уже существовал, а dictReplace() только что выполнил операцию обновления значения.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\dictReplace(ht := input_ht; key := input_key; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dict.c:165](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.c#L165) · [dict.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/dict.h#L118)


<a id="method-capi_c20f64d947d812e6"></a>
## `ffc_from_chars_double`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `start` | `const char *` | Параметр исходного C-объявления. |
| `end` | `const char *` | Параметр исходного C-объявления. |
| `out` | `double *` | Параметр исходного C-объявления. |

```c
ffc_result ffc_from_chars_double ( const char * start , const char * end , double * out )
```

При включении из модуля трансляции FFC_IMPL function критического пути API объявляются always_inline, поэтому GCC встраивает их в сайты вызовов в тот же TU. В TU, отличных от FFC_IMPL, объявления являются простыми extern.

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_from_chars_double(start := input_start; end := input_end; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:239](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L239) · [ffc.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L254)


<a id="method-capi_9f6bb8556ee14c00"></a>
## `ffc_from_chars_double_options`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `start` | `const char *` | Параметр исходного C-объявления. |
| `end` | `const char *` | Параметр исходного C-объявления. |
| `out` | `double *` | Параметр исходного C-объявления. |
| `options` | `ffc_parse_options` | Параметр исходного C-объявления. |

```c
ffc_result ffc_from_chars_double_options ( const char * start , const char * end , double * out , ffc_parse_options options )
```

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_from_chars_double_options(start := input_start; end := input_end; out := input_out; options := input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L255)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84adb41ef766db8e"></a>
## `ffc_from_chars_float`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `start` | `const char *` | Параметр исходного C-объявления. |
| `end` | `const char *` | Параметр исходного C-объявления. |
| `out` | `float *` | Параметр исходного C-объявления. |

```c
ffc_result ffc_from_chars_float ( const char * start , const char * end , float * out )
```

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_from_chars_float(start := input_start; end := input_end; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L263)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f85d584416170f96"></a>
## `ffc_from_chars_float_options`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `start` | `const char *` | Параметр исходного C-объявления. |
| `end` | `const char *` | Параметр исходного C-объявления. |
| `out` | `float *` | Параметр исходного C-объявления. |
| `options` | `ffc_parse_options` | Параметр исходного C-объявления. |

```c
ffc_result ffc_from_chars_float_options ( const char * start , const char * end , float * out , ffc_parse_options options )
```

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_from_chars_float_options(start := input_start; end := input_end; out := input_out; options := input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:264](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L264)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40b401407505a808"></a>
## `ffc_parse_double`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `out` | `double *` | Параметр исходного C-объявления. |

```c
ffc_result ffc_parse_double ( size_t len , const char * input , double * out )
```

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_double(len := input_len; input := input_input; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:211](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d9bc786dd3ccf3f"></a>
## `ffc_parse_double_simple`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `outcome` | `ffc_outcome *` | Параметр исходного C-объявления. |

```c
double ffc_parse_double_simple ( size_t len , const char * input , ffc_outcome * outcome )
```

Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

**Native result:** `double`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_double_simple(len := input_len; input := input_input; outcome := input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:206](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L206) · [ffc.h:210](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L210)


<a id="method-capi_1f91e9b907ca0bc7"></a>
## `ffc_parse_float`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |
| `out` | `float *` | Параметр исходного C-объявления. |

```c
ffc_result ffc_parse_float ( size_t len , const char * s , float * out )
```

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_float(len := input_len; s := input_s; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L262)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51d67e7a15bf968f"></a>
## `ffc_parse_float_simple`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |
| `outcome` | `ffc_outcome *` | Параметр исходного C-объявления. |

```c
float ffc_parse_float_simple ( size_t len , const char * s , ffc_outcome * outcome )
```

Упрощенный API; в случае ошибки результатом будет 0.0, а не неинициализированный. Если результат равен нулю, он не будет записан в

**Native result:** `float`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_float_simple(len := input_len; s := input_s; outcome := input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L257) · [ffc.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L261)


<a id="method-capi_c414a583cbf0fbd3"></a>
## `ffc_parse_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `base` | `int` | Параметр исходного C-объявления. |
| `out` | `int32_t *` | Параметр исходного C-объявления. |

```c
ffc_result ffc_parse_i32 ( size_t len , const char * input , int base , int32_t * out )
```

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_i32(len := input_len; input := input_input; base := input_base; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L268)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_486ca6eb613bbb8b"></a>
## `ffc_parse_i32_simple`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `base` | `int` | Параметр исходного C-объявления. |
| `outcome` | `ffc_outcome *` | Параметр исходного C-объявления. |

```c
int32_t ffc_parse_i32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_i32_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44a0be4da138442c"></a>
## `ffc_parse_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `base` | `int` | Параметр исходного C-объявления. |
| `out` | `int64_t *` | Параметр исходного C-объявления. |

```c
ffc_result ffc_parse_i64 ( size_t len , const char * input , int base , int64_t * out )
```

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_i64(len := input_len; input := input_input; base := input_base; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L266)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_155d64650e0de4f0"></a>
## `ffc_parse_i64_simple`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `base` | `int` | Параметр исходного C-объявления. |
| `outcome` | `ffc_outcome *` | Параметр исходного C-объявления. |

```c
int64_t ffc_parse_i64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

Упрощенный API; в случае ошибки результатом будет 0, а не неинициализированный. Если результат равен нулю, он не будет записан в

**Native result:** `int64_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_i64_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:271](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L271) · [ffc.h:275](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L275)


<a id="method-capi_2ad69eaf16e0f6e6"></a>
## `ffc_parse_json_number`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `start` | `const char *` | Параметр исходного C-объявления. |
| `end` | `const char *` | Параметр исходного C-объявления. |
| `out` | `ffc_json_number *` | Параметр исходного C-объявления. |

```c
ffc_result ffc_parse_json_number ( const char * start , const char * end , ffc_json_number * out )
```

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_json_number(start := input_start; end := input_end; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:304](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L304)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47c6178c8c2bca40"></a>
## `ffc_parse_options_default`

### Аргументы

Без аргументов.

```c
ffc_parse_options ffc_parse_options_default ( void )
```

раздел: разбор

**Native result:** `ffc_parse_options`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_options_default()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ffc.h:1224](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L1224) · [ffc.h:185](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L185)


<a id="method-capi_d416b928c9cdea1d"></a>
## `ffc_parse_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `base` | `int` | Параметр исходного C-объявления. |
| `out` | `uint32_t *` | Параметр исходного C-объявления. |

```c
ffc_result ffc_parse_u32 ( size_t len , const char * input , int base , uint32_t * out )
```

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_u32(len := input_len; input := input_input; base := input_base; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L269)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_184dd47bcb413711"></a>
## `ffc_parse_u32_simple`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `base` | `int` | Параметр исходного C-объявления. |
| `outcome` | `ffc_outcome *` | Параметр исходного C-объявления. |

```c
uint32_t ffc_parse_u32_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_u32_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L278)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_014edf9043f2ce65"></a>
## `ffc_parse_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `base` | `int` | Параметр исходного C-объявления. |
| `out` | `uint64_t *` | Параметр исходного C-объявления. |

```c
ffc_result ffc_parse_u64 ( size_t len , const char * input , int base , uint64_t * out )
```

**Native result:** `ffc_result`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_u64(len := input_len; input := input_input; base := input_base; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L267)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88b5858c0731f8fc"></a>
## `ffc_parse_u64_simple`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `len` | `size_t` | Параметр исходного C-объявления. |
| `input` | `const char *` | Параметр исходного C-объявления. |
| `base` | `int` | Параметр исходного C-объявления. |
| `outcome` | `ffc_outcome *` | Параметр исходного C-объявления. |

```c
uint64_t ffc_parse_u64_simple ( size_t len , const char * input , int base , ffc_outcome * outcome )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\ffc_parse_u64_simple(len := input_len; input := input_input; base := input_base; outcome := input_outcome)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ffc.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ffc.h#L276)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_488d49dfcff1691e"></a>
## `freeRedisRunLoop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `redisRunLoop` | `RedisRunLoop *` | Параметр исходного C-объявления. |

```c
static int freeRedisRunLoop ( RedisRunLoop * redisRunLoop )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\freeRedisRunLoop(redisRunLoop := input_redisRunLoop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [macosx.h:48](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_622ed1acc07f52ac"></a>
## `freeReplyObject`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `reply` | `void *` | Параметр исходного C-объявления. |

```c
void freeReplyObject ( void * reply )
```

function освобождения object ответа Hiredis возвращается по умолчанию.

Освободить object ответа

**Native result:** `void`.

**Фрагмент исходного примера:**

```c

if (reply->type == REDIS_REPLY_INTEGER) {
    printf("%s reply: %lld\n", argv[0], reply->integer);
}

freeReplyObject(reply);

/* Clean up */
for (size_t i = 2; i < (n + 2); i++) {
    free(argv[i]);
}

free(argv);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Форма вызова:**

```lm2
db\redis\hiredis\freeReplyObject(reply := input_reply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:90](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L90) · [hiredis.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L136) · [hiredis.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L137) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L47)


<a id="method-capi_bdfd54abc10f2e40"></a>
## `hi_calloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmemb` | `size_t` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * hi_calloc ( size_t nmemb , size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
db\redis\hiredis\hi_calloc(nmemb := input_nmemb; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [alloc.h:85](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7b9f5be111eda8f"></a>
## `hi_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
void hi_free ( void * ptr )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\hi_free(ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [alloc.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db3d2228f8aae427"></a>
## `hi_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * hi_malloc ( size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
db\redis\hiredis\hi_malloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [alloc.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ee611f80c09ef31"></a>
## `hi_realloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * hi_realloc ( void * ptr , size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
db\redis\hiredis\hi_realloc(ptr := input_ptr; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [alloc.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_561f2934b320712c"></a>
## `hi_strdup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
char * hi_strdup ( const char * str )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
db\redis\hiredis\hi_strdup(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [alloc.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5f2e7f93f9abcdca"></a>
## `hiredisResetAllocators`

### Аргументы

Без аргументов.

```c
void hiredisResetAllocators ( void )
```

Сбросить allocator для использования значений по умолчанию в libc

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\hiredisResetAllocators()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [alloc.c:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L53) · [alloc.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L51)


<a id="method-capi_1deb0c51eaec7ca4"></a>
## `hiredisSetAllocators`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ha` | `hiredisAllocFuncs *` | Параметр исходного C-объявления. |

```c
hiredisAllocFuncs hiredisSetAllocators ( hiredisAllocFuncs * ha )
```

Переопределить allocator Hiredis теми, которые предоставлены пользователем.

**Native result:** `hiredisAllocFuncs`.

**Форма вызова:**

```lm2
db\redis\hiredis\hiredisSetAllocators(ha := input_ha)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [alloc.c:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.c#L44) · [alloc.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/alloc.h#L50)


<a id="method-capi_7fd1700a46455e14"></a>
## `on_handle_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `uv_handle_t *` | Параметр исходного C-объявления. |

```c
static void on_handle_close ( uv_handle_t * handle )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\on_handle_close(handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:91](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0726c60d4af8a88"></a>
## `on_timer_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `uv_handle_t *` | Параметр исходного C-объявления. |

```c
static void on_timer_close ( uv_handle_t * handle )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\on_timer_close(handle := input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7662d148aeb4ac9f"></a>
## `redisAeAddRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisAeAddRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAeAddRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ae.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a729ce022c8e7f65"></a>
## `redisAeAddWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisAeAddWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAeAddWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ae.h:77](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52bd84af92e0f68e"></a>
## `redisAeAttach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `loop` | `aeEventLoop *` | Параметр исходного C-объявления. |
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
static int redisAeAttach ( aeEventLoop * loop , redisAsyncContext * ac )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAeAttach(loop := input_loop; ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ae.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_061c000d7963d72d"></a>
## `redisAeCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisAeCleanup ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAeCleanup(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ae.h:95](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ab61925b09a6219d"></a>
## `redisAeDelRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisAeDelRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAeDelRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ae.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bae0f1fffd9ea52f"></a>
## `redisAeDelWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisAeDelWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAeDelWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ae.h:86](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7475fa512fa446ec"></a>
## `redisAeReadEvent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `el` | `aeEventLoop *` | Параметр исходного C-объявления. |
| `fd` | `int` | Параметр исходного C-объявления. |
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `mask` | `int` | Параметр исходного C-объявления. |

```c
static void redisAeReadEvent ( aeEventLoop * el , int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAeReadEvent(el := input_el; fd := input_fd; privdata := input_privdata; mask := input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ae.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5638c67dfc8c135e"></a>
## `redisAeWriteEvent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `el` | `aeEventLoop *` | Параметр исходного C-объявления. |
| `fd` | `int` | Параметр исходного C-объявления. |
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `mask` | `int` | Параметр исходного C-объявления. |

```c
static void redisAeWriteEvent ( aeEventLoop * el , int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAeWriteEvent(el := input_el; fd := input_fd; privdata := input_privdata; mask := input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ae.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ae.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17e4234e0279bd7a"></a>
## `redisAppendCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
int redisAppendCommand ( redisContext * c , const char * format , ... )
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [hiredis.h:347](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L347)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61a4b4b1d14d8b7a"></a>
## `redisAppendCommandArgv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `argc` | `int` | Параметр исходного C-объявления. |
| `argv` | `const char * *` | Параметр исходного C-объявления. |
| `argvlen` | `const size_t *` | Параметр исходного C-объявления. |

```c
int redisAppendCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAppendCommandArgv(c := input_c; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:348](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L348)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22ad5640fbe781bb"></a>
## `redisAppendFormattedCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `cmd` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
int redisAppendFormattedCommand ( redisContext * c , const char * cmd , size_t len )
```

Запишите отформатированную команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAppendFormattedCommand(c := input_c; cmd := input_cmd; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:340](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L340) · [hiredis.h:342](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L342)


<a id="method-capi_0b1ee0ce1c286c18"></a>
## `redisAsyncCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `fn` | `redisCallbackFn *` | Параметр исходного C-объявления. |
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
int redisAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , ... )
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Фрагмент исходного примера:**

```c
    }

    redisPollAttach(c);
    redisAsyncSetConnectCallback(c,connectCallback);
    redisAsyncSetDisconnectCallback(c,disconnectCallback);
    redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
    redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
    while (!exit_loop)
    {
        redisPollTick(c, 0.1);
    }
    return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

Источник: [async.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L144) · [example-poll.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a431c12dac94a1fb"></a>
## `redisAsyncCommandArgv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `fn` | `redisCallbackFn *` | Параметр исходного C-объявления. |
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `argc` | `int` | Параметр исходного C-объявления. |
| `argv` | `const char * *` | Параметр исходного C-объявления. |
| `argvlen` | `const size_t *` | Параметр исходного C-объявления. |

```c
int redisAsyncCommandArgv ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncCommandArgv(ac := input_ac; fn := input_fn; privdata := input_privdata; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c4e7861afb94ae4"></a>
## `redisAsyncConnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |

```c
redisAsyncContext * redisAsyncConnect ( const char * ip , int port )
```

**Native result:** `redisAsyncContext *`.

**Фрагмент исходного примера:**

```c
}

int main (int argc, char **argv) {
    signal(SIGPIPE, SIG_IGN);

    redisAsyncContext *c = redisAsyncConnect("127.0.0.1", 6379);
    if (c->err) {
        /* Let *c leak for now... */
        printf("Error: %s\n", c->errstr);
        return 1;
    }

    redisPollAttach(c);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncConnect(ip := input_ip; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L120) · [example-poll.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83edad76e9bec3a1"></a>
## `redisAsyncConnectBind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |
| `source_addr` | `const char *` | Параметр исходного C-объявления. |

```c
redisAsyncContext * redisAsyncConnectBind ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisAsyncContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncConnectBind(ip := input_ip; port := input_port; source_addr := input_source_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09de4a221fa36d19"></a>
## `redisAsyncConnectBindWithReuse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |
| `source_addr` | `const char *` | Параметр исходного C-объявления. |

```c
redisAsyncContext * redisAsyncConnectBindWithReuse ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisAsyncContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncConnectBindWithReuse(ip := input_ip; port := input_port; source_addr := input_source_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ecfffa584a16868"></a>
## `redisAsyncConnectUnix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const char *` | Параметр исходного C-объявления. |

```c
redisAsyncContext * redisAsyncConnectUnix ( const char * path )
```

**Native result:** `redisAsyncContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncConnectUnix(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6ec48896532c5ceb"></a>
## `redisAsyncConnectWithOptions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `const redisOptions *` | Параметр исходного C-объявления. |

```c
redisAsyncContext * redisAsyncConnectWithOptions ( const redisOptions * options )
```

function, прокси-сервер для Hiredis

**Native result:** `redisAsyncContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncConnectWithOptions(options := input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L118) · [async.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L119)


<a id="method-capi_58e2fd3c29629174"></a>
## `redisAsyncDisconnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
void redisAsyncDisconnect ( redisAsyncContext * ac )
```

Пытается полностью отключиться от Redis, то есть останавливает выдачу новых команд, но пытается очистить output buffer и выполнить callback для всех оставшихся ответов. Когда эта function вызывается из callback, ответов может быть больше, и мы можем безопасно отложить отключение до redisProcessCallbacks(). В противном случае мы сможем немедленно отключиться только тогда, когда нет ожидающих callback.

**Native result:** `void`.

**Фрагмент исходного примера:**

```c
    redisReply *reply = r;
    if (reply == NULL) return;
    printf("argv[%s]: %s\n", (char*)privdata, reply->str);

    /* Disconnect after receiving the reply to GET */
    redisAsyncDisconnect(c);
}

void connectCallback(const redisAsyncContext *c, int status) {
    if (status != REDIS_OK) {
        printf("Error: %s\n", c->errstr);
        exit_loop = 1;
        return;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncDisconnect(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.c:454](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L454) · [async.h:131](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L131) · [example-poll.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L19)


<a id="method-capi_ebf5fb4dd47db3ec"></a>
## `redisAsyncFormattedCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `fn` | `redisCallbackFn *` | Параметр исходного C-объявления. |
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `cmd` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
int redisAsyncFormattedCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * cmd , size_t len )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncFormattedCommand(ac := input_ac; fn := input_fn; privdata := input_privdata; cmd := input_cmd; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90ab66d82a8938c0"></a>
## `redisAsyncFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
void redisAsyncFree ( redisAsyncContext * ac )
```

Освободите асинхронный context. Когда эта function вызывается из callback, управление необходимо вернуть в redisProcessCallbacks() перед фактическим освобождением. Для этого в context устанавливается flag, который подхватывается function redisProcessCallbacks(). В противном случае context немедленно освобождается.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncFree(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.c:411](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L411) · [async.h:132](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L132)


<a id="method-capi_3ec6cf1138b5bda5"></a>
## `redisAsyncHandleRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
void redisAsyncHandleRead ( redisAsyncContext * ac )
```

Обрабатывать события чтения/записи.

Эту function следует вызывать, когда socket доступен для чтения.
Он обрабатывает все ответы, которые можно прочитать, и выполняет их callback.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncHandleRead(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.c:721](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.c#L721) · [async.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L134) · [async.h:135](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L135)


<a id="method-capi_4c8f658626d0a607"></a>
## `redisAsyncHandleTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
void redisAsyncHandleTimeout ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncHandleTimeout(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:137](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0b3b4254736f724"></a>
## `redisAsyncHandleWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
void redisAsyncHandleWrite ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncHandleWrite(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e069a9fa84543ce1"></a>
## `redisAsyncRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
void redisAsyncRead ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncRead(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef18b315062a682b"></a>
## `redisAsyncSetConnectCallback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `fn` | `redisConnectCallback *` | Параметр исходного C-объявления. |

```c
int redisAsyncSetConnectCallback ( redisAsyncContext * ac , redisConnectCallback * fn )
```

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
    printf("Error: %s\n", c->errstr);
    return 1;
}

redisPollAttach(c);
redisAsyncSetConnectCallback(c,connectCallback);
redisAsyncSetDisconnectCallback(c,disconnectCallback);
redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
while (!exit_loop)
{
    redisPollTick(c, 0.1);
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallback(ac := input_ac; fn := input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:125](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L125) · [example-poll.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dd0ed4396cfc86f6"></a>
## `redisAsyncSetConnectCallbackNC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `fn` | `redisConnectCallbackNC *` | Параметр исходного C-объявления. |

```c
int redisAsyncSetConnectCallbackNC ( redisAsyncContext * ac , redisConnectCallbackNC * fn )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncSetConnectCallbackNC(ac := input_ac; fn := input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:126](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06aaf1ab1be2401e"></a>
## `redisAsyncSetDisconnectCallback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `fn` | `redisDisconnectCallback *` | Параметр исходного C-объявления. |

```c
int redisAsyncSetDisconnectCallback ( redisAsyncContext * ac , redisDisconnectCallback * fn )
```

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
    return 1;
}

redisPollAttach(c);
redisAsyncSetConnectCallback(c,connectCallback);
redisAsyncSetDisconnectCallback(c,disconnectCallback);
redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
while (!exit_loop)
{
    redisPollTick(c, 0.1);
}
return 0;
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncSetDisconnectCallback(ac := input_ac; fn := input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L127) · [example-poll.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a64d0373cb5c13d2"></a>
## `redisAsyncSetPushCallback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `fn` | `redisAsyncPushFn *` | Параметр исходного C-объявления. |

```c
redisAsyncPushFn * redisAsyncSetPushCallback ( redisAsyncContext * ac , redisAsyncPushFn * fn )
```

**Native result:** `redisAsyncPushFn *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncSetPushCallback(ac := input_ac; fn := input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e09b5ef036246fd"></a>
## `redisAsyncSetTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `tv` | `struct timeval` | Параметр исходного C-объявления. |

```c
int redisAsyncSetTimeout ( redisAsyncContext * ac , struct timeval tv )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncSetTimeout(ac := input_ac; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a69c5aa3d3c638dc"></a>
## `redisAsyncWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
void redisAsyncWrite ( redisAsyncContext * ac )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisAsyncWrite(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0105c75108213bcd"></a>
## `redisBufferRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |

```c
int redisBufferRead ( redisContext * c )
```

Используйте эту function для обработки события чтения дескриптора. Он попытается прочитать несколько byte из socket и передать их анализатору ответа.

После вызова этой function вы можете использовать redisGetReplyFromReader, чтобы узнать, доступен ли ответ.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisBufferRead(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:978](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L978) · [hiredis.h:330](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L330)


<a id="method-capi_a52bcefafbc2c14e"></a>
## `redisBufferWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `done` | `int *` | Параметр исходного C-объявления. |

```c
int redisBufferWrite ( redisContext * c , int * done )
```

Запишите output buffer в socket.

Возвращает REDIS_OK, когда buffer пуст или (часть) buffer была успешно записана в socket. Когда buffer пуст после операции записи, "done" устанавливается в 1 (если задан).

Возвращает REDIS_ERR, если в базовой function c->funcs->write произошла неисправимая ошибка.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisBufferWrite(c := input_c; done := input_done)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:1002](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1002) · [hiredis.h:331](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L331)


<a id="method-capi_5f8b85a8c33b2c87"></a>
## `redisCheckConnectDone`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `completed` | `int *` | Параметр исходного C-объявления. |

```c
int redisCheckConnectDone ( redisContext * c , int * completed )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisCheckConnectDone(c := input_c; completed := input_completed)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_559ad4b4f88b4b10"></a>
## `redisCheckSocketError`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |

```c
int redisCheckSocketError ( redisContext * c )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisCheckSocketError(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_180454d543fad9c2"></a>
## `redisCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
void * redisCommand ( redisContext * c , const char * format , ... )
```

**Native result:** `void *`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Фрагмент исходного примера:**

```c
    }
    exit(1);
}

/* PING server */
reply = redisCommand(c,"PING");
printf("PING: %s\n", reply->str);
freeReplyObject(reply);

/* Set a key */
reply = redisCommand(c,"SET %s %s", "foo", "hello world");
printf("SET: %s\n", reply->str);
freeReplyObject(reply);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

Источник: [hiredis.h:356](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L356) · [example.c:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b917bba49abc7171"></a>
## `redisCommandArgv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `argc` | `int` | Параметр исходного C-объявления. |
| `argv` | `const char * *` | Параметр исходного C-объявления. |
| `argvlen` | `const size_t *` | Параметр исходного C-объявления. |

```c
void * redisCommandArgv ( redisContext * c , int argc , const char * * argv , const size_t * argvlen )
```

**Native result:** `void *`.

**Фрагмент исходного примера:**

```c
}

/* Execute the command using redisCommandArgv.  We're sending the arguments with
 * two explicit arrays.  One for each argument's string, and the other for its
 * length. */
reply = redisCommandArgv(c, n + 2, (const char **)argv, (const size_t*)argvlen);

if (reply == NULL || c->err) {
    fprintf(stderr, "Error:  Couldn't execute redisCommandArgv\n");
    exit(1);
}

if (reply->type == REDIS_REPLY_INTEGER) {
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Форма вызова:**

```lm2
db\redis\hiredis\redisCommandArgv(c := input_c; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:357](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L357) · [example.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f369f836396b201"></a>
## `redisConnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |

```c
redisContext * redisConnect ( const char * ip , int port )
```

Подключитесь к instance Redis. В случае ошибки field error в возвращаемом context будет установлено в return value function ошибки. Если набор function ответа не указан, будет использоваться набор по умолчанию.

**Native result:** `redisContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisConnect(ip := input_ip; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:882](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L882) · [hiredis.h:300](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L300)


<a id="method-capi_8056b9b91dddc767"></a>
## `redisConnectBindNonBlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |
| `source_addr` | `const char *` | Параметр исходного C-объявления. |

```c
redisContext * redisConnectBindNonBlock ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisConnectBindNonBlock(ip := input_ip; port := input_port; source_addr := input_source_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:303](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L303)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99d77ffa2485b14b"></a>
## `redisConnectBindNonBlockWithReuse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |
| `source_addr` | `const char *` | Параметр исходного C-объявления. |

```c
redisContext * redisConnectBindNonBlockWithReuse ( const char * ip , int port , const char * source_addr )
```

**Native result:** `redisContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisConnectBindNonBlockWithReuse(ip := input_ip; port := input_port; source_addr := input_source_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:305](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L305)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94582831454d18d9"></a>
## `redisConnectFd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `redisFD` | Параметр исходного C-объявления. |

```c
redisContext * redisConnectFd ( redisFD fd )
```

**Native result:** `redisContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisConnectFd(fd := input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:310](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L310)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2df90ea392573b13"></a>
## `redisConnectNonBlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |

```c
redisContext * redisConnectNonBlock ( const char * ip , int port )
```

**Native result:** `redisContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisConnectNonBlock(ip := input_ip; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:302](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7eb0d7c9a7b51076"></a>
## `redisConnectUnix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const char *` | Параметр исходного C-объявления. |

```c
redisContext * redisConnectUnix ( const char * path )
```

**Native result:** `redisContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisConnectUnix(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:307](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L307)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9e08f133778f5b47"></a>
## `redisConnectUnixNonBlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const char *` | Параметр исходного C-объявления. |

```c
redisContext * redisConnectUnixNonBlock ( const char * path )
```

**Native result:** `redisContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisConnectUnixNonBlock(path := input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:309](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L309)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b8a2746a2ea4b2f"></a>
## `redisConnectUnixWithTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `path` | `const char *` | Параметр исходного C-объявления. |
| `tv` | `const struct timeval` | Параметр исходного C-объявления. |

```c
redisContext * redisConnectUnixWithTimeout ( const char * path , const struct timeval tv )
```

**Native result:** `redisContext *`.

**Фрагмент исходного примера:**

```c

int port = (argc > 2) ? atoi(argv[2]) : 6379;

struct timeval timeout = { 1, 500000 }; // 1.5 seconds
if (isunix) {
    c = redisConnectUnixWithTimeout(hostname, timeout);
} else {
    c = redisConnectWithTimeout(hostname, port, timeout);
}
if (c == NULL || c->err) {
    if (c) {
        printf("Connection error: %s\n", c->errstr);
        redisFree(c);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Форма вызова:**

```lm2
db\redis\hiredis\redisConnectUnixWithTimeout(path := input_path; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:308](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L308) · [example.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56cc03626d7bd5c0"></a>
## `redisConnectWithOptions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `const redisOptions *` | Параметр исходного C-объявления. |

```c
redisContext * redisConnectWithOptions ( const redisOptions * options )
```

**Native result:** `redisContext *`.

**Фрагмент исходного примера:**

```c
REDIS_OPTIONS_SET_PRIVDATA(&o, &invalidations, privdata_dtor);

/* Set our custom PUSH message handler */
o.push_cb = pushReplyHandler;

c = redisConnectWithOptions(&o);
if (c == NULL || c->err)
    panicAbort("Connection error:  %s", c ? c->errstr : "OOM");

/* Enable RESP3 and turn on client tracking */
enableClientTracking(c);

/* Set some keys and then read them back.  Once we do that, Redis will deliver
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis 6+ с RESP3, без обязательных TLS и аутентификации; тестовые key:* будут изменены.

**Форма вызова:**

```lm2
db\redis\hiredis\redisConnectWithOptions(options := input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:299](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L299) · [example-push.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-push.c#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13bae3d6d987b06a"></a>
## `redisConnectWithTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |
| `tv` | `const struct timeval` | Параметр исходного C-объявления. |

```c
redisContext * redisConnectWithTimeout ( const char * ip , int port , const struct timeval tv )
```

**Native result:** `redisContext *`.

**Фрагмент исходного примера:**

```c

struct timeval timeout = { 1, 500000 }; // 1.5 seconds
if (isunix) {
    c = redisConnectUnixWithTimeout(hostname, timeout);
} else {
    c = redisConnectWithTimeout(hostname, port, timeout);
}
if (c == NULL || c->err) {
    if (c) {
        printf("Connection error: %s\n", c->errstr);
        redisFree(c);
    } else {
        printf("Connection error: can't allocate redis context\n");
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Форма вызова:**

```lm2
db\redis\hiredis\redisConnectWithTimeout(ip := input_ip; port := input_port; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:301](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L301) · [example.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d3ce92b3f6ff183"></a>
## `redisContextConnectBindTcp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `addr` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |
| `timeout` | `const struct timeval *` | Параметр исходного C-объявления. |
| `source_addr` | `const char *` | Параметр исходного C-объявления. |

```c
int redisContextConnectBindTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout , const char * source_addr )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisContextConnectBindTcp(c := input_c; addr := input_addr; port := input_port; timeout := input_timeout; source_addr := input_source_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_755dc136337c847d"></a>
## `redisContextConnectTcp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `addr` | `const char *` | Параметр исходного C-объявления. |
| `port` | `int` | Параметр исходного C-объявления. |
| `timeout` | `const struct timeval *` | Параметр исходного C-объявления. |

```c
int redisContextConnectTcp ( redisContext * c , const char * addr , int port , const struct timeval * timeout )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisContextConnectTcp(c := input_c; addr := input_addr; port := input_port; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:46](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c80eaa03ef3b2bda"></a>
## `redisContextConnectUnix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `path` | `const char *` | Параметр исходного C-объявления. |
| `timeout` | `const struct timeval *` | Параметр исходного C-объявления. |

```c
int redisContextConnectUnix ( redisContext * c , const char * path , const struct timeval * timeout )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisContextConnectUnix(c := input_c; path := input_path; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:50](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9af3248c2275f09"></a>
## `redisContextSetTcpUserTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `timeout` | `unsigned int` | Параметр исходного C-объявления. |

```c
int redisContextSetTcpUserTimeout ( redisContext * c , unsigned int timeout )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisContextSetTcpUserTimeout(c := input_c; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:55](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08d3713f7c867bd6"></a>
## `redisContextSetTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `tv` | `const struct timeval` | Параметр исходного C-объявления. |

```c
int redisContextSetTimeout ( redisContext * c , const struct timeval tv )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisContextSetTimeout(c := input_c; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_128bca8e69906960"></a>
## `redisCreateSSLContext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cacert_filename` | `const char *` | Параметр исходного C-объявления. |
| `capath` | `const char *` | Параметр исходного C-объявления. |
| `cert_filename` | `const char *` | Параметр исходного C-объявления. |
| `private_key_filename` | `const char *` | Параметр исходного C-объявления. |
| `server_name` | `const char *` | Параметр исходного C-объявления. |
| `error` | `redisSSLContextError *` | Параметр исходного C-объявления. |

```c
redisSSLContext * redisCreateSSLContext ( const char * cacert_filename , const char * capath , const char * cert_filename , const char * private_key_filename , const char * server_name , redisSSLContextError * error )
```

Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL.

cacert_filename — это необязательное имя файла сертификата/пакета CA, который необходимо загрузить и использовать для проверки.

capath — это необязательный путь к каталогу, в котором файлы доверенных сертификатов CA хранятся в structure, совместимой с OpenSSL.

cert_filename и private_key_filename — это необязательные имена сертификата на стороне клиента и файлов private key, которые используются для аутентификации. Их необходимо либо указать, либо опустить.

server_name является необязательным и будет использоваться в качестве указания имени сервера (SNI) TLS extension. Обратите внимание, что он не сопоставляется с сертификатом, который представляет одноранговый узел: чтобы привязать соединение к определенному идентификатору однорангового узла, используйте redisCreateSSLContextWithOptions() с опцией verify_name.

Если ошибка не равна нулю, она будет заполнена в случае сбоя создания context (возврат инициализации context NULL).

redisSSLContext helper.

**Native result:** `redisSSLContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisCreateSSLContext(cacert_filename := input_cacert_filename; capath := input_capath; cert_filename := input_cert_filename; private_key_filename := input_private_key_filename; server_name := input_server_name; error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ssl.c:247](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L247) · [hiredis_ssl.h:117](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L117) · [hiredis_ssl.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L140)


<a id="method-capi_45a93c32c3d73347"></a>
## `redisCreateSSLContextWithOptions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `options` | `redisSSLOptions *` | Параметр исходного C-объявления. |
| `error` | `redisSSLContextError *` | Параметр исходного C-объявления. |

```c
redisSSLContext * redisCreateSSLContextWithOptions ( redisSSLOptions * options , redisSSLContextError * error )
```

Вспомогательная function для инициализации context OpenSSL, который можно использовать для инициации соединений SSL. Это более расширяемая версия redisCreateSSLContext().

options содержит structure используемых опций SSL.

Если ошибка не равна нулю, она будет заполнена в случае сбоя создания context (возврат NULL).

**Native result:** `redisSSLContext *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisCreateSSLContextWithOptions(options := input_options; error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis_ssl.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L144) · [hiredis_ssl.h:153](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L153)


<a id="method-capi_955be16b68d646f4"></a>
## `redisEnableKeepAlive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |

```c
int redisEnableKeepAlive ( redisContext * c )
```

Включите соединение KeepAlive.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisEnableKeepAlive(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:961](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L961) · [hiredis.h:325](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L325)


<a id="method-capi_7f76854790dd2ded"></a>
## `redisEnableKeepAliveWithInterval`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `interval` | `int` | Параметр исходного C-объявления. |

```c
int redisEnableKeepAliveWithInterval ( redisContext * c , int interval )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisEnableKeepAliveWithInterval(c := input_c; interval := input_interval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:326](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L326)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d3cb82f2fc80432"></a>
## `redisFormatCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `target` | `char * *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
int redisFormatCommand ( char * * target , const char * format , ... )
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [hiredis.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b605fa0d5546549d"></a>
## `redisFormatCommandArgv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `target` | `char * *` | Параметр исходного C-объявления. |
| `argc` | `int` | Параметр исходного C-объявления. |
| `argv` | `const char * *` | Параметр исходного C-объявления. |
| `argvlen` | `const size_t *` | Параметр исходного C-объявления. |

```c
long long redisFormatCommandArgv ( char * * target , int argc , const char * * argv , const size_t * argvlen )
```

Отформатируйте команду в соответствии с протоколом Redis. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

**Native result:** `long long`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisFormatCommandArgv(target := input_target; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:644](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L644) · [hiredis.h:142](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L142)


<a id="method-capi_4a84191e1a0e863d"></a>
## `redisFormatSdsCommandArgv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `target` | `sds *` | Параметр исходного C-объявления. |
| `argc` | `int` | Параметр исходного C-объявления. |
| `argv` | `const char * *` | Параметр исходного C-объявления. |
| `argvlen` | `const size_t *` | Параметр исходного C-объявления. |

```c
long long redisFormatSdsCommandArgv ( sds * target , int argc , const char * * argv , const size_t * argvlen )
```

Отформатируйте команду по протоколу Redis, используя string sds и sdscatfmt для обработки argument. Эта function принимает количество argument, array с argument и array с их длинами. Если для последнего установлено значение NULL, strlen будет использоваться для вычисления длин argument.

**Native result:** `long long`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisFormatSdsCommandArgv(target := input_target; argc := input_argc; argv := input_argv; argvlen := input_argvlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:587](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L587) · [hiredis.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L143)


<a id="method-capi_14aab942ef923835"></a>
## `redisFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |

```c
void redisFree ( redisContext * c )
```

**Native result:** `void`.

**Фрагмент исходного примера:**

```c
    c = redisConnectWithTimeout(hostname, port, timeout);
}
if (c == NULL || c->err) {
    if (c) {
        printf("Connection error: %s\n", c->errstr);
        redisFree(c);
    } else {
        printf("Connection error: can't allocate redis context\n");
    }
    exit(1);
}

/* PING server */
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis по host/port либо через socket Unix; по умолчанию 127.0.0.1:6379.

**Форма вызова:**

```lm2
db\redis\hiredis\redisFree(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:328](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L328) · [example.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example.c#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f2e9b9f58f0ccdd"></a>
## `redisFreeCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cmd` | `char *` | Параметр исходного C-объявления. |

```c
void redisFreeCommand ( char * cmd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisFreeCommand(cmd := input_cmd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5f503659de112ca"></a>
## `redisFreeKeepFd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |

```c
redisFD redisFreeKeepFd ( redisContext * c )
```

**Native result:** `redisFD`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisFreeKeepFd(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:329](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L329)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fbc98851836ec6dd"></a>
## `redisFreeSSLContext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `redis_ssl_ctx` | `redisSSLContext *` | Параметр исходного C-объявления. |

```c
void redisFreeSSLContext ( redisSSLContext * redis_ssl_ctx )
```

Освободите ранее созданный context OpenSSL.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisFreeSSLContext(redis_ssl_ctx := input_redis_ssl_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis_ssl.h:156](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L156) · [hiredis_ssl.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L159)


<a id="method-capi_4b805eb7ae50ca2a"></a>
## `redisFreeSdsCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cmd` | `sds` | Параметр исходного C-объявления. |

```c
void redisFreeSdsCommand ( sds cmd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisFreeSdsCommand(cmd := input_cmd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:145](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7ac7d2f306ce3e6"></a>
## `redisGetReply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `reply` | `void * *` | Параметр исходного C-объявления. |

```c
int redisGetReply ( redisContext * c , void * * reply )
```

В context блокировки эта function сначала проверяет, есть ли неиспользованные ответы для возврата, и возвращает один, если да. В противном случае он сбрасывает output buffer в socket и читает до тех пор, пока не получит ответ. В неблокирующем context он будет возвращать неиспользованные ответы до тех пор, пока их больше не останется.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisGetReply(c := input_c; reply := input_reply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:333](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L333) · [hiredis.h:337](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L337)


<a id="method-capi_fa0c23fefdb1d5e7"></a>
## `redisGetReplyFromReader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `reply` | `void * *` | Параметр исходного C-объявления. |

```c
int redisGetReplyFromReader ( redisContext * c , void * * reply )
```

Получите ответ от нашего читателя или укажите ошибку в context.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisGetReplyFromReader(c := input_c; reply := input_reply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:1051](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L1051) · [hiredis.h:338](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L338)


<a id="method-capi_5b6ff81e5e32a64c"></a>
## `redisInitOpenSSL`

### Аргументы

Без аргументов.

```c
int redisInitOpenSSL ( void )
```

Вспомогательная function для инициализации библиотеки OpenSSL.

OpenSSL требует однократной инициализации, прежде чем его можно будет использовать. Вызывающая сторона должна вызывать эту function только один раз и только в том случае, если OpenSSL не инициализирован напрямую где-либо еще.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisInitOpenSSL()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [hiredis_ssl.h:108](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L108) · [hiredis_ssl.h:115](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L115)


<a id="method-capi_881242c51dc4465a"></a>
## `redisInitiateSSL`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `ssl` | `struct ssl_st *` | Параметр исходного C-объявления. |

```c
int redisInitiateSSL ( redisContext * c , struct ssl_st * ssl )
```

Инициируйте согласование SSL/TLS  для предоставленного object OpenSSL SSL.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisInitiateSSL(c := input_c; ssl := input_ssl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis_ssl.h:171](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L171) · [hiredis_ssl.h:175](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L175)


<a id="method-capi_bbf6dab8cef20c5c"></a>
## `redisInitiateSSLWithContext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `redis_ssl_ctx` | `redisSSLContext *` | Параметр исходного C-объявления. |

```c
int redisInitiateSSLWithContext ( redisContext * c , redisSSLContext * redis_ssl_ctx )
```

Запустите SSL на существующем redisContext.

Это похоже на redisInitiateSSL(), но не требует, чтобы вызывающая сторона напрямую взаимодействовала с OpenSSL, а вместо этого использует redisSSLContext, ранее созданный с помощью redisCreateSSLContext().

Обертка redisSSLConnect() для пользователей, которые используют redisSSLContext и не управляют собственными object SSL.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisInitiateSSLWithContext(c := input_c; redis_ssl_ctx := input_redis_ssl_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ssl.c:503](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L503) · [hiredis_ssl.h:161](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L161) · [hiredis_ssl.h:169](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L169)


<a id="method-capi_6d2b8c8fc8f22c10"></a>
## `redisIvykisAddRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisIvykisAddRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisIvykisAddRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ivykis.h:22](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L22)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5344a5e34dddbe7a"></a>
## `redisIvykisAddWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisIvykisAddWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisIvykisAddWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ivykis.h:32](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L32)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_803804b828958406"></a>
## `redisIvykisAttach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
static int redisIvykisAttach ( redisAsyncContext * ac )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisIvykisAttach(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ivykis.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad04ea2705820db9"></a>
## `redisIvykisCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisIvykisCleanup ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisIvykisCleanup(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ivykis.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f15ba7c54ba3f3dd"></a>
## `redisIvykisDelRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisIvykisDelRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisIvykisDelRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ivykis.h:27](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L27)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a420727fbda1435"></a>
## `redisIvykisDelWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisIvykisDelWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisIvykisDelWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ivykis.h:37](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L37)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc3a8b21b9b1293c"></a>
## `redisIvykisReadEvent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
static void redisIvykisReadEvent ( void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisIvykisReadEvent(arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ivykis.h:12](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L12)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_930d0977ca12c002"></a>
## `redisIvykisWriteEvent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
static void redisIvykisWriteEvent ( void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisIvykisWriteEvent(arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ivykis.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/ivykis.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a890f2e8ae171a5"></a>
## `redisKeepAlive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `interval` | `int` | Параметр исходного C-объявления. |

```c
int redisKeepAlive ( redisContext * c , int interval )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisKeepAlive(c := input_c; interval := input_interval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:51](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02a4049c28ffb981"></a>
## `redisLibevAddRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibevAddRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevAddRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f5f29223203528c"></a>
## `redisLibevAddWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibevAddWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevAddWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:89](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d697c81ed25abb1d"></a>
## `redisLibevAttach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `EV_P_ redisAsyncContext *` | Параметр исходного C-объявления. |

```c
static int redisLibevAttach ( EV_P_ redisAsyncContext * ac )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevAttach(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:151](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d87d56092f09fcd"></a>
## `redisLibevCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibevCleanup ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevCleanup(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:119](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc3a4bc04700f739"></a>
## `redisLibevDelRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibevDelRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevDelRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa768db5a9553699"></a>
## `redisLibevDelWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibevDelWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevDelWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:100](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8556d3d5c1bc4691"></a>
## `redisLibevReadEvent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `watcher` | `EV_P_ ev_io *` | Параметр исходного C-объявления. |
| `revents` | `int` | Параметр исходного C-объявления. |

```c
static void redisLibevReadEvent ( EV_P_ ev_io * watcher , int revents )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevReadEvent(watcher := input_watcher; revents := input_revents)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:47](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54cea881b9a358c0"></a>
## `redisLibevSetTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `tv` | `struct timeval` | Параметр исходного C-объявления. |

```c
static void redisLibevSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevSetTimeout(privdata := input_privdata; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7e12583337ca943"></a>
## `redisLibevStopTimer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibevStopTimer ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevStopTimer(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:111](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3e309904b2c4613"></a>
## `redisLibevTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `timer` | `EV_P_ ev_timer *` | Параметр исходного C-объявления. |
| `revents` | `int` | Параметр исходного C-объявления. |

```c
static void redisLibevTimeout ( EV_P_ ev_timer * timer , int revents )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevTimeout(timer := input_timer; revents := input_revents)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:127](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd6cf4616ddb9db4"></a>
## `redisLibevWriteEvent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `watcher` | `EV_P_ ev_io *` | Параметр исходного C-объявления. |
| `revents` | `int` | Параметр исходного C-объявления. |

```c
static void redisLibevWriteEvent ( EV_P_ ev_io * watcher , int revents )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibevWriteEvent(watcher := input_watcher; revents := input_revents)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libev.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libev.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c09ff19cea7bfc0"></a>
## `redisLibeventAddRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibeventAddRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibeventAddRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libevent.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af62d21f7f06c418"></a>
## `redisLibeventAddWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibeventAddWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibeventAddWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libevent.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6e4e6e5477893e9"></a>
## `redisLibeventAttach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `base` | `struct event_base *` | Параметр исходного C-объявления. |

```c
static int redisLibeventAttach ( redisAsyncContext * ac , struct event_base * base )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibeventAttach(ac := input_ac; base := input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libevent.h:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c42ca7051f0207bf"></a>
## `redisLibeventCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibeventCleanup ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibeventCleanup(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfd091d35727bf0c"></a>
## `redisLibeventDelRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibeventDelRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibeventDelRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acc6f5d049aaac6a"></a>
## `redisLibeventDelWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibeventDelWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibeventDelWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libevent.h:118](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7ee98ea449cf96e8"></a>
## `redisLibeventDestroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `e` | `redisLibeventEvents *` | Параметр исходного C-объявления. |

```c
static void redisLibeventDestroy ( redisLibeventEvents * e )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibeventDestroy(e := input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libevent.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6831c51d87ce20ec"></a>
## `redisLibeventHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `evutil_socket_t` | Параметр исходного C-объявления. |
| `event` | `short` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibeventHandler ( evutil_socket_t fd , short event , void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibeventHandler(fd := input_fd; event := input_event; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libevent.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11c24d239d2f500f"></a>
## `redisLibeventSetTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `tv` | `struct timeval` | Параметр исходного C-объявления. |

```c
static void redisLibeventSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibeventSetTimeout(privdata := input_privdata; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libevent.h:138](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f5c3504e33072eee"></a>
## `redisLibeventUpdate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `flag` | `short` | Параметр исходного C-объявления. |
| `isRemove` | `int` | Параметр исходного C-объявления. |

```c
static void redisLibeventUpdate ( void * privdata , short flag , int isRemove )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibeventUpdate(privdata := input_privdata; flag := input_flag; isRemove := input_isRemove)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libevent.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0fa11ede812434e4"></a>
## `redisLibhvAddRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibhvAddRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibhvAddRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libhv.h:25](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L25)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6964d195f2d3ff73"></a>
## `redisLibhvAddWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibhvAddWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibhvAddWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libhv.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_512c7fb10db7b3e9"></a>
## `redisLibhvAttach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `loop` | `hloop_t *` | Параметр исходного C-объявления. |

```c
static int redisLibhvAttach ( redisAsyncContext * ac , hloop_t * loop )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibhvAttach(ac := input_ac; loop := input_loop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libhv.h:87](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_182d170259738625"></a>
## `redisLibhvCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibhvCleanup ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibhvCleanup(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libhv.h:45](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L45)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7422f34038b6941d"></a>
## `redisLibhvDelRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibhvDelRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibhvDelRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libhv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a83fa4edba7662e2"></a>
## `redisLibhvDelWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibhvDelWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibhvDelWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libhv.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a68bcc66ed08af3e"></a>
## `redisLibhvHandleEvents`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `io` | `hio_t *` | Параметр исходного C-объявления. |

```c
static void redisLibhvHandleEvents ( hio_t * io )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibhvHandleEvents(io := input_io)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libhv.h:13](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L13)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_078c112a5b96652b"></a>
## `redisLibhvSetTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `tv` | `struct timeval` | Параметр исходного C-объявления. |

```c
static void redisLibhvSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibhvSetTimeout(privdata := input_privdata; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libhv.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f74289522acbe4c3"></a>
## `redisLibhvTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `timer` | `htimer_t *` | Параметр исходного C-объявления. |

```c
static void redisLibhvTimeout ( htimer_t * timer )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibhvTimeout(timer := input_timer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libhv.h:57](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libhv.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39983d8dd78b434c"></a>
## `redisLibsdeventAddRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibsdeventAddRead ( void * userdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibsdeventAddRead(userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libsdevent.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_757142c2eface892"></a>
## `redisLibsdeventAddWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibsdeventAddWrite ( void * userdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibsdeventAddWrite(userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libsdevent.h:94](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0213ccb5fa33199a"></a>
## `redisLibsdeventAttach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `event` | `struct sd_event *` | Параметр исходного C-объявления. |

```c
static int redisLibsdeventAttach ( redisAsyncContext * ac , struct sd_event * event )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibsdeventAttach(ac := input_ac; event := input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libsdevent.h:147](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7ce0a505eccb1aa"></a>
## `redisLibsdeventCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibsdeventCleanup ( void * userdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibsdeventCleanup(userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libsdevent.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc13878078c43c12"></a>
## `redisLibsdeventDelRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibsdeventDelRead ( void * userdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibsdeventDelRead(userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libsdevent.h:82](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bf028fa7dbefae66"></a>
## `redisLibsdeventDelWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibsdeventDelWrite ( void * userdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibsdeventDelWrite(userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libsdevent.h:110](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3eee01950962774b"></a>
## `redisLibsdeventDestroy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `e` | `redisLibsdeventEvents *` | Параметр исходного C-объявления. |

```c
static void redisLibsdeventDestroy ( redisLibsdeventEvents * e )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibsdeventDestroy(e := input_e)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libsdevent.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47223b057b754518"></a>
## `redisLibsdeventHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sd_event_source *` | Параметр исходного C-объявления. |
| `fd` | `int` | Параметр исходного C-объявления. |
| `event` | `uint32_t` | Параметр исходного C-объявления. |
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
static int redisLibsdeventHandler ( sd_event_source * s , int fd , uint32_t event , void * userdata )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibsdeventHandler(s := input_s; fd := input_fd; event := input_event; userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libsdevent.h:39](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L39)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ed609415ae2b81f"></a>
## `redisLibsdeventSetTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `userdata` | `void *` | Параметр исходного C-объявления. |
| `tv` | `struct timeval` | Параметр исходного C-объявления. |

```c
static void redisLibsdeventSetTimeout ( void * userdata , struct timeval tv )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibsdeventSetTimeout(userdata := input_userdata; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libsdevent.h:136](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02bca6d5c05d6513"></a>
## `redisLibsdeventTimeoutHandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sd_event_source *` | Параметр исходного C-объявления. |
| `usec` | `uint64_t` | Параметр исходного C-объявления. |
| `userdata` | `void *` | Параметр исходного C-объявления. |

```c
static int redisLibsdeventTimeoutHandler ( sd_event_source * s , uint64_t usec , void * userdata )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibsdeventTimeoutHandler(s := input_s; usec := input_usec; userdata := input_userdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libsdevent.h:31](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libsdevent.h#L31)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11147d9c163b7a08"></a>
## `redisLibuvAddRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibuvAddRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibuvAddRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:30](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ee686d3535eca00"></a>
## `redisLibuvAddWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibuvAddWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibuvAddWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:56](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0903a6bfd11a53df"></a>
## `redisLibuvAttach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `loop` | `uv_loop_t *` | Параметр исходного C-объявления. |

```c
static int redisLibuvAttach ( redisAsyncContext * ac , uv_loop_t * loop )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibuvAttach(ac := input_ac; loop := input_loop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_876b7bc4111d9397"></a>
## `redisLibuvCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibuvCleanup ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibuvCleanup(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:130](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19d5e8b55e0611ec"></a>
## `redisLibuvDelRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibuvDelRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibuvDelRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:43](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc56578a3e0ac071"></a>
## `redisLibuvDelWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisLibuvDelWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibuvDelWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_afd9b90c2c11f934"></a>
## `redisLibuvPoll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handle` | `uv_poll_t *` | Параметр исходного C-объявления. |
| `status` | `int` | Параметр исходного C-объявления. |
| `events` | `int` | Параметр исходного C-объявления. |

```c
static void redisLibuvPoll ( uv_poll_t * handle , int status , int events )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibuvPoll(handle := input_handle; status := input_status; events := input_events)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2525806e8b941f68"></a>
## `redisLibuvSetTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `tv` | `struct timeval` | Параметр исходного C-объявления. |

```c
static void redisLibuvSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibuvSetTimeout(privdata := input_privdata; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51f37cf36ff3fa1f"></a>
## `redisLibuvTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `timer` | `uv_timer_t *` | Параметр исходного C-объявления. |
| `status` | `int` | Параметр исходного C-объявления. |

```c
static void redisLibuvTimeout ( uv_timer_t * timer , int status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisLibuvTimeout(timer := input_timer; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libuv.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/libuv.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93e33681b3af9750"></a>
## `redisMacOSAddRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisMacOSAddRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisMacOSAddRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [macosx.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2695bb2b37d2fcd6"></a>
## `redisMacOSAddWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisMacOSAddWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisMacOSAddWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [macosx.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba029d60e4b996f1"></a>
## `redisMacOSAsyncCallback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `CFSocketRef __unused` | Параметр исходного C-объявления. |
| `callbackType` | `CFSocketCallBackType` | Параметр исходного C-объявления. |
| `address` | `CFDataRef __unused` | Параметр исходного C-объявления. |
| `data` | `const void __unused *` | Параметр исходного C-объявления. |
| `info` | `void *` | Параметр исходного C-объявления. |

```c
static void redisMacOSAsyncCallback ( CFSocketRef __unused s , CFSocketCallBackType callbackType , CFDataRef __unused address , const void __unused * data , void * info )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisMacOSAsyncCallback(s := input_s; callbackType := input_callbackType; address := input_address; data := input_data; info := input_info)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [macosx.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16f3d21c09ed15a4"></a>
## `redisMacOSAttach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `redisAsyncCtx` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `runLoop` | `CFRunLoopRef` | Параметр исходного C-объявления. |

```c
static int redisMacOSAttach ( redisAsyncContext * redisAsyncCtx , CFRunLoopRef runLoop )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisMacOSAttach(redisAsyncCtx := input_redisAsyncCtx; runLoop := input_runLoop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [macosx.h:105](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a6f21834bd8d1de"></a>
## `redisMacOSCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisMacOSCleanup ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisMacOSCleanup(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [macosx.h:83](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0622d992e302e6d"></a>
## `redisMacOSDelRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisMacOSDelRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisMacOSDelRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [macosx.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf81fd622f32f667"></a>
## `redisMacOSDelWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static void redisMacOSDelWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisMacOSDelWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [macosx.h:78](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/macosx.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ad03d3962b1d439"></a>
## `redisModuleAddRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static inline void redisModuleAddRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleAddRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:36](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L36)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9eb677e93dfe3e5e"></a>
## `redisModuleAddWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static inline void redisModuleAddWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleAddWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0f05508d838d2e2"></a>
## `redisModuleAttach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `module_ctx` | `RedisModuleCtx *` | Параметр исходного C-объявления. |

```c
static inline int redisModuleAttach ( redisAsyncContext * ac , RedisModuleCtx * module_ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleAttach(ac := input_ac; module_ctx := input_module_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:113](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_57cf7dc4da8adab9"></a>
## `redisModuleCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static inline void redisModuleCleanup ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleCleanup(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:76](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_512bbb171abeae85"></a>
## `redisModuleCompatibilityCheck`

### Аргументы

Без аргументов.

```c
static inline int redisModuleCompatibilityCheck ( void )
```

Проверьте, совместима ли версия Redis с адаптером.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleCompatibilityCheck()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [redismoduleapi.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L102) · [redismoduleapi.h:103](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L103)


<a id="method-capi_058c456774b376fc"></a>
## `redisModuleDelRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static inline void redisModuleDelRead ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleDelRead(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1f7947ecaa73fd3"></a>
## `redisModuleDelWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static inline void redisModuleDelWrite ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleDelWrite(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a2392adc836261a"></a>
## `redisModuleReadEvent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `int` | Параметр исходного C-объявления. |
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `mask` | `int` | Параметр исходного C-объявления. |

```c
static inline void redisModuleReadEvent ( int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleReadEvent(fd := input_fd; privdata := input_privdata; mask := input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:20](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L20)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a9e5f631d07221ae"></a>
## `redisModuleSetTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `tv` | `struct timeval` | Параметр исходного C-объявления. |

```c
static inline void redisModuleSetTimeout ( void * privdata , struct timeval tv )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleSetTimeout(privdata := input_privdata; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:92](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b45cf12e162eb917"></a>
## `redisModuleStopTimer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static inline void redisModuleStopTimer ( void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleStopTimer(privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5e9bf1dc624607b2"></a>
## `redisModuleTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `RedisModuleCtx *` | Параметр исходного C-объявления. |
| `privdata` | `void *` | Параметр исходного C-объявления. |

```c
static inline void redisModuleTimeout ( RedisModuleCtx * ctx , void * privdata )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleTimeout(ctx := input_ctx; privdata := input_privdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:84](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bceb9a0ad00e5ed"></a>
## `redisModuleWriteEvent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `int` | Параметр исходного C-объявления. |
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `mask` | `int` | Параметр исходного C-объявления. |

```c
static inline void redisModuleWriteEvent ( int fd , void * privdata , int mask )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisModuleWriteEvent(fd := input_fd; privdata := input_privdata; mask := input_mask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [redismoduleapi.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/redismoduleapi.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8c1f4162486ba59"></a>
## `redisNetClose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |

```c
void redisNetClose ( redisContext * c )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisNetClose(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:40](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L40)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_596f8725306fd670"></a>
## `redisNetRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `buf` | `char *` | Параметр исходного C-объявления. |
| `bufcap` | `size_t` | Параметр исходного C-объявления. |

```c
ssize_t redisNetRead ( redisContext * c , char * buf , size_t bufcap )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisNetRead(c := input_c; buf := input_buf; bufcap := input_bufcap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:41](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34fec9fb989d494c"></a>
## `redisNetWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |

```c
ssize_t redisNetWrite ( redisContext * c )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisNetWrite(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:42](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L42)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43dd209abb78b890"></a>
## `redisPollAddRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Параметр исходного C-объявления. |

```c
static void redisPollAddRead ( void * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisPollAddRead(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [poll.h:129](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8ee4f1a9f53c0f8"></a>
## `redisPollAddWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Параметр исходного C-объявления. |

```c
static void redisPollAddWrite ( void * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisPollAddWrite(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [poll.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da040babca26d447"></a>
## `redisPollAttach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
static int redisPollAttach ( redisAsyncContext * ac )
```

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
    /* Let *c leak for now... */
    printf("Error: %s\n", c->errstr);
    return 1;
}

redisPollAttach(c);
redisAsyncSetConnectCallback(c,connectCallback);
redisAsyncSetDisconnectCallback(c,disconnectCallback);
redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
while (!exit_loop)
{
    redisPollTick(c, 0.1);
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова:**

```lm2
db\redis\hiredis\redisPollAttach(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [poll.h:166](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L166) · [example-poll.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e473b63e32f63b44"></a>
## `redisPollCleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Параметр исходного C-объявления. |

```c
static void redisPollCleanup ( void * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisPollCleanup(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [poll.h:149](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a7aa526e2cc8594"></a>
## `redisPollDelRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Параметр исходного C-объявления. |

```c
static void redisPollDelRead ( void * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisPollDelRead(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [poll.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4470f35adac0394"></a>
## `redisPollDelWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Параметр исходного C-объявления. |

```c
static void redisPollDelWrite ( void * data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisPollDelWrite(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [poll.h:144](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_747b5fe698787578"></a>
## `redisPollGetNow`

### Аргументы

Без аргументов.

```c
static double redisPollGetNow ( void )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisPollGetNow()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [poll.h:34](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L34)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2bfe5df84cc577d6"></a>
## `redisPollScheduleTimer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `void *` | Параметр исходного C-объявления. |
| `tv` | `struct timeval` | Параметр исходного C-объявления. |

```c
static void redisPollScheduleTimer ( void * data , struct timeval tv )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisPollScheduleTimer(data := input_data; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [poll.h:159](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84c7c7d74a5b2376"></a>
## `redisPollTick`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `timeout` | `double` | Параметр исходного C-объявления. |

```c
static int redisPollTick ( redisAsyncContext * ac , double timeout )
```

Опрос io, обработка любых ожидающих callback. argument timeout может быть положительным для ожидания максимального заданного времени для IO, нулевым для опроса или отрицательным для бесконечного ожидания.

**Native result:** `int`.

**Фрагмент исходного примера:**

```c
    redisAsyncSetDisconnectCallback(c,disconnectCallback);
    redisAsyncCommand(c, NULL, NULL, "SET key %b", argv[argc-1], strlen(argv[argc-1]));
    redisAsyncCommand(c, getCallback, (char*)"end-1", "GET key");
    while (!exit_loop)
    {
        redisPollTick(c, 0.1);
    }
    return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause. Пример не запускался (NOT_RUN). Условия запуска: Redis на 127.0.0.1:6379; значение для SET берётся из последнего argv.

**Форма вызова:**

```lm2
db\redis\hiredis\redisPollTick(ac := input_ac; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [poll.h:49](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L49) · [poll.h:52](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L52) · [example-poll.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/hiredis/examples/example-poll.c#L59)


<a id="method-capi_8e22746b40b4a3f1"></a>
## `redisPollTimevalToDouble`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tv` | `struct timeval *` | Параметр исходного C-объявления. |

```c
static double redisPollTimevalToDouble ( struct timeval * tv )
```

**Native result:** `double`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisPollTimevalToDouble(tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [poll.h:28](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/poll.h#L28)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24f2ad1183e3ec27"></a>
## `redisReaderCreate`

### Аргументы

Без аргументов.

```c
redisReader * redisReaderCreate ( void )
```

**Native result:** `redisReader *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisReaderCreate()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [hiredis.h:134](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b43120338b695dd9"></a>
## `redisReaderCreateWithFunctions`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fn` | `redisReplyObjectFunctions *` | Параметр исходного C-объявления. |

```c
redisReader * redisReaderCreateWithFunctions ( redisReplyObjectFunctions * fn )
```

Публичный API для анализатора протокола.

**Native result:** `redisReader *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisReaderCreateWithFunctions(fn := input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [read.h:120](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L120) · [read.h:121](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L121)


<a id="method-capi_c5165d3c00919540"></a>
## `redisReaderFeed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `redisReader *` | Параметр исходного C-объявления. |
| `buf` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
int redisReaderFeed ( redisReader * r , const char * buf , size_t len )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisReaderFeed(r := input_r; buf := input_buf; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [read.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d82c0eef00b0154"></a>
## `redisReaderFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `redisReader *` | Параметр исходного C-объявления. |

```c
void redisReaderFree ( redisReader * r )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisReaderFree(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [read.h:122](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79e1f0601dcfe170"></a>
## `redisReaderGetReply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `redisReader *` | Параметр исходного C-объявления. |
| `reply` | `void * *` | Параметр исходного C-объявления. |

```c
int redisReaderGetReply ( redisReader * r , void * * reply )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisReaderGetReply(r := input_r; reply := input_reply)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [read.h:124](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/read.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44152a5735857fa5"></a>
## `redisReconnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |

```c
int redisReconnect ( redisContext * c )
```

Восстановите данный context, используя сохраненную информацию.

При этом повторно используются те же параметры подключения, что и при первоначальном подключении.
хост, IP (или путь), timeout и адрес привязки используются повторно, flag используются без изменений из существующего context.

Возвращает REDIS_OK при успешном подключении или REDIS_ERR в противном случае.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisReconnect(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:312](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L312) · [hiredis.h:321](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L321)


<a id="method-capi_568167b3f322b8d6"></a>
## `redisSSLContextGetError`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `error` | `redisSSLContextError` | Параметр исходного C-объявления. |

```c
const char * redisSSLContextGetError ( redisSSLContextError error )
```

Возвращает сообщение об ошибке, соответствующее указанному error code.

redisSSLContext Уничтожение вспомогательного context.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisSSLContextGetError(error := input_error)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ssl.c:198](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/ssl.c#L198) · [hiredis_ssl.h:102](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L102) · [hiredis_ssl.h:106](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis_ssl.h#L106)


<a id="method-capi_689f3fd55904c3b9"></a>
## `redisSetPushCallback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `fn` | `redisPushFn *` | Параметр исходного C-объявления. |

```c
redisPushFn * redisSetPushCallback ( redisContext * c , redisPushFn * fn )
```

Установите предоставленный пользователем RESP3 PUSH handler и верните любой старый набор.

**Native result:** `redisPushFn *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisSetPushCallback(c := input_c; fn := input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:971](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L971) · [hiredis.h:323](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L323)


<a id="method-capi_45f0944409996f9b"></a>
## `redisSetTcpNoDelay`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |

```c
int redisSetTcpNoDelay ( redisContext * c )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisSetTcpNoDelay(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [net.h:54](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/net.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fab36c0cf739fdb4"></a>
## `redisSetTcpUserTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `timeout` | `unsigned int` | Параметр исходного C-объявления. |

```c
int redisSetTcpUserTimeout ( redisContext * c , unsigned int timeout )
```

Установите опцию socket TCP_USER_TIMEOUT.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisSetTcpUserTimeout(c := input_c; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:966](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L966) · [hiredis.h:327](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L327)


<a id="method-capi_88032263b64c4a77"></a>
## `redisSetTimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `tv` | `const struct timeval` | Параметр исходного C-объявления. |

```c
int redisSetTimeout ( redisContext * c , const struct timeval tv )
```

Установите timeout чтения/записи для блокирующего socket.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisSetTimeout(c := input_c; tv := input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.c:950](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.c#L950) · [hiredis.h:324](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L324)


<a id="method-capi_e21ced71d3f77542"></a>
## `redis_source_add_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `gpointer` | Параметр исходного C-объявления. |

```c
static void redis_source_add_read ( gpointer data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redis_source_add_read(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [glib.h:17](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L17)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4add2314b4811bfb"></a>
## `redis_source_add_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `gpointer` | Параметр исходного C-объявления. |

```c
static void redis_source_add_write ( gpointer data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redis_source_add_write(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [glib.h:35](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L35)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d79dc39de175364d"></a>
## `redis_source_check`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `source` | `GSource *` | Параметр исходного C-объявления. |

```c
static gboolean redis_source_check ( GSource * source )
```

**Native result:** `gboolean`.

**Форма вызова:**

```lm2
db\redis\hiredis\redis_source_check(source := input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [glib.h:81](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34b877c2c0ab18a9"></a>
## `redis_source_cleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `gpointer` | Параметр исходного C-объявления. |

```c
static void redis_source_cleanup ( gpointer data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redis_source_cleanup(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [glib.h:53](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41b5d1a93d1a3243"></a>
## `redis_source_del_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `gpointer` | Параметр исходного C-объявления. |

```c
static void redis_source_del_read ( gpointer data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redis_source_del_read(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [glib.h:26](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L26)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c447784ef3bbdf40"></a>
## `redis_source_del_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `gpointer` | Параметр исходного C-объявления. |

```c
static void redis_source_del_write ( gpointer data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redis_source_del_write(data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [glib.h:44](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6ba2717bf01f030"></a>
## `redis_source_dispatch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `source` | `GSource *` | Параметр исходного C-объявления. |
| `callback` | `GSourceFunc` | Параметр исходного C-объявления. |
| `user_data` | `gpointer` | Параметр исходного C-объявления. |

```c
static gboolean redis_source_dispatch ( GSource * source , GSourceFunc callback , gpointer user_data )
```

**Native result:** `gboolean`.

**Форма вызова:**

```lm2
db\redis\hiredis\redis_source_dispatch(source := input_source; callback := input_callback; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [glib.h:88](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_058192825da3ede6"></a>
## `redis_source_finalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `source` | `GSource *` | Параметр исходного C-объявления. |

```c
static void redis_source_finalize ( GSource * source )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\redis_source_finalize(source := input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [glib.h:112](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff9f3f142ed2ba79"></a>
## `redis_source_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |

```c
static GSource * redis_source_new ( redisAsyncContext * ac )
```

**Native result:** `GSource *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redis_source_new(ac := input_ac)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [glib.h:123](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93d55d746da9d125"></a>
## `redis_source_prepare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `source` | `GSource *` | Параметр исходного C-объявления. |
| `timeout_` | `gint *` | Параметр исходного C-объявления. |

```c
static gboolean redis_source_prepare ( GSource * source , gint * timeout_ )
```

**Native result:** `gboolean`.

**Форма вызова:**

```lm2
db\redis\hiredis\redis_source_prepare(source := input_source; timeout_ := input_timeout_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [glib.h:72](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/adapters/glib.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dbfbe2817adb86ab"></a>
## `redisvAppendCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `ap` | `va_list` | Параметр исходного C-объявления. |

```c
int redisvAppendCommand ( redisContext * c , const char * format , va_list ap )
```

Запишите команду в output buffer. Используйте эти function в режиме блокировки, чтобы получить конвейер команд.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisvAppendCommand(c := input_c; format := input_format; ap := input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:344](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L344) · [hiredis.h:346](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L346)


<a id="method-capi_22af62533c2900ae"></a>
## `redisvAsyncCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ac` | `redisAsyncContext *` | Параметр исходного C-объявления. |
| `fn` | `redisCallbackFn *` | Параметр исходного C-объявления. |
| `privdata` | `void *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `ap` | `va_list` | Параметр исходного C-объявления. |

```c
int redisvAsyncCommand ( redisAsyncContext * ac , redisCallbackFn * fn , void * privdata , const char * format , va_list ap )
```

Командные function для асинхронного context. Запишите команду в output buffer и зарегистрируйте предоставленный callback.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisvAsyncCommand(ac := input_ac; fn := input_fn; privdata := input_privdata; format := input_format; ap := input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [async.h:141](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L141) · [async.h:143](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/async.h#L143)


<a id="method-capi_7574b3cb7b6069d2"></a>
## `redisvCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `redisContext *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `ap` | `va_list` | Параметр исходного C-объявления. |

```c
void * redisvCommand ( redisContext * c , const char * format , va_list ap )
```

Отправьте команду Redis. В context блокировки это идентично вызову redisAppendCommand, за которым следует redisGetReply. function вернет NULL, если при выполнении запроса произошла ошибка, в противном случае она вернет ответ. В неблокирующем context это идентично вызову redisAppendCommand и всегда возвращает NULL.

**Native result:** `void *`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisvCommand(c := input_c; format := input_format; ap := input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:350](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L350) · [hiredis.h:355](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L355)


<a id="method-capi_1a0bf8e8a4c09416"></a>
## `redisvFormatCommand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `target` | `char * *` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `ap` | `va_list` | Параметр исходного C-объявления. |

```c
int redisvFormatCommand ( char * * target , const char * format , va_list ap )
```

function форматирования команды согласно протоколу.

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\redisvFormatCommand(target := input_target; format := input_format; ap := input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [hiredis.h:139](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L139) · [hiredis.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/hiredis.h#L140)


<a id="method-capi_5ea7d1363dddcc81"></a>
## `sdsAllocPtr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |

```c
void * sdsAllocPtr ( sds s )
```

Возвращает pointer фактического выделения SDS (обычно на string SDS ссылается начало строкового buffer).

**Native result:** `void *`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsAllocPtr(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:288](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L288) · [sds.h:270](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L270)


<a id="method-capi_c372b436a49df255"></a>
## `sdsAllocSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |

```c
size_t sdsAllocSize ( sds s )
```

Возвращает общий размер выделения указанной string sds, включая: 1) Заголовок sds перед pointer. 2) string. 3) Свободный buffer в конце, если есть. 4) Неявный нулевой термин.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsAllocSize(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L276) · [sds.h:269](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L269)


<a id="method-capi_d65909a53c2109f9"></a>
## `sdsIncrLen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `incr` | `int` | Параметр исходного C-объявления. |

```c
void sdsIncrLen ( sds s , int incr )
```

Увеличьте длину sds и уменьшите левое свободное пространство в конце string в соответствии с 'incr'. Также установите нулевой термин в новом конце string.

Эта function используется для фиксации длины string после того, как пользователь вызывает sdsMakeRoomFor(), записывает что-то после конца текущей string и, наконец, ему необходимо установить новую длину.

Примечание. Для обрезки string вправо можно использовать отрицательное приращение.

Пример использования:

Используя sdsIncrLen() и sdsMakeRoomFor(), можно смонтировать следующую схему, чтобы переносить byte, поступающие из ядра, в конец string sds без копирования в промежуточный buffer:

Олдлен = SDSLEN(ы); с = sdsMakeRoomFor(s, BUFFER_SIZE); nread = read(fd, s+oldlen, BUFFER_SIZE); ... проверьте nread <= 0 и обработайте его...
sdsIncrLen(s, nread);

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsIncrLen(s := input_s; incr := input_incr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:294](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L294) · [sds.h:267](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L267)


<a id="method-capi_625857ea8da979dd"></a>
## `sdsMakeRoomFor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `addlen` | `size_t` | Параметр исходного C-объявления. |

```c
sds sdsMakeRoomFor ( sds s , size_t addlen )
```

function низкого уровня, доступные пользователю API

Увеличьте свободное пространство в конце string sds, чтобы вызывающая сторона была уверена, что после вызова этой function можно будет перезаписать до дополнительных byte после конца string, плюс еще один byte для нулевого термина.

Примечание: это не меняет *длину* string sds, возвращаемой function sdslen(), а изменяет только имеющееся у нас свободное буферное пространство.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsMakeRoomFor(s := input_s; addlen := input_addlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:191](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L191) · [sds.h:265](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L265) · [sds.h:266](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L266)


<a id="method-capi_0e8553d2517efa63"></a>
## `sdsRemoveFreeSpace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |

```c
sds sdsRemoveFreeSpace ( sds s )
```

Перераспределите string sds, чтобы в конце не было свободного места. Содержащаяся string остается неизменной, но следующие операции конкатенации потребуют перераспределения.

После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsRemoveFreeSpace(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:244](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L244) · [sds.h:268](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L268)


<a id="method-capi_3140008981a5ca51"></a>
## `sdsTest`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `argc` | `int` | Параметр исходного C-объявления. |
| `argv` | `char * [ ]` | Параметр исходного C-объявления. |

```c
int sdsTest ( int argc , char * argv [ ] )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsTest(argc := input_argc; argv := input_argv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.h:281](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L281)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cff81671f128a4bf"></a>
## `sds_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
void sds_free ( void * ptr )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sds_free(ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.h:278](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L278)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1195bd3f70855df0"></a>
## `sds_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * sds_malloc ( size_t size )
```

Экспортируйте allocator, используемый SDS, в программу, используя SDS. Иногда программа SDS, с которой связана ссылка, может использовать другой набор allocator, но может захотеть выделить или освободить вещи, которые SDS соответственно освободит или выделит.

Обертки для allocator, используемых SDS. Обратите внимание, что SDS на самом деле будет просто использовать макросы, определенные в sdsalloc.h, чтобы избежать накладных расходов на вызовы function. Здесь мы определяем эти оболочки только для программ, с которыми связан SDS, если они хотят использовать внутренние компоненты SDS, даже если они используют другой allocator.

**Native result:** `void *`.

**Форма вызова:**

```lm2
db\redis\hiredis\sds_malloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:1109](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1109) · [sds.h:272](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L272) · [sds.h:276](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L276)


<a id="method-capi_d5f2eea9b536de88"></a>
## `sds_realloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * sds_realloc ( void * ptr , size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
db\redis\hiredis\sds_realloc(ptr := input_ptr; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.h:277](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a07f1f7b78e3037c"></a>
## `sdsalloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const sds` | Параметр исходного C-объявления. |

```c
static inline size_t sdsalloc ( const sds s )
```

sdsalloc() = sdsavail() + sdslen()

**Native result:** `size_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsalloc(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.h:189](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L189) · [sds.h:190](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L190)


<a id="method-capi_6f092252bab7e64b"></a>
## `sdsavail`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const sds` | Параметр исходного C-объявления. |

```c
static inline size_t sdsavail ( const sds s )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsavail(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.h:114](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c663a12f3c6c3465"></a>
## `sdscat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `t` | `const char *` | Параметр исходного C-объявления. |

```c
sds sdscat ( sds s , const char * t )
```

Добавьте указанную string C с нулевым термином к string sds 's'.

После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdscat(s := input_s; t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:392](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L392) · [sds.h:235](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L235)


<a id="method-capi_ea1817eabf280a90"></a>
## `sdscatfmt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `fmt` | `char const *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
sds sdscatfmt ( sds s , char const * fmt , ... )
```

**Native result:** `sds`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sds.h:248](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L248)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_770021b9490020c8"></a>
## `sdscatlen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `t` | `const void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
sds sdscatlen ( sds s , const void * t , size_t len )
```

Добавьте указанную двоичную string, на которую указывает 't' byte 'len', в конец указанной string SDS 's'.

После вызова переданная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdscatlen(s := input_s; t := input_t; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:376](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L376) · [sds.h:234](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L234)


<a id="method-capi_22804c7b2d8d47ab"></a>
## `sdscatprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `fmt` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
sds sdscatprintf ( sds s , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

**Native result:** `sds`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sds.h:242](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15a8ebc275173bed"></a>
## `sdscatrepr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `p` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
sds sdscatrepr ( sds s , const char * p , size_t len )
```

Добавьте к string sds "s" экранированное строковое представление, в котором все непечатаемые символы (проверенные с помощью isprint()) преобразуются в escape-символы в форме "\n\r\a...." или "\x<hex-number>".

После вызова измененная string sds больше недействительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdscatrepr(s := input_s; p := input_p; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:869](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L869) · [sds.h:259](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L259)


<a id="method-capi_1219456f18aa2970"></a>
## `sdscatsds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `t` | `const sds` | Параметр исходного C-объявления. |

```c
sds sdscatsds ( sds s , const sds t )
```

Добавьте указанный SDS 't' к существующему SDS 's'.

После вызова измененная string sds больше недействительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdscatsds(s := input_s; t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:400](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L400) · [sds.h:236](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L236)


<a id="method-capi_36effcd5d7e6769b"></a>
## `sdscatvprintf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `fmt` | `const char *` | Параметр исходного C-объявления. |
| `ap` | `va_list` | Параметр исходного C-объявления. |

```c
sds sdscatvprintf ( sds s , const char * fmt , va_list ap )
```

Похож на sdscatprintf(), но получает va_list вместо вариативного значения.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdscatvprintf(s := input_s; fmt := input_fmt; ap := input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:505](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L505) · [sds.h:240](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L240)


<a id="method-capi_904e39db26b10c4f"></a>
## `sdsclear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |

```c
void sdsclear ( sds s )
```

Измените string sds на месте, чтобы сделать ее пустой (нулевой длины). Однако весь существующий buffer не удаляется, а устанавливается как свободное пространство, чтобы следующие операции добавления не требовали выделения ранее доступного количества byte.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsclear(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:182](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L182) · [sds.h:252](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L252)


<a id="method-capi_eb5f7451e448fa2e"></a>
## `sdscmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `const sds` | Параметр исходного C-объявления. |
| `s2` | `const sds` | Параметр исходного C-объявления. |

```c
int sdscmp ( const sds s1 , const sds s2 )
```

Сравните две string SDS s1 и s2 с помощью memcmp().

**Результат:** положителен, если s1 > s2.
отрицательный, если s1 < s2.
0, если s1 и s2 — одна и та же двоичная string.

Если две string имеют один и тот же префикс, но одна из двух содержит дополнительные символы, считается, что более длинная string больше, чем меньшая.

**Форма вызова:**

```lm2
db\redis\hiredis\sdscmp(s1 := input_s1; s2 := input_s2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:773](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L773) · [sds.h:253](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L253)


<a id="method-capi_b4ce178c3dd22948"></a>
## `sdscpy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `t` | `const char *` | Параметр исходного C-объявления. |

```c
sds sdscpy ( sds s , const char * t )
```

Как и sdscpylen(), но 't' должен быть string с нулевым завершением, чтобы длина string получалась с помощью strlen().

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdscpy(s := input_s; t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:421](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L421) · [sds.h:238](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L238)


<a id="method-capi_208fff52ff97d2c0"></a>
## `sdscpylen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `t` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
sds sdscpylen ( sds s , const char * t , size_t len )
```

Деструктивно измените string sds 's', чтобы она содержала указанную двоичную безопасную string, указанную 't', длиной 'len' byte.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdscpylen(s := input_s; t := input_t; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:408](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L408) · [sds.h:237](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L237)


<a id="method-capi_2573fd0ba47db05c"></a>
## `sdsdup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const sds` | Параметр исходного C-объявления. |

```c
sds sdsdup ( const sds s )
```

Дублируйте string SDS.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsdup(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:152](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L152) · [sds.h:231](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L231)


<a id="method-capi_71b9a254666d4ec2"></a>
## `sdsempty`

### Аргументы

Без аргументов.

```c
sds sdsempty ( void )
```

Создайте пустую (нулевой длины) string SDS. Даже в этом случае string всегда содержит неявный нулевой термин.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsempty()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sds.c:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L140) · [sds.h:230](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L230)


<a id="method-capi_571e7a3d75625160"></a>
## `sdsfree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |

```c
void sdsfree ( sds s )
```

Освободите string SDS. Никакая операция не выполняется, если 's' равен NULL.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsfree(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:157](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L157) · [sds.h:232](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L232)


<a id="method-capi_6070977ddb5dcee7"></a>
## `sdsfreesplitres`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tokens` | `sds *` | Параметр исходного C-объявления. |
| `count` | `int` | Параметр исходного C-объявления. |

```c
void sdsfreesplitres ( sds * tokens , int count )
```

Освободите результат, возвращаемый функцией sdssplitlen(), или ничего не делайте, если 'tokens' равен NULL.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsfreesplitres(tokens := input_tokens; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:861](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L861) · [sds.h:255](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L255)


<a id="method-capi_7bc95fdc5e030697"></a>
## `sdsfromlonglong`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `long long` | Параметр исходного C-объявления. |

```c
sds sdsfromlonglong ( long long value )
```

Создайте string sds из длинного значения. Это намного быстрее, чем:

sdscatprintf(sdsempty(),"%lld\n", значение);

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsfromlonglong(value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:494](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L494) · [sds.h:258](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L258)


<a id="method-capi_e28f98ce51d45b5a"></a>
## `sdsgrowzero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
sds sdsgrowzero ( sds s , size_t len )
```

Увеличьте sds до указанной длины. byte, которые не были частью исходной длины SD, будут установлены в ноль.

если указанная длина меньше текущей длины, никакая операция не выполняется.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsgrowzero(s := input_s; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:358](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L358) · [sds.h:233](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L233)


<a id="method-capi_ac4646f1a3f022cb"></a>
## `sdsinclen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `inc` | `size_t` | Параметр исходного C-объявления. |

```c
static inline void sdsinclen ( sds s , size_t inc )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsinclen(s := input_s; inc := input_inc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.h:164](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L164)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62cc635fee6ac47e"></a>
## `sdsjoin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `argv` | `char * *` | Параметр исходного C-объявления. |
| `argc` | `int` | Параметр исходного C-объявления. |
| `sep` | `char *` | Параметр исходного C-объявления. |

```c
sds sdsjoin ( char * * argv , int argc , char * sep )
```

Объедините array string C, используя указанный разделитель (также string C). Возвращает результат в виде string SDS.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsjoin(argv := input_argv; argc := input_argc; sep := input_sep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:1084](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1084) · [sds.h:262](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L262)


<a id="method-capi_1aeb3ac667375cb6"></a>
## `sdsjoinsds`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `argv` | `sds *` | Параметр исходного C-объявления. |
| `argc` | `int` | Параметр исходного C-объявления. |
| `sep` | `const char *` | Параметр исходного C-объявления. |
| `seplen` | `size_t` | Параметр исходного C-объявления. |

```c
sds sdsjoinsds ( sds * argv , int argc , const char * sep , size_t seplen )
```

Аналогично sdsjoin, но объединяет array string SDS.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsjoinsds(argv := input_argv; argc := input_argc; sep := input_sep; seplen := input_seplen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:1097](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1097) · [sds.h:263](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L263)


<a id="method-capi_7c33f7f035161c35"></a>
## `sdslen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const sds` | Параметр исходного C-объявления. |

```c
static inline size_t sdslen ( const sds s )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdslen(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.h:97](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb6a6d6763f47f98"></a>
## `sdsmapchars`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `from` | `const char *` | Параметр исходного C-объявления. |
| `to` | `const char *` | Параметр исходного C-объявления. |
| `setlen` | `size_t` | Параметр исходного C-объявления. |

```c
sds sdsmapchars ( sds s , const char * from , const char * to , size_t setlen )
```

Измените string, заменив все вхождения набора символов, указанного в string 'from', на соответствующий символ в array 'to'.

Например: sdsmapchars(mystring, "ho", "01", 2)
 приведет к преобразованию string "hello" в "0ell1".

function возвращает pointer string sds, который всегда совпадает с pointer ввода, поскольку изменение размера не требуется.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsmapchars(s := input_s; from := input_from; to := input_to; setlen := input_setlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:1061](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L1061) · [sds.h:261](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L261)


<a id="method-capi_de12b44eb4bf15d6"></a>
## `sdsnew`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `init` | `const char *` | Параметр исходного C-объявления. |

```c
sds sdsnew ( const char * init )
```

Создайте новую string sds, начиная с string C с нулевым завершением.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsnew(init := input_init)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:146](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L146) · [sds.h:229](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L229)


<a id="method-capi_de7fa1cce642e54b"></a>
## `sdsnewlen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `init` | `const void *` | Параметр исходного C-объявления. |
| `initlen` | `size_t` | Параметр исходного C-объявления. |

```c
sds sdsnewlen ( const void * init , size_t initlen )
```

Создайте новую string sds с содержимым, указанным pointer 'init' и 'initlen'. Если NULL используется вместо 'init', string инициализируется нулевыми byte.

string всегда заканчивается нулем (все string sds всегда заканчиваются), поэтому даже если вы создаете string sds с помощью:

mystring = sdsnewlen("abc",3);

Вы можете напечатать string с помощью printf(), так как в конце string есть неявный \0. Однако string является двоичной и может содержать символы \0 в середине, поскольку длина хранится в заголовке sds.

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsnewlen(init := input_init; initlen := input_initlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L71) · [sds.h:228](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L228)


<a id="method-capi_89268329fd5df91a"></a>
## `sdsrange`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `start` | `ssize_t` | Параметр исходного C-объявления. |
| `end` | `ssize_t` | Параметр исходного C-объявления. |

```c
int sdsrange ( sds s , ssize_t start , ssize_t end )
```

Превратите string в меньшую (или равную) string, содержащую только подстроку, указанную index 'start' и 'end'.

начало и конец могут быть отрицательными, где -1 означает последний символ string, -2 — предпоследний символ и т. д.

Интервал является инклюзивным, поэтому начальный и конечный символы будут частью результирующей string.

string изменяется на месте.

**Результат:** -1 (ошибка), если sdslen(s) больше максимального положительного значения ssize_t.
0 об успехе.

Пример:

s = sdsnew("Hello World"); sdsrange(s,1,-1); => "ello World"

**Форма вызова:**

```lm2
db\redis\hiredis\sdsrange(s := input_s; start := input_start; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:709](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L709) · [sds.h:250](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L250)


<a id="method-capi_b8a0ebd788edd852"></a>
## `sdssetalloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `newlen` | `size_t` | Параметр исходного C-объявления. |

```c
static inline void sdssetalloc ( sds s , size_t newlen )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdssetalloc(s := input_s; newlen := input_newlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.h:207](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L207)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ef63e9b3ad0032a"></a>
## `sdssetlen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `newlen` | `size_t` | Параметр исходного C-объявления. |

```c
static inline void sdssetlen ( sds s , size_t newlen )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdssetlen(s := input_s; newlen := input_newlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.h:140](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ecdf24d0dd115d4"></a>
## `sdssplitargs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `line` | `const char *` | Параметр исходного C-объявления. |
| `argc` | `int *` | Параметр исходного C-объявления. |

```c
sds * sdssplitargs ( const char * line , int * argc )
```

Разделите строку на argument, где каждый argument может быть в следующей форме, подобной языку программирования REPL:

foo bar "newline are supported\n" и "\xff\x00otherstuff"

Количество argument сохраняется в *argc, и возвращается array sds.

Вызывающая сторона должна освободить результирующий array string sds с помощью sdsfreesplitres().

Обратите внимание, что sdscatrepr() может конвертировать string обратно в string в кавычках в том же format, который может анализировать sdssplitargs().

function возвращает выделенные token в случае успеха, даже если входная string пуста, или NULL, если входные данные содержат несбалансированные кавычки или закрытые кавычки, за которыми следуют символы без пробелов, например: "foo"bar или «foo».

**Native result:** `sds *`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdssplitargs(line := input_line; argc := input_argc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:924](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L924) · [sds.h:260](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L260)


<a id="method-capi_0b17891cf6ecd908"></a>
## `sdssplitlen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const char *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |
| `sep` | `const char *` | Параметр исходного C-объявления. |
| `seplen` | `int` | Параметр исходного C-объявления. |
| `count` | `int *` | Параметр исходного C-объявления. |

```c
sds * sdssplitlen ( const char * s , int len , const char * sep , int seplen , int * count )
```

Разделить 's' с помощью разделителя в 'sep'. Возвращается array string SDS. *count будет установлен в зависимости от количества возвращенных token.

При нехватке memory возвращается string нулевой длины и разделитель нулевой длины NULL.

Обратите внимание, что 'sep' может разбивать string с помощью многосимвольного разделителя. Например, sdssplit("foo_-_bar","_-_");  вернет два элемента "foo" и "bar".

Эта версия function является бинарно-безопасной, но требует argument длины. sdssplit() — это та же function, но для string с нулевым завершением.

**Native result:** `sds *`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdssplitlen(s := input_s; len := input_len; sep := input_sep; seplen := input_seplen; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:796](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L796) · [sds.h:254](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L254)


<a id="method-capi_dcd2fb8040cfc31d"></a>
## `sdstolower`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |

```c
void sdstolower ( sds s )
```

Примените tolower() к каждому символу string SDS 's'.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdstolower(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:759](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L759) · [sds.h:256](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L256)


<a id="method-capi_6c891d56da70276e"></a>
## `sdstoupper`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |

```c
void sdstoupper ( sds s )
```

Примените toupper() к каждому символу string SDS 's'.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdstoupper(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:766](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L766) · [sds.h:257](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L257)


<a id="method-capi_0b44087a60a6b5ad"></a>
## `sdstrim`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |
| `cset` | `const char *` | Параметр исходного C-объявления. |

```c
sds sdstrim ( sds s , const char * cset )
```

Удалите часть string слева и справа, состоящую только из смежных символов, найденных в 'cset', то есть string C с нулевым завершением.

После вызова измененная string sds больше не действительна, и все ссылки должны быть заменены новым pointer, возвращаемым вызовом.

Пример:

s = sdsnew("AA...AA.a.aa.aHelloWorld     :::"); s = sdstrim(s,"Aa. :"); printf("%s\n", с);

Вывод будет просто "Hello World".

**Native result:** `sds`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdstrim(s := input_s; cset := input_cset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:680](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L680) · [sds.h:249](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L249)


<a id="method-capi_945373c122e9a167"></a>
## `sdsupdatelen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `sds` | Параметр исходного C-объявления. |

```c
void sdsupdatelen ( sds s )
```

Установите длину string sds равной длине, полученной с помощью strlen(), чтобы считать содержимым только до первого символа нулевого термина.

Эта function полезна, когда string sds каким-либо образом взломана вручную, как в следующем примере:

s = sdsnew("foobar"); s[2] = '\0';
sdsupdatelen(s); printf("%d\n", sdslen(s));

Выходные данные будут "2", но если мы закомментируем вызов sdsupdatelen(), выходные данные будут "6", поскольку string была изменена, но логическая длина останется 6 byte.

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\sdsupdatelen(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sds.c:163](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.c#L163) · [sds.h:251](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sds.h#L251)


<a id="method-capi_d8ac9ee770ed0bec"></a>
## `win32_bind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Параметр исходного C-объявления. |
| `addr` | `const struct sockaddr *` | Параметр исходного C-объявления. |
| `addrlen` | `socklen_t` | Параметр исходного C-объявления. |

```c
int win32_bind ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_bind(sockfd := input_sockfd; addr := input_addr; addrlen := input_addrlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:65](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7762eb72fa5f09e"></a>
## `win32_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `SOCKET` | Параметр исходного C-объявления. |

```c
int win32_close ( SOCKET fd )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_close(fd := input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:69](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0e6b308cc80313b5"></a>
## `win32_connect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Параметр исходного C-объявления. |
| `addr` | `const struct sockaddr *` | Параметр исходного C-объявления. |
| `addrlen` | `socklen_t` | Параметр исходного C-объявления. |

```c
int win32_connect ( SOCKET sockfd , const struct sockaddr * addr , socklen_t addrlen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_connect(sockfd := input_sockfd; addr := input_addr; addrlen := input_addrlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:66](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5720252c7608f449"></a>
## `win32_freeaddrinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `struct addrinfo *` | Параметр исходного C-объявления. |

```c
void win32_freeaddrinfo ( struct addrinfo * res )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_freeaddrinfo(res := input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:62](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a67ff95e916f58c"></a>
## `win32_gai_strerror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `errcode` | `int` | Параметр исходного C-объявления. |

```c
const char * win32_gai_strerror ( int errcode )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_gai_strerror(errcode := input_errcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:61](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5101ecdadc8fa69f"></a>
## `win32_getaddrinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `node` | `const char *` | Параметр исходного C-объявления. |
| `service` | `const char *` | Параметр исходного C-объявления. |
| `hints` | `const struct addrinfo *` | Параметр исходного C-объявления. |
| `res` | `struct addrinfo * *` | Параметр исходного C-объявления. |

```c
int win32_getaddrinfo ( const char * node , const char * service , const struct addrinfo * hints , struct addrinfo * * res )
```

Эмулируем те части socket BSD API, которые нам нужны (переопределяем подписи Winsock).

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_getaddrinfo(node := input_node; service := input_service; hints := input_hints; res := input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:59](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L59) · [sockcompat.h:60](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L60)


<a id="method-capi_3b181a98bef1d52c"></a>
## `win32_getsockopt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `optname` | `int` | Параметр исходного C-объявления. |
| `optval` | `void *` | Параметр исходного C-объявления. |
| `optlen` | `socklen_t *` | Параметр исходного C-объявления. |

```c
int win32_getsockopt ( SOCKET sockfd , int level , int optname , void * optval , socklen_t * optlen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_getsockopt(sockfd := input_sockfd; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:67](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7627eb20901d8dc"></a>
## `win32_ioctl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `SOCKET` | Параметр исходного C-объявления. |
| `request` | `unsigned long` | Параметр исходного C-объявления. |
| `argp` | `unsigned long *` | Параметр исходного C-объявления. |

```c
int win32_ioctl ( SOCKET fd , unsigned long request , unsigned long * argp )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_ioctl(fd := input_fd; request := input_request; argp := input_argp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:64](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ef10083ac492e03"></a>
## `win32_poll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fds` | `struct pollfd *` | Параметр исходного C-объявления. |
| `nfds` | `nfds_t` | Параметр исходного C-объявления. |
| `timeout` | `int` | Параметр исходного C-объявления. |

```c
int win32_poll ( struct pollfd * fds , nfds_t nfds , int timeout )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_poll(fds := input_fds; nfds := input_nfds; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:73](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fec60fdb93692e5e"></a>
## `win32_recv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Параметр исходного C-объявления. |
| `buf` | `void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
ssize_t win32_recv ( SOCKET sockfd , void * buf , size_t len , int flags )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_recv(sockfd := input_sockfd; buf := input_buf; len := input_len; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:70](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cafc390fc89a60a"></a>
## `win32_redisKeepAlive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Параметр исходного C-объявления. |
| `interval_ms` | `int` | Параметр исходного C-объявления. |

```c
int win32_redisKeepAlive ( SOCKET sockfd , int interval_ms )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_redisKeepAlive(sockfd := input_sockfd; interval_ms := input_interval_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:75](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3494eb43032b7283"></a>
## `win32_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Параметр исходного C-объявления. |
| `buf` | `const void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
ssize_t win32_send ( SOCKET sockfd , const void * buf , size_t len , int flags )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_send(sockfd := input_sockfd; buf := input_buf; len := input_len; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:71](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_397aa8afc2818807"></a>
## `win32_setsockopt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sockfd` | `SOCKET` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `optname` | `int` | Параметр исходного C-объявления. |
| `optval` | `const void *` | Параметр исходного C-объявления. |
| `optlen` | `socklen_t` | Параметр исходного C-объявления. |

```c
int win32_setsockopt ( SOCKET sockfd , int level , int optname , const void * optval , socklen_t optlen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_setsockopt(sockfd := input_sockfd; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:68](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_65f8b3864284898b"></a>
## `win32_socket`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `domain` | `int` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |
| `protocol` | `int` | Параметр исходного C-объявления. |

```c
SOCKET win32_socket ( int domain , int type , int protocol )
```

**Native result:** `SOCKET`.

**Форма вызова:**

```lm2
db\redis\hiredis\win32_socket(domain := input_domain; type := input_type; protocol := input_protocol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockcompat.h:63](https://github.com/redis/hiredis/blob/644e39907c7722a992a51e54f892f4d416a910bd/sockcompat.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
